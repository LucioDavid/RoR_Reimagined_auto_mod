import logging

from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand, Effect
from genieutils.tech import ResearchLocation, ResearchResourceCost, Tech
from genieutils.unit import TrainLocation

from mods.helpers.ids_aoe2 import (
    ACHAEMENIDS_CIV_ID,
    TECH_ICON_ID_HALBERDIER_ANTIQUITY,
    TECH_ICON_ID_PIKEMAN_ANTIQUITY,
    UNIT_HALBERDIER,
    UNIT_PIKEMAN,
    UNIT_SPEARMAN,
)
from mods.helpers.ids_ror import (
    AGE_ID_BRONZE,
    AGE_ID_IRON,
    AGE_ID_TOOL,
    BUILDING_BARRACKS,
    HOTKEY_GROUP_BARRACKS,
    LANGUAGE_DLL_NAME_TECH_ELITE_GUARDSMAN,
    LANGUAGE_DLL_NAME_TECH_GUARDSMAN,
    LANGUAGE_DLL_NAME_UNIT_ELITE_GUARDSMAN,
    LANGUAGE_DLL_NAME_UNIT_GUARDSMAN,
    LANGUAGE_DLL_NAME_UNIT_SPEARMAN,
    STRING_HOTKEY_SPEARMAN_TRAIN,
    STRING_HOTKEY_SPEARMAN_UPGRADES,
    TECH_BRONZE_AGE,
    TECH_IRON_AGE,
    TECH_TOOL_AGE,
    TYPE_ENABLE_UNIT,
    TYPE_FOOD,
    TYPE_GOLD,
    TYPE_UPGRADE_UNIT,
)
from mods.helpers.lang_helper import (
    id_for_string_index_list,
)
from mods.helpers.util import (
    add_to_futuraveilableunits,
    add_train_hotkey,
    add_unit_from_aoe2,
)

logger = logging.getLogger(__name__)


def add_spearman(
    aoe2_data: DatFile,
    ror_data: DatFile,
    hotkeys: dict,
    civ_tech_trees: dict,
    futuravailableunits: dict,
    aoe2_strings_en: dict,
    ror_modded_strings_en: dict,
    new_units: dict,
    new_techs: dict,
    aoe2_icons: dict,
    ror_icons: dict,
    unit_line_disabled: dict,
):
    logger.debug("Adding Spearman-line hotkey")
    add_train_hotkey(
        hotkeys,
        ror_modded_strings_en,
        string_hotkey_id=STRING_HOTKEY_SPEARMAN_TRAIN,
        string_hotkey_text="Spearman-line",
        string_index_list=[
            id_for_string_index_list(LANGUAGE_DLL_NAME_UNIT_SPEARMAN),
            id_for_string_index_list(LANGUAGE_DLL_NAME_UNIT_GUARDSMAN),
            id_for_string_index_list(LANGUAGE_DLL_NAME_UNIT_ELITE_GUARDSMAN),
        ],
        data_name="BARRACKS_CREATE_SPEARMAN",
        key_definitive="R",
        key_left_handed="O",
        hotkey_group_index=HOTKEY_GROUP_BARRACKS,
    )

    logger.debug("Adding Spearman to all civs")
    add_unit_from_aoe2(
        aoe2_data,
        ror_data,
        civ_tech_trees,
        ror_modded_strings_en,
        new_units,
        new_techs,
        aoe2_icons,
        ror_icons,
        unit_line_disabled,
        new_unit_name="Spearman",
        required_age=AGE_ID_TOOL,
        reference_civ_id=ACHAEMENIDS_CIV_ID,
        reference_unit_id=UNIT_SPEARMAN,
        reference_tech_icon_id=None,
        language_dll_name=LANGUAGE_DLL_NAME_UNIT_SPEARMAN,
        language_dll_help=r"Train <b>Spearman<b> (<cost>)\nAnti-cavalry infantry. Strong vs. Mounted Units, especially elephants. Weak vs. Ranged Soldiers and infantry.\n<GREY><i>Upgrades: attack, armor, pierce armor (Storage Pit); population space (Government Center); to Guardsman (Barracks).<i><DEFAULT>\n<hp> <attack> <armor> <piercearmor> <range>",
        language_name_string="Spearman",
        train_location_unit_id=BUILDING_BARRACKS,
        train_location_button_id=4,
        is_unit_upgrade=False,
        parent_is_unit_upgrade=False,
        parent_id=None,
        unit_line_index=0,
        tech_effect_commands=[{"type": TYPE_ENABLE_UNIT}],
        tech_required_tech_1=TECH_TOOL_AGE,
        tech_resource_costs=(
            ResearchResourceCost(type=-1, amount=0, flag=0),
            ResearchResourceCost(type=-1, amount=0, flag=0),
            ResearchResourceCost(type=-1, amount=0, flag=0),
        ),
        tech_required_tech_count=1,
        tech_research_locations=[
            ResearchLocation(location_id=-1, research_time=0, button_id=0, hot_key_id=0),
        ],
        resource_costs=None,
    )

    add_to_futuraveilableunits(
        futuravailableunits,
        unit_line_disabled,
        unit_line_index=0,
        new_unit_or_tech_id=new_units["Spearman"],
        new_unit_or_tech_name="Spearman",
        required_age=AGE_ID_TOOL,
        train_location_unit_id=BUILDING_BARRACKS,
    )


def add_guardsman(
    aoe2_data: DatFile,
    ror_data: DatFile,
    hotkeys: dict,
    civ_tech_trees: dict,
    futuravailableunits: dict,
    aoe2_strings_en: dict,
    ror_modded_strings_en: dict,
    new_units: dict,
    new_techs: dict,
    aoe2_icons: dict,
    ror_icons: dict,
    unit_line_disabled: dict,
):
    logger.debug("Adding Spearman-line upgrades hotkey")
    add_train_hotkey(
        hotkeys,
        ror_modded_strings_en,
        string_hotkey_id=STRING_HOTKEY_SPEARMAN_UPGRADES,
        string_hotkey_text="Tech: Guardsman, Elite Guardsman",
        string_index_list=[
            id_for_string_index_list(LANGUAGE_DLL_NAME_TECH_GUARDSMAN),
            id_for_string_index_list(LANGUAGE_DLL_NAME_TECH_ELITE_GUARDSMAN),
        ],
        data_name="BARRACKS_SPEARMAN_UPGRADES",
        key_definitive="F",
        key_left_handed="L",
        hotkey_group_index=HOTKEY_GROUP_BARRACKS,
    )

    logger.debug("Adding Guardsman to all civs")
    add_unit_from_aoe2(
        aoe2_data,
        ror_data,
        civ_tech_trees,
        ror_modded_strings_en,
        new_units,
        new_techs,
        aoe2_icons,
        ror_icons,
        unit_line_disabled,
        new_unit_name="Guardsman",
        required_age=AGE_ID_BRONZE,
        reference_civ_id=ACHAEMENIDS_CIV_ID,
        reference_unit_id=UNIT_PIKEMAN,
        reference_tech_icon_id=TECH_ICON_ID_PIKEMAN_ANTIQUITY,
        language_dll_name=LANGUAGE_DLL_NAME_UNIT_GUARDSMAN,
        language_dll_help=r"Train <b>Guardsman<b> (<cost>)\nAnti-cavalry infantry. Strong vs. Mounted Units, especially elephants. Weak vs. Ranged Soldiers and infantry.\n<GREY><i>Upgrades: attack, armor, pierce armor (Storage Pit); population space (Government Center); to Elite Guardsman (Barracks).<i><DEFAULT>\n<hp> <attack> <armor> <piercearmor> <range>",
        language_name_string="Guardsman",
        train_location_unit_id=BUILDING_BARRACKS,
        train_location_button_id=4,
        is_unit_upgrade=True,
        parent_is_unit_upgrade=False,
        parent_id=new_units["Spearman"],
        unit_line_index=1,
        tech_name="Guardsman",
        tech_language_dll_description_text="Upgrade to Guardsman",
        tech_language_dll_help_text=r"Upgrade to <b>Guardsman<b> (<cost>)\nUpgrades your Spearmen and lets you train Guardsmen, which are stronger.",
        tech_effect_commands=[{"type": TYPE_UPGRADE_UNIT, "a": new_units["Spearman"]}],
        tech_required_tech_1=new_techs["Spearman (make avail)"],
        tech_required_tech_2=TECH_BRONZE_AGE,
        tech_resource_costs=(
            ResearchResourceCost(type=TYPE_FOOD, amount=160, flag=1),
            ResearchResourceCost(type=TYPE_GOLD, amount=90, flag=1),
            ResearchResourceCost(type=-1, amount=0, flag=0),
        ),
        tech_required_tech_count=2,
        tech_research_locations=[
            ResearchLocation(
                location_id=BUILDING_BARRACKS,
                research_time=35,
                button_id=9,
                hot_key_id=id_for_string_index_list(LANGUAGE_DLL_NAME_TECH_GUARDSMAN),
            ),
        ],
        tech_language_dll_name_id=LANGUAGE_DLL_NAME_TECH_GUARDSMAN,
        resource_costs=None,
    )

    add_to_futuraveilableunits(
        futuravailableunits,
        unit_line_disabled,
        unit_line_index=1,
        new_unit_or_tech_id=new_techs["Guardsman"],
        new_unit_or_tech_name="Guardsman",
        required_age=AGE_ID_BRONZE,
        train_location_unit_id=BUILDING_BARRACKS,
        is_tech=True,
    )


def add_elite_guardsman(
    aoe2_data: DatFile,
    ror_data: DatFile,
    hotkeys: dict,
    civ_tech_trees: dict,
    futuravailableunits: dict,
    aoe2_strings_en: dict,
    ror_modded_strings_en: dict,
    new_units: dict,
    new_techs: dict,
    aoe2_icons: dict,
    ror_icons: dict,
    unit_line_disabled: dict,
):
    logger.debug("Adding Elite Guardsman to all civs")
    add_unit_from_aoe2(
        aoe2_data,
        ror_data,
        civ_tech_trees,
        ror_modded_strings_en,
        new_units,
        new_techs,
        aoe2_icons,
        ror_icons,
        unit_line_disabled,
        new_unit_name="Elite Guardsman",
        required_age=AGE_ID_IRON,
        reference_civ_id=ACHAEMENIDS_CIV_ID,
        reference_unit_id=UNIT_HALBERDIER,
        reference_tech_icon_id=TECH_ICON_ID_HALBERDIER_ANTIQUITY,
        language_dll_name=LANGUAGE_DLL_NAME_UNIT_ELITE_GUARDSMAN,
        language_dll_help=r"Train <b>Elite Guardsman<b> (<cost>)\nAnti-cavalry infantry. Strong vs. Mounted Units, especially elephants. Weak vs. Ranged Soldiers and infantry.\n<GREY><i>Upgrades: attack, armor, pierce armor (Storage Pit); population space (Government Center).<i><DEFAULT>\n<hp> <attack> <armor> <piercearmor> <range>",
        language_name_string=r"Elite\nGuardsman",
        train_location_unit_id=BUILDING_BARRACKS,
        train_location_button_id=4,
        is_unit_upgrade=True,
        parent_is_unit_upgrade=True,
        parent_id=new_units["Guardsman"],
        unit_line_index=2,
        tech_name="Elite Guardsman",
        tech_language_dll_description_text="Upgrade to Elite Guardsman",
        tech_language_dll_help_text=r"Upgrade to <b>Elite Guardsman<b> (<cost>)\nUpgrades your Guardsmen and lets you train Elite Guardsmen, which are stronger.",
        tech_effect_commands=[
            {"type": TYPE_UPGRADE_UNIT, "a": new_units["Spearman"]},
            {"type": TYPE_UPGRADE_UNIT, "a": new_units["Guardsman"]},
        ],
        tech_required_tech_1=new_techs["Guardsman"],
        tech_required_tech_2=TECH_IRON_AGE,
        tech_resource_costs=(
            ResearchResourceCost(type=TYPE_FOOD, amount=300, flag=1),
            ResearchResourceCost(type=TYPE_GOLD, amount=600, flag=1),
            ResearchResourceCost(type=-1, amount=0, flag=0),
        ),
        tech_required_tech_count=2,
        tech_research_locations=[
            ResearchLocation(
                location_id=BUILDING_BARRACKS,
                research_time=50,
                button_id=9,
                hot_key_id=id_for_string_index_list(LANGUAGE_DLL_NAME_TECH_ELITE_GUARDSMAN),
            ),
        ],
        tech_language_dll_name_id=LANGUAGE_DLL_NAME_TECH_ELITE_GUARDSMAN,
        resource_costs=None,
    )

    add_to_futuraveilableunits(
        futuravailableunits,
        unit_line_disabled,
        unit_line_index=2,
        new_unit_or_tech_id=new_techs["Elite Guardsman"],
        new_unit_or_tech_name="Elite Guardsman",
        required_age=AGE_ID_IRON,
        train_location_unit_id=BUILDING_BARRACKS,
        is_tech=True,
    )


def mod(
    aoe2_data: DatFile,
    ror_data: DatFile,
    hotkeys: dict,
    civ_tech_trees: dict,
    futuravailableunits: dict,
    aoe2_strings_en: dict,
    ror_modded_strings_en: dict,
    new_units: dict,
    new_techs: dict,
    aoe2_icons: dict,
    ror_icons: dict,
):
    spearman_line_disabled = {
        "Assyrian": [0, 0, 0],
        "Babylonian": [0, 0, 0],
        "Carthage": [0, 0, 0],
        "Choson": [0, 0, 1],
        "Egyptian": [0, 0, 0],
        "Greek": [0, 0, 0],
        "Hittite": [0, 0, 0],
        "Macedonian": [0, 0, 0],
        "Minoan": [0, 0, 1],
        "Palmyra": [0, 0, 0],
        "Persian": [0, 0, 1],
        "Phoenician": [0, 0, 0],
        "Roman": [0, 0, 0],
        "Shang": [0, 0, 0],
        "Sumerian": [0, 0, 0],
        "Lac Viet": [0, 0, 0],
        "Yamato": [0, 0, 0],
    }

    logger.info("🆕 Adding Spearman-line:")
    add_spearman(
        aoe2_data,
        ror_data,
        hotkeys,
        civ_tech_trees,
        futuravailableunits,
        aoe2_strings_en,
        ror_modded_strings_en,
        new_units,
        new_techs,
        aoe2_icons,
        ror_icons,
        unit_line_disabled=spearman_line_disabled,
    )

    add_guardsman(
        aoe2_data,
        ror_data,
        hotkeys,
        civ_tech_trees,
        futuravailableunits,
        aoe2_strings_en,
        ror_modded_strings_en,
        new_units,
        new_techs,
        aoe2_icons,
        ror_icons,
        unit_line_disabled=spearman_line_disabled,
    )

    add_elite_guardsman(
        aoe2_data,
        ror_data,
        hotkeys,
        civ_tech_trees,
        futuravailableunits,
        aoe2_strings_en,
        ror_modded_strings_en,
        new_units,
        new_techs,
        aoe2_icons,
        ror_icons,
        unit_line_disabled=spearman_line_disabled,
    )
