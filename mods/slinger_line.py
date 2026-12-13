import logging

from genieutils.datfile import DatFile
from genieutils.tech import ResearchLocation, ResearchResourceCost
from genieutils.unit import AttackOrArmor, ResourceCost, TrainLocation

from mods.classes.game_state import GameState
from mods.helpers.ids_aoe2 import ACHAEMENIDS_CIV_ID, UNIT_RHODIAN_SLINGER
from mods.helpers.ids_ror import (
    AGE_ID_BRONZE,
    BUILDING_BARRACKS,
    HOTKEY_GROUP_BARRACKS,
    ICON_CLASS_ELITE_SLINGER,
    LANGUAGE_DLL_NAME_TECH_ELITE_SLINGER,
    LANGUAGE_DLL_NAME_UNIT_ELITE_SLINGER,
    LANGUAGE_DLL_NAME_UNIT_SLINGER,
    STRING_HOTKEY_SLINGER_TRAIN,
    STRING_HOTKEY_SLINGER_UPGRADES,
    TECH_BRONZE_AGE,
    TECH_SLINGER,
    TYPE_FOOD,
    TYPE_GOLD,
    TYPE_POPULATION_HEADROOM,
    TYPE_UPGRADE_UNIT,
    TYPE_WOOD,
    UNIT_SLINGER,
)
from mods.helpers.lang_helper import id_for_string_index_list, language_dll_help_id
from mods.helpers.util import (
    add_string_index_to_hotkey,
    add_to_futuraveilableunits,
    add_train_hotkey,
    add_unit_from_aoe2,
)

logger = logging.getLogger(__name__)


def modify_slinger(game_state: GameState, unit_line_disabled: dict):
    logger.debug("Changing Slinger language help to mention upgrade to Elite Slinger")
    logger.debug("[old]: %s" % game_state.ror_strings_en[f"{language_dll_help_id(LANGUAGE_DLL_NAME_UNIT_SLINGER)}"])
    game_state.ror_modded_strings_en[f"{language_dll_help_id(LANGUAGE_DLL_NAME_UNIT_SLINGER)}"] = (
        r"Train <b>Slinger<b> (<cost>)\nRanged anti-archer unit. Strong vs. archers, towers and walls. Weak vs. other units.\n<GREY><i>Upgrades: attack, range (Market); pierce armor (Storage Pit), attack, accuracy, population space (Government Center); to Elite Slinger (Barracks).<i><DEFAULT>\n<hp> <attack> <armor> <piercearmor> <range>"
    )
    logger.debug(
        "[new]: %s" % game_state.ror_modded_strings_en[f"{language_dll_help_id(LANGUAGE_DLL_NAME_UNIT_SLINGER)}"]
    )

    logger.debug("Changing Slinger-line train hotkey text")
    game_state.ror_modded_strings_en[f"{STRING_HOTKEY_SLINGER_TRAIN}"] = "Slinger-line, Javelineer-line"

    logger.debug("Changing Slinger cost of all civs")
    for civ in game_state.ror_data.civs:
        civ.units[UNIT_SLINGER].creatable.resource_costs = (
            ResourceCost(type=TYPE_FOOD, amount=40, flag=1),
            ResourceCost(type=TYPE_WOOD, amount=20, flag=1),
            ResourceCost(type=TYPE_POPULATION_HEADROOM, amount=1, flag=0),
        )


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
        language_dll_help=r"Train <b>Elite Slinger<b> (<cost>)\nRanged anti-archer unit. Strong vs. archers, towers and walls. Weak vs. other units.\n<GREY><i>Upgrades: attack, range (Market); pierce armor (Storage Pit), attack, accuracy, population space (Government Center).<i><DEFAULT>\n<hp> <attack> <armor> <piercearmor> <range>",
        language_name_string="Elite Slinger",
        train_location_unit_id=BUILDING_BARRACKS,
        train_location_button_id=3,
        train_time=22,
        is_unit_upgrade=True,
        parent_is_unit_upgrade=False,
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


def mod(game_state: GameState):
    slinger_line_disabled = {
        "Assyrian": [0, 1],
        "Babylonian": [0, 0],
        "Carthage": [0, 0],
        "Choson": [0, 0],
        "Egyptian": [0, 0],
        "Greek": [0, 0],
        "Hittite": [0, 1],
        "Macedonian": [0, 0],
        "Minoan": [0, 0],
        "Palmyra": [0, 0],
        "Persian": [0, 0],
        "Phoenician": [0, 0],
        "Roman": [0, 1],
        "Shang": [0, 0],
        "Sumerian": [0, 0],
        "Lac Viet": [0, 0],
        "Yamato": [0, 0],
    }

    logger.info("🛠️ Applying Slinger-line modifications:")
    modify_slinger(game_state, unit_line_disabled=slinger_line_disabled)
    add_elite_slinger(game_state, unit_line_disabled=slinger_line_disabled)
