import logging
import shutil

from pathlib import Path
from dotenv import load_dotenv
from os import getenv

from genieutils.common import GenieClass, ByteHandler
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand, Effect
from genieutils.tech import ResearchLocation, ResearchResourceCost, Tech
from genieutils.unit import AttackOrArmor, ResourceCost, TrainLocation
from genieutils.versions import Version

from mods.classes.game_state import GameState
from mods.classes.tech_tree_node_type import TechTreeNodeType
from mods.helpers.files import (
    AOE2_UNIT_GRAPHICS_FOLDER_PATH,
    ROR_TEXTURES_INGAME_FOLDER_PATH,
    ROR_UNIT_GRAPHICS_FOLDER_PATH,
)
from mods.helpers.ids_ror import (
    BIRD_WWISE_ATTACK_SOUND_ID_ROR,
    BIRD_WWISE_MOVE_SOUND_ID_ROR,
    CIV_FUTURAVAILABLEUNITS_TO_DATA_NAME,
    CIV_TECH_TREE_TO_DATA_NAME,
    CIVS_TECH_TREES_EFFECTS,
    TYPE_DISABLE_TECH,
    TYPE_ENABLE_UNIT,
    TYPE_UPGRADE_UNIT,
    WWISE_SELECTION_SOUND_ID_ROR,
    WWISE_SOUND_ID_DEATH_ROR,
    WWISE_TRAIN_SOUND_ID_ROR,
)
from mods.helpers.lang_helper import (
    id_for_string_index_list,
    language_dll_creation_id,
    language_dll_help_id,
    language_help_string_id,
    language_name_string_id_tech,
    language_name_string_id_unit,
)

logger = logging.getLogger(__name__)


TEXTURES_STEP = {
    "ingametechs_p": 0.1,
}


def clone(item: GenieClass, version: str) -> GenieClass:
    packed = item.to_bytes(Version(version))
    byte_handler = ByteHandler(memoryview(packed))
    byte_handler.version = Version(version)
    return item.__class__.from_bytes(byte_handler)


def copy_aoe2_sld_sprites_file(sld_file_name: str):
    logger.debug(rf"Copying SLD file {sld_file_name}")

    load_dotenv()

    shutil.copy2(
        rf"{getenv("BASE_AOE2_DIR")}\{AOE2_UNIT_GRAPHICS_FOLDER_PATH}\{sld_file_name}.sld",
        rf"dist\{ROR_UNIT_GRAPHICS_FOLDER_PATH}\{sld_file_name}.sld",
    )


def copy_icon_asset(file_path: str, icon_type: str):
    logger.debug(rf"Copying DDS file {file_path}")
    shutil.copy2(file_path, rf"dist\{ROR_TEXTURES_INGAME_FOLDER_PATH}\{icon_type}\{Path(file_path).name}")


def add_train_hotkey(
    hotkeys: dict,
    ror_modded_strings_en: dict,
    string_hotkey_id: int,
    string_hotkey_text: str,
    string_index_list: list[int],
    data_name: str,
    key_definitive: str,
    key_left_handed: str,
    hotkey_group_index: int,
):
    logger.debug(rf"Adding train hotkey '{data_name}': '{string_hotkey_text}' ({key_definitive}/{key_left_handed})")
    ror_modded_strings_en[f"{string_hotkey_id}"] = string_hotkey_text
    new_hotkey = {
        "data_name": data_name,
        "name_string_id": string_hotkey_id,
        "defaults_list": [
            {"name": "definitive", "key": key_definitive},
            {"name": "left handed", "key": key_left_handed},
        ],
        "string_index_list": string_index_list,
    }
    hotkeys["hotkey_group_list"][hotkey_group_index]["hotkey_list"].append(new_hotkey)


def add_string_index_to_hotkey(
    hotkeys: dict,
    string_hotkey_id: int,
    string_index_item: int,
    hotkey_group_index: int,
):
    logger.debug(rf"Adding hotkey string index ({string_index_item}) to hotkey with name_string_id {string_hotkey_id}")
    hotkey = next(
        (
            item
            for item in hotkeys["hotkey_group_list"][hotkey_group_index]["hotkey_list"]
            if item["name_string_id"] == string_hotkey_id
        ),
        None,
    )
    hotkey["string_index_list"].append(string_index_item)


def append_material(more_materials: dict, atlas_ref: str, name: str):
    more_materials["Materials"].append(
        {
            "MaterialDef": {
                "Name": name,
                "Type": "Atlas",
                "Blend": "AlphaPlayerColor",
                "AtlasRef": atlas_ref,
                "TextureRef": name,
            }
        }
    )


def append_atlas_texture(more_materials: dict, atlas_def_name: str, ref_name: str, file_name: str, texture_folder: str):
    atlas_def = next(
        (item for item in more_materials["AtlasTextures"] if item["AtlasDef"]["Name"] == atlas_def_name),
        None,
    )
    first_texture = atlas_def["AtlasDef"]["Textures"][0]
    last_texture = atlas_def["AtlasDef"]["Textures"][-1]

    if (float(last_texture["imageTLX"]) + TEXTURES_STEP[atlas_def_name]) >= 1.0:
        image_tlx = first_texture["imageTLX"]
        image_tly = f"{float(last_texture["imageTLX"]) + TEXTURES_STEP[atlas_def_name]:.6f}"
        image_brx = first_texture["imageBRX"]
        image_bry = f"{float(last_texture["imageBRY"]) + TEXTURES_STEP[atlas_def_name]:.6f}"
    else:
        image_tlx = f"{float(last_texture["imageTLX"]) + TEXTURES_STEP[atlas_def_name]:.6f}"
        image_tly = last_texture["imageTLX"]
        image_brx = f"{float(last_texture["imageBRX"]) + TEXTURES_STEP[atlas_def_name]:.6f}"
        image_bry = last_texture["imageBRY"]

    atlas_def["AtlasDef"]["Textures"].append(
        {
            "RefName": ref_name,
            "FileName": f"textures/{texture_folder}/{Path(file_name).name}",
            "imageTLX": image_tlx,
            "imageTLY": image_tly,
            "imageBRX": image_brx,
            "imageBRY": image_bry,
        }
    )


def disable_unit(
    game_state: GameState, unit_line_disabled: dict, unit_line_index: int, tech_id: int, unit_id: int, building_id: int
):
    logger.debug(f"Disabling tech ({tech_id}) to civs based in unit_line_disabled")
    for civ in game_state.ror_data.civs:
        if civ.name == "Gaia":
            continue
        if unit_line_disabled[civ.name][unit_line_index] == 1:
            game_state.ror_data.effects[CIVS_TECH_TREES_EFFECTS[civ.name]].effect_commands.append(
                EffectCommand(type=TYPE_DISABLE_TECH, a=-1, b=-1, c=-1, d=float(tech_id))
            )

    logger.debug(f"Disabling unit {unit_id} in tech tree view to civs based in unit_line_disabled")
    for key, civ in game_state.ror_civ_tech_trees.items():
        tech_tree_block = next(
            (item for item in civ["civ_techs_units"] if item["Node ID"] == unit_id),
            None,
        )

        if tech_tree_block is None:
            continue

        if unit_line_disabled[CIV_TECH_TREE_TO_DATA_NAME[key]][unit_line_index] == 1:
            tech_tree_block["Node Status"] = "NotAvailable"

    logger.debug(
        f"Removing unit/tech ({unit_id}/{tech_id}) from futuravailableunits to civs based in unit_line_disabled"
    )
    for civ_name, civ in game_state.ror_futuravailableunits.items():
        if (
            civ_name == "Gaia"
            or civ_name == "FullTechCiv"
            or unit_line_disabled[CIV_FUTURAVAILABLEUNITS_TO_DATA_NAME[civ_name]][unit_line_index] != 1
        ):
            continue

        building = next(
            (item for item in civ["Buildings"] if item["ID"] == building_id),
            None,
        )
        if building is None:
            continue

        techs = building.get("Techs")
        if techs is not None:
            tech = next(
                (item for item in techs if item["ID"] == tech_id),
                None,
            )
            if tech is not None:
                techs.remove(tech)

        units = building["Units"]
        if units is not None:
            unit = next(
                (item for item in units if item["ID"] == unit_id),
                None,
            )
            if unit is not None:
                units.remove(unit)


def add_unit_from_aoe2(
    game_state: GameState,
    unit_line_disabled: dict,
    new_unit_name: str,
    required_age: int,
    reference_civ_id: int,
    reference_unit_id: int,
    reference_tech_icon_id: int | str | None,
    language_dll_name: int,
    language_dll_help: str,
    language_name_string: str,
    train_location_unit_id: int,
    train_location_button_id: int,
    node_type: TechTreeNodeType,
    parent_node_type: TechTreeNodeType,
    parent_id: int | None,
    unit_line_index: int,
    tech_effect_commands: list[dict],
    tech_required_tech_1: int,
    tech_resource_costs: tuple[ResearchResourceCost, ResearchResourceCost, ResearchResourceCost],
    tech_required_tech_count: int,
    tech_research_locations: list[ResearchLocation],
    resource_costs: tuple[ResourceCost, ResourceCost, ResourceCost] | None,
    is_unit_upgrade=False,
    displayed_attack=None,
    attacks=None,
    displayed_melee_armour=None,
    displayed_pierce_armour=None,
    armours=None,
    hit_points=None,
    speed=None,
    line_of_sight=None,
    search_radius=None,
    max_range=None,
    min_range=None,
    displayed_range=None,
    accuracy_percent=None,
    accuracy_dispersion=None,
    reload_time=None,
    displayed_reload_time=None,
    class_=None,
    train_time=-1,
    tech_name="",
    tech_language_dll_description_text="",
    tech_language_dll_help_text="",
    tech_required_tech_2=-1,
    tech_required_tech_3=-1,
    tech_full_tech_mode=1,
    tech_language_dll_name_id=0,
    tech_icon_class="",
):
    logger.debug(f"Adding {new_unit_name} to all civs")

    reference_unit = game_state.aoe2_data.civs[reference_civ_id].units[reference_unit_id]
    new_unit_dead_id = len(game_state.ror_data.civs[1].units)
    new_unit_dead = clone(
        game_state.aoe2_data.civs[reference_civ_id].units[reference_unit.dead_unit_id],
        version=game_state.aoe2_data.version,
    )
    new_unit_dead.id = new_unit_dead_id
    new_unit_dead.name = f"{new_unit_name} (Dead)"
    for civ in game_state.ror_data.civs:
        logger.debug(f"Adding {new_unit_name} (Dead) for civ {civ.name} with ID {new_unit_dead_id}")
        civ.units.append(new_unit_dead)
        civ.unit_pointers.append(1)

    new_unit_id = len(game_state.ror_data.civs[1].units)
    new_unit = clone(reference_unit, version=game_state.aoe2_data.version)
    new_unit.id = new_unit_id
    new_unit.enabled = 0
    new_unit.name = new_unit_name
    new_unit.language_dll_name = language_dll_name
    new_unit.language_dll_creation = language_dll_creation_id(language_dll_name)
    new_unit.dead_unit_id = new_unit_dead_id
    new_unit.wwise_train_sound_id = WWISE_TRAIN_SOUND_ID_ROR
    new_unit.wwise_selection_sound_id = WWISE_SELECTION_SOUND_ID_ROR
    new_unit.bird.wwise_attack_sound_id = BIRD_WWISE_ATTACK_SOUND_ID_ROR
    new_unit.bird.wwise_move_sound_id = BIRD_WWISE_MOVE_SOUND_ID_ROR

    logger.debug(f"Adding language lines for new unit {new_unit_name}")
    game_state.ror_modded_strings_en[language_dll_name] = new_unit_name
    game_state.ror_modded_strings_en[f"{language_dll_creation_id(language_dll_name)}"] = f"Train {new_unit_name}"
    game_state.ror_modded_strings_en[f"{language_dll_help_id(language_dll_name)}"] = language_dll_help
    game_state.ror_modded_strings_en[f"{language_name_string_id_unit(language_dll_name)}"] = language_name_string

    new_unit_train_time = train_time if train_time != -1 else new_unit.creatable.train_locations[0].train_time
    new_unit.creatable.train_locations = [
        TrainLocation(
            train_time=new_unit_train_time,
            unit_id=train_location_unit_id,
            button_id=train_location_button_id,
            hot_key_id=id_for_string_index_list(language_dll_name),
        )
    ]
    if resource_costs is not None:
        new_unit.creatable.resource_costs = resource_costs

    logger.debug(f"Adding {new_unit.icon_id} icon from AoE2")
    new_icon_id = len(game_state.ror_icons["Units"])
    game_state.ror_icons["Units"][f"{new_icon_id}"] = game_state.aoe2_icons["Units"][f"{new_unit.icon_id}"]
    new_unit.icon_id = new_icon_id

    if displayed_attack is not None:
        new_unit.type_50.displayed_attack = displayed_attack
    if attacks is not None:
        new_unit.type_50.attacks = attacks
    if displayed_melee_armour is not None:
        new_unit.type_50.displayed_melee_armour = displayed_melee_armour
    if displayed_pierce_armour is not None:
        new_unit.creatable.displayed_pierce_armour = displayed_pierce_armour
    if armours is not None:
        new_unit.type_50.armours = armours
    if hit_points is not None:
        new_unit.hit_points = hit_points
    if speed is not None:
        new_unit.speed = speed
    if line_of_sight is not None:
        new_unit.line_of_sight = line_of_sight
    if search_radius is not None:
        new_unit.bird.search_radius = search_radius
    if max_range is not None:
        new_unit.type_50.max_range = max_range
    if min_range is not None:
        new_unit.type_50.min_range = min_range
    if displayed_range is not None:
        new_unit.type_50.displayed_range = displayed_range
    if accuracy_percent is not None:
        new_unit.type_50.accuracy_percent = accuracy_percent
    if accuracy_dispersion is not None:
        new_unit.type_50.accuracy_dispersion = accuracy_dispersion
    if reload_time is not None:
        new_unit.type_50.reload_time = reload_time
    if displayed_reload_time is not None:
        new_unit.type_50.displayed_reload_time = displayed_reload_time
    if class_ is not None:
        new_unit.class_ = class_

    for civ in game_state.ror_data.civs:
        logger.debug(f"Adding {new_unit_name} for civ {civ.name} with ID {new_unit_id}")
        civ.units.append(new_unit)
        civ.unit_pointers.append(1)

    new_effect_commands = []
    for new_command in tech_effect_commands:
        if new_command["type"] == TYPE_ENABLE_UNIT:
            new_command["a"] = new_unit_id
            new_command["b"] = 1
        elif new_command["type"] == TYPE_UPGRADE_UNIT:
            new_command["b"] = new_unit_id
        new_effect_commands.append(
            EffectCommand(type=new_command["type"], a=new_command["a"], b=new_command["b"], c=-1, d=0.0)
        )

    effect_name = new_unit_name
    if tech_effect_commands[0]["type"] == TYPE_ENABLE_UNIT:
        effect_name = f"{new_unit_name} (make avail)"
        tech_name = f"{new_unit_name} (make avail)"
    effect = Effect(name=effect_name, effect_commands=new_effect_commands)
    effect_id = len(game_state.ror_data.effects)
    game_state.ror_data.effects.append(effect)

    if tech_language_dll_name_id != 0:
        logger.debug(f"Adding language lines for new tech {tech_name}")
        game_state.ror_modded_strings_en[tech_language_dll_name_id] = tech_name
        game_state.ror_modded_strings_en[f"{language_dll_creation_id(tech_language_dll_name_id)}"] = (
            tech_language_dll_description_text
        )
        game_state.ror_modded_strings_en[f"{language_dll_help_id(tech_language_dll_name_id)}"] = (
            tech_language_dll_help_text
        )
        game_state.ror_modded_strings_en[f"{language_name_string_id_tech(tech_language_dll_name_id)}"] = (
            language_name_string
        )

    new_tech_icon_id = 0
    if type(reference_tech_icon_id) is int:
        logger.debug(f"Adding {reference_tech_icon_id} tech icon from AoE2")
        new_tech_icon_id = len(game_state.ror_icons["Techs"])
        game_state.ror_icons["Techs"][f"{new_tech_icon_id}"] = game_state.aoe2_icons["Techs"][
            f"{reference_tech_icon_id}"
        ]
    elif type(reference_tech_icon_id) is str:
        logger.debug(f"Adding {reference_tech_icon_id} tech icon")
        copy_icon_asset(reference_tech_icon_id, icon_type="tech")
        append_material(game_state.more_materials, atlas_ref="ingametechs_p", name=tech_icon_class)
        append_atlas_texture(
            game_state.more_materials,
            atlas_def_name="ingametechs_p",
            ref_name=tech_icon_class,
            file_name=reference_tech_icon_id,
            texture_folder="ingame/tech",
        )
        new_tech_icon_id = len(game_state.ror_icons["Techs"])
        game_state.ror_icons["Techs"][f"{new_tech_icon_id}"] = tech_icon_class

    tech = Tech(
        required_techs=(tech_required_tech_1, tech_required_tech_2, tech_required_tech_3, -1, -1, -1),
        resource_costs=tech_resource_costs,
        required_tech_count=tech_required_tech_count,
        civ=-1,
        full_tech_mode=tech_full_tech_mode,
        language_dll_name=tech_language_dll_name_id,
        language_dll_description=language_dll_creation_id(tech_language_dll_name_id),
        effect_id=effect_id,
        type=0,
        icon_id=new_tech_icon_id,
        language_dll_help=language_dll_help_id(tech_language_dll_name_id),
        language_dll_tech_tree=0,
        name=tech_name,
        repeatable=1,
        research_locations=tech_research_locations,
    )
    new_tech_id = len(game_state.ror_data.techs)
    logger.debug(f"Adding new tech with id {new_tech_id}")
    game_state.ror_data.techs.append(tech)

    logger.debug(f"Copying {reference_unit.name} graphics from AoE2")
    standing_graphics_a_id = reference_unit.standing_graphic[0]
    standing_graphics_b_id = reference_unit.standing_graphic[1]
    dying_graphic_id = reference_unit.dying_graphic
    walking_graphic_id = reference_unit.dead_fish.walking_graphic
    attack_graphic_id = reference_unit.type_50.attack_graphic
    special_graphic_id = reference_unit.creatable.special_graphic
    decay_id = game_state.aoe2_data.civs[reference_civ_id].units[reference_unit.dead_unit_id].standing_graphic[0]
    for graphic_id in (
        standing_graphics_a_id,
        standing_graphics_b_id,
        dying_graphic_id,
        walking_graphic_id,
        attack_graphic_id,
        special_graphic_id,
        decay_id,
    ):
        if graphic_id == -1:
            continue
        game_state.ror_data.graphics[graphic_id] = game_state.aoe2_data.graphics[graphic_id]
        copy_aoe2_sld_sprites_file(game_state.aoe2_data.graphics[graphic_id].file_name)

    logger.debug(f"Setting {new_unit_name} death sound as the default from RoR")
    game_state.ror_data.graphics[dying_graphic_id].wwise_sound_id = WWISE_SOUND_ID_DEATH_ROR

    logger.debug(f"Disabling {tech_name} ({new_tech_id}) to all civs based in unit_line_disabled")
    for civ in game_state.ror_data.civs:
        if civ.name == "Gaia":
            continue
        if unit_line_disabled[civ.name][unit_line_index] == 1:
            game_state.ror_data.effects[CIVS_TECH_TREES_EFFECTS[civ.name]].effect_commands.append(
                EffectCommand(type=TYPE_DISABLE_TECH, a=-1, b=-1, c=-1, d=float(new_tech_id))
            )

    logger.debug(f"Adding {new_unit_name} to tech tree view of all civs")
    for key, civ in game_state.ror_civ_tech_trees.items():
        if node_type.name == "REGIONAL_UNIT" and unit_line_disabled[CIV_TECH_TREE_TO_DATA_NAME[key]][0] == 1:
            continue
        tech_tree_block = {
            "Name": f"{new_unit_name}",
            "Node Type": node_type.value,
            "Link Node Type": parent_node_type.value,
            "Draw Node Type": "UnitTech",
            "Use Type": "Unit",
            "Node Status": (
                "NotAvailable"
                if unit_line_disabled[CIV_TECH_TREE_TO_DATA_NAME[key]][unit_line_index] == 1
                else "ResearchedCompleted"
            ),
            "Name String ID": language_name_string_id_unit(language_dll_name),
            "Age ID": required_age,
            "Building ID": train_location_unit_id,
            "Help String ID": language_help_string_id(language_dll_name),
            "Node ID": new_unit_id,
            "Picture Index": new_unit.icon_id,
        }
        if is_unit_upgrade or node_type.name == "UNIT_UPGRADE":
            tech_tree_block["Link ID"] = parent_id
            tech_tree_block["Trigger Tech ID"] = new_tech_id
        civ["civ_techs_units"].append(tech_tree_block)

    game_state.new_units[new_unit_name] = new_unit_id
    game_state.new_techs[tech_name] = new_tech_id


def add_to_futuraveilableunits(
    futuravailableunits: dict,
    unit_line_disabled: dict,
    unit_line_index: int,
    new_unit_or_tech_id: int,
    new_unit_or_tech_name: str,
    required_age: int,
    train_location_unit_id: int,
    is_tech=False,
):
    logger.debug(f"Adding {new_unit_or_tech_name} futuravailableunits of all civs")
    for civ_name, civ in futuravailableunits.items():
        if civ_name == "FullTechCiv":
            continue
        building = next(
            (item for item in civ["Buildings"] if item["ID"] == train_location_unit_id),
            None,
        )
        if building is None:
            continue

        if is_tech:
            techs = building.get("Techs")
            if (
                techs is not None
                and unit_line_disabled[CIV_FUTURAVAILABLEUNITS_TO_DATA_NAME[civ_name]][unit_line_index] != 1
            ):
                techs.append({"ID": new_unit_or_tech_id, "Name": new_unit_or_tech_name, "RequiredAge": required_age})

        else:
            units = building.get("Units")
            if (
                units is not None
                and unit_line_disabled[CIV_FUTURAVAILABLEUNITS_TO_DATA_NAME[civ_name]][unit_line_index] != 1
            ):
                units.append({"ID": new_unit_or_tech_id, "Name": new_unit_or_tech_name, "RequiredAge": required_age})
