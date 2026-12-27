import logging

from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand, Effect
from genieutils.tech import ResearchLocation, ResearchResourceCost
from genieutils.unit import AttackOrArmor, ResourceCost, TrainLocation

from mods.classes.game_state import GameState
from mods.classes.tech_tree_node_type import TechTreeNodeType
from mods.helpers.ids_aoe2 import ACHAEMENIDS_CIV_ID, UNIT_RHODIAN_SLINGER
from mods.helpers.ids_ror import (
    AGE_ID_BRONZE,
    ATTACK_OR_ARMOR_ARCHERS,
    ATTACK_OR_ARMOR_CAV_ARCHERS,
    ATTACK_OR_ARMOR_MELEE,
    ATTACK_OR_ARMOR_PIERCE,
    ATTACK_OR_ARMOR_SKIRMISHERS,
    ATTACK_OR_ARMOR_SPEARMEN,
    ATTACK_OR_ARMOR_STONE_WALLS_GATES_TOWERS,
    ATTRIBUTE_ATTACK,
    ATTRIBUTE_LINE_OF_SIGHT,
    ATTRIBUTE_MAX_RANGE,
    ATTRIBUTE_POPULATION,
    BUILDING_BARRACKS,
    EFFECT_ALCHEMY,
    EFFECT_LOGISTICS,
    EFFECT_SIEGECRAFT,
    EFFECT_STONE_MINING,
    HOTKEY_GROUP_BARRACKS,
    ICON_CLASS_ELITE_SLINGER,
    LANGUAGE_DLL_NAME_TECH_ELITE_SLINGER,
    LANGUAGE_DLL_NAME_UNIT_ELITE_SLINGER,
    LANGUAGE_DLL_NAME_UNIT_SLINGER,
    STRING_HOTKEY_SLINGER_TRAIN,
    STRING_HOTKEY_SLINGER_UPGRADES,
    TECH_BRONZE_AGE,
    TECH_SLINGER,
    TYPE_ATTRIBUTE_MODIFIER_PLUS_MINUS,
    TYPE_ATTRIBUTE_MODIFIER_SET,
    TYPE_FOOD,
    TYPE_GOLD,
    TYPE_POPULATION_HEADROOM,
    TYPE_UPGRADE_UNIT,
    TYPE_WOOD,
    UNIT_CLASS_HAND_CANNONEER,
    UNIT_SLINGER,
)
from mods.helpers.lang_helper import id_for_string_index_list, language_dll_help_id
from mods.helpers.util import (
    add_string_index_to_hotkey,
    add_to_futuraveilableunits,
    add_train_hotkey,
    add_unit_from_aoe2,
    disable_unit,
)

logger = logging.getLogger(__name__)


def modify_slinger(game_state: GameState, unit_line_disabled: dict):
    disable_unit(
        game_state,
        unit_line_disabled,
        unit_line_index=0,
        tech_id=TECH_SLINGER,
        unit_id=UNIT_SLINGER,
        building_id=BUILDING_BARRACKS,
    )

    logger.debug("Changing Slinger language help to mention upgrade to Elite Slinger")
    logger.debug("[old]: %s" % game_state.ror_strings_en[f"{language_dll_help_id(LANGUAGE_DLL_NAME_UNIT_SLINGER)}"])
    game_state.ror_modded_strings_en[f"{language_dll_help_id(LANGUAGE_DLL_NAME_UNIT_SLINGER)}"] = (
        r"Train <b>Slinger<b> (<cost>)\nAnti-archer Skirmisher that cannot attack at close range. Strong vs. archers and Spearman-line, towers and walls. Weak vs. other units.\n<GREY><i>Upgrades: attack, range (Market); pierce armor (Storage Pit), attack, accuracy, population space (Government Center); to Elite Slinger (Barracks).<i><DEFAULT>\n<hp> <attack> <armor> <piercearmor> <range>"
    )
    logger.debug(
        "[new]: %s" % game_state.ror_modded_strings_en[f"{language_dll_help_id(LANGUAGE_DLL_NAME_UNIT_SLINGER)}"]
    )

    logger.debug("Changing Slinger-line train hotkey text")
    game_state.ror_modded_strings_en[f"{STRING_HOTKEY_SLINGER_TRAIN}"] = "Slinger-line, Javelineer-line"

    logger.debug("Changing Slinger stats of all civs")
    for civ in game_state.ror_data.civs:
        slinger = civ.units[UNIT_SLINGER]
        slinger.creatable.resource_costs = (
            ResourceCost(type=TYPE_FOOD, amount=40, flag=1),
            ResourceCost(type=TYPE_WOOD, amount=20, flag=1),
            ResourceCost(type=TYPE_POPULATION_HEADROOM, amount=1, flag=0),
        )

        logger.debug(
            f"[old][{civ.name}] - displayed_attack: {slinger.type_50.displayed_attack} - attacks: {slinger.type_50.attacks}"
        )
        slinger.type_50.displayed_attack = 2
        slinger.type_50.attacks = [
            AttackOrArmor(class_=ATTACK_OR_ARMOR_PIERCE, amount=2),
            AttackOrArmor(class_=ATTACK_OR_ARMOR_ARCHERS, amount=3),
            AttackOrArmor(class_=ATTACK_OR_ARMOR_STONE_WALLS_GATES_TOWERS, amount=3),
            AttackOrArmor(class_=ATTACK_OR_ARMOR_CAV_ARCHERS, amount=0),
            AttackOrArmor(class_=ATTACK_OR_ARMOR_SPEARMEN, amount=2),
        ]
        logger.debug(
            f"[new][{civ.name}] - displayed_attack: {slinger.type_50.displayed_attack} - attacks: {slinger.type_50.attacks}"
        )

        logger.debug(
            f"[old][{civ.name}] - displayed armor melee/pierce: {slinger.type_50.displayed_melee_armour}/{slinger.creatable.displayed_pierce_armour} - armors: {slinger.type_50.armours}"
        )
        slinger.type_50.displayed_melee_armour = 0
        slinger.creatable.displayed_pierce_armour = 3
        slinger.type_50.armours = [
            AttackOrArmor(class_=ATTACK_OR_ARMOR_MELEE, amount=0),
            AttackOrArmor(class_=ATTACK_OR_ARMOR_PIERCE, amount=3),
            AttackOrArmor(class_=ATTACK_OR_ARMOR_SKIRMISHERS, amount=0),
        ]
        logger.debug(
            f"[new][{civ.name}] - displayed armor melee/pierce: {slinger.type_50.displayed_melee_armour}/{slinger.creatable.displayed_pierce_armour} - armors: {slinger.type_50.armours}"
        )

        logger.debug(
            f"[old][{civ.name}] - line_of_sight/search_radius: {slinger.line_of_sight}/{slinger.bird.search_radius} - max_range/min_range (displayed_range): {slinger.type_50.max_range}/{slinger.type_50.min_range} ({slinger.type_50.displayed_range})"
        )
        slinger.line_of_sight = 7.0
        slinger.bird.search_radius = 7.0
        slinger.type_50.max_range = 5.0
        slinger.type_50.min_range = 1.0
        slinger.type_50.displayed_range = 5.0
        logger.debug(
            f"[new][{civ.name}] - line_of_sight/search_radius: {slinger.line_of_sight}/{slinger.bird.search_radius} - max_range/min_range (displayed_range): {slinger.type_50.max_range}/{slinger.type_50.min_range} ({slinger.type_50.displayed_range})"
        )

    logger.debug("Making stone upgrades affect Slinger by unit ID instead of class")
    for effect in [EFFECT_STONE_MINING, EFFECT_SIEGECRAFT]:
        for effect_command in game_state.ror_data.effects[effect].effect_commands:
            plus_one_range = EffectCommand(
                type=TYPE_ATTRIBUTE_MODIFIER_PLUS_MINUS,
                a=-1,
                b=UNIT_CLASS_HAND_CANNONEER,
                c=ATTRIBUTE_MAX_RANGE,
                d=1.0,
            )
            if effect_command == plus_one_range:
                effect_command.a = UNIT_SLINGER
                effect_command.b = -1

            plus_one_los = EffectCommand(
                type=TYPE_ATTRIBUTE_MODIFIER_PLUS_MINUS,
                a=-1,
                b=UNIT_CLASS_HAND_CANNONEER,
                c=ATTRIBUTE_LINE_OF_SIGHT,
                d=1.0,
            )
            if effect_command == plus_one_los:
                effect_command.a = UNIT_SLINGER
                effect_command.b = -1

            plus_one_attack = EffectCommand(
                type=TYPE_ATTRIBUTE_MODIFIER_PLUS_MINUS,
                a=-1,
                b=UNIT_CLASS_HAND_CANNONEER,
                c=ATTRIBUTE_ATTACK,
                d=769.0,
            )
            if effect_command == plus_one_attack:
                effect_command.a = UNIT_SLINGER
                effect_command.b = -1


def add_elite_slinger(game_state: GameState, unit_line_disabled: dict):
    logger.debug("Adding Slinger-line upgrades hotkey")
    add_train_hotkey(
        game_state.ror_hotkeys,
        game_state.ror_modded_strings_en,
        string_hotkey_id=STRING_HOTKEY_SLINGER_UPGRADES,
        string_hotkey_text="Tech: Elite Slinger, Elite Javelineer",
        string_index_list=[id_for_string_index_list(LANGUAGE_DLL_NAME_TECH_ELITE_SLINGER)],
        data_name="BARRACKS_SLINGER_UPGRADES",
        key_definitive="D",
        key_left_handed="K",
        hotkey_group_index=HOTKEY_GROUP_BARRACKS,
    )

    logger.debug("Adding Elite Slinger to all civs")
    add_unit_from_aoe2(
        game_state,
        unit_line_disabled,
        new_unit_name="Elite Slinger",
        required_age=AGE_ID_BRONZE,
        reference_civ_id=ACHAEMENIDS_CIV_ID,
        reference_unit_id=UNIT_RHODIAN_SLINGER,
        reference_tech_icon_id=r"assets\tech\Elite_Slinger.dds",
        tech_icon_class=ICON_CLASS_ELITE_SLINGER,
        language_dll_name=LANGUAGE_DLL_NAME_UNIT_ELITE_SLINGER,
        language_dll_help=r"Train <b>Elite Slinger<b> (<cost>)\nAnti-archer Skirmisher that cannot attack at close range. Strong vs. archers and Spearman-line, towers and walls. Weak vs. other units.\n<GREY><i>Upgrades: attack, range (Market); pierce armor (Storage Pit), attack, accuracy, population space (Government Center).<i><DEFAULT>\n<hp> <attack> <armor> <piercearmor> <range>",
        language_name_string="Elite Slinger",
        train_location_unit_id=BUILDING_BARRACKS,
        train_location_button_id=3,
        train_time=30,
        node_type=TechTreeNodeType.UNIT_UPGRADE,
        parent_node_type=TechTreeNodeType.UNIT,
        parent_id=UNIT_SLINGER,
        unit_line_index=1,
        tech_name="Elite Slinger",
        tech_language_dll_description_text="Upgrade to Elite Slinger",
        tech_language_dll_help_text=r"Upgrade to <b>Elite Slinger<b> (<cost>)\nUpgrades your Slingers and lets you train Elite Slingers, which are stronger and better armored.",
        tech_effect_commands=[{"type": TYPE_UPGRADE_UNIT, "a": UNIT_SLINGER}],
        tech_required_tech_1=TECH_SLINGER,
        tech_required_tech_2=TECH_BRONZE_AGE,
        tech_resource_costs=(
            ResearchResourceCost(type=TYPE_WOOD, amount=230, flag=1),
            ResearchResourceCost(type=TYPE_GOLD, amount=130, flag=1),
            ResearchResourceCost(type=-1, amount=0, flag=0),
        ),
        tech_required_tech_count=2,
        tech_research_locations=[
            ResearchLocation(
                location_id=BUILDING_BARRACKS,
                research_time=50,
                button_id=8,
                hot_key_id=id_for_string_index_list(LANGUAGE_DLL_NAME_TECH_ELITE_SLINGER),
            ),
        ],
        resource_costs=(
            ResourceCost(type=TYPE_FOOD, amount=40, flag=1),
            ResourceCost(type=TYPE_WOOD, amount=20, flag=1),
            ResourceCost(type=TYPE_POPULATION_HEADROOM, amount=1, flag=0),
        ),
        tech_language_dll_name_id=LANGUAGE_DLL_NAME_TECH_ELITE_SLINGER,
        displayed_attack=3,
        attacks=[
            AttackOrArmor(class_=ATTACK_OR_ARMOR_PIERCE, amount=3),
            AttackOrArmor(class_=ATTACK_OR_ARMOR_ARCHERS, amount=4),
            AttackOrArmor(class_=ATTACK_OR_ARMOR_STONE_WALLS_GATES_TOWERS, amount=3),
            AttackOrArmor(class_=ATTACK_OR_ARMOR_CAV_ARCHERS, amount=2),
            AttackOrArmor(class_=ATTACK_OR_ARMOR_SPEARMEN, amount=4),
        ],
        displayed_melee_armour=0,
        displayed_pierce_armour=4,
        armours=[
            AttackOrArmor(class_=ATTACK_OR_ARMOR_MELEE, amount=0),
            AttackOrArmor(class_=ATTACK_OR_ARMOR_PIERCE, amount=4),
            AttackOrArmor(class_=ATTACK_OR_ARMOR_SKIRMISHERS, amount=0),
        ],
        hit_points=35,
        speed=1.0,
        line_of_sight=8.0,
        search_radius=8.0,
        max_range=6.0,
        min_range=1.0,
        displayed_range=6.0,
        accuracy_percent=100,
        accuracy_dispersion=0.0,
        reload_time=1.5,
        displayed_reload_time=1.5,
        class_=UNIT_CLASS_HAND_CANNONEER,
    )

    logger.debug("Linking Elite Slinger to Slinger train hotkey")
    add_string_index_to_hotkey(
        game_state.ror_hotkeys,
        string_hotkey_id=STRING_HOTKEY_SLINGER_TRAIN,
        string_index_item=id_for_string_index_list(LANGUAGE_DLL_NAME_UNIT_ELITE_SLINGER),
        hotkey_group_index=HOTKEY_GROUP_BARRACKS,
    )

    add_to_futuraveilableunits(
        game_state.ror_futuravailableunits,
        unit_line_disabled,
        unit_line_index=1,
        new_unit_or_tech_id=game_state.new_techs["Elite Slinger"],
        new_unit_or_tech_name="Elite Slinger",
        required_age=AGE_ID_BRONZE,
        train_location_unit_id=BUILDING_BARRACKS,
        is_tech=True,
    )

    logger.debug("Making Logistics affect Elite Slinger")
    game_state.ror_data.effects[EFFECT_LOGISTICS].effect_commands.append(
        EffectCommand(
            type=TYPE_ATTRIBUTE_MODIFIER_SET,
            a=game_state.new_units["Elite Slinger"],
            b=-1,
            c=ATTRIBUTE_POPULATION,
            d=-0.5,
        )
    )

    logger.debug("Making Alchemy affect Elite Slinger")
    game_state.ror_data.effects[EFFECT_ALCHEMY].effect_commands.append(
        EffectCommand(
            type=TYPE_ATTRIBUTE_MODIFIER_PLUS_MINUS,
            a=game_state.new_units["Elite Slinger"],
            b=-1,
            c=ATTRIBUTE_ATTACK,
            d=769.0,
        )
    )

    logger.debug("Making stone upgrades affect Elite Slinger")
    for effect in [EFFECT_STONE_MINING, EFFECT_SIEGECRAFT]:
        game_state.ror_data.effects[effect].effect_commands.append(
            EffectCommand(
                type=TYPE_ATTRIBUTE_MODIFIER_PLUS_MINUS,
                a=game_state.new_units["Elite Slinger"],
                b=-1,
                c=ATTRIBUTE_MAX_RANGE,
                d=1.0,
            )
        )
        game_state.ror_data.effects[effect].effect_commands.append(
            EffectCommand(
                type=TYPE_ATTRIBUTE_MODIFIER_PLUS_MINUS,
                a=game_state.new_units["Elite Slinger"],
                b=-1,
                c=ATTRIBUTE_LINE_OF_SIGHT,
                d=1.0,
            )
        )
        game_state.ror_data.effects[effect].effect_commands.append(
            EffectCommand(
                type=TYPE_ATTRIBUTE_MODIFIER_PLUS_MINUS,
                a=game_state.new_units["Elite Slinger"],
                b=-1,
                c=ATTRIBUTE_ATTACK,
                d=769.0,
            )
        )


def mod(game_state: GameState):
    slinger_line_disabled = {
        "Assyrian": [0, 1],
        "Babylonian": [0, 0],
        "Carthage": [1, 1],
        "Choson": [0, 0],
        "Egyptian": [0, 0],
        "Greek": [0, 0],
        "Hittite": [0, 1],
        "Macedonian": [1, 1],
        "Minoan": [0, 0],
        "Palmyra": [1, 1],
        "Persian": [0, 0],
        "Phoenician": [0, 0],
        "Roman": [1, 1],
        "Shang": [0, 0],
        "Sumerian": [0, 0],
        "Lac Viet": [0, 0],
        "Yamato": [0, 0],
    }

    logger.info("🛠️ Applying Slinger-line modifications:")
    modify_slinger(game_state, unit_line_disabled=slinger_line_disabled)
    add_elite_slinger(game_state, unit_line_disabled=slinger_line_disabled)
