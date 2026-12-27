import logging

from genieutils.effect import EffectCommand, Effect
from genieutils.tech import ResearchLocation, ResearchResourceCost
from genieutils.unit import AttackOrArmor, ResourceCost, TrainLocation

from mods.classes.game_state import GameState
from mods.classes.tech_tree_node_type import TechTreeNodeType
from mods.helpers.ids_aoe2 import (
    ACHAEMENIDS_CIV_ID,
    TECH_ICON_ID_ELITE_SKIRMISHER_ANTIQUITY,
    UNIT_ELITE_SKIRMISHER,
    UNIT_SKIRMISHER,
)
from mods.helpers.ids_ror import (
    AGE_ID_BRONZE,
    AGE_ID_TOOL,
    ATTACK_OR_ARMOR_ARCHERS,
    ATTACK_OR_ARMOR_CAV_ARCHERS,
    ATTACK_OR_ARMOR_MELEE,
    ATTACK_OR_ARMOR_PIERCE,
    ATTACK_OR_ARMOR_SKIRMISHERS,
    ATTACK_OR_ARMOR_SPEARMEN,
    ATTRIBUTE_ATTACK,
    ATTRIBUTE_LINE_OF_SIGHT,
    ATTRIBUTE_MAX_RANGE,
    ATTRIBUTE_POPULATION,
    BUILDING_BARRACKS,
    EFFECT_ALCHEMY,
    EFFECT_ARTISANSHIP,
    EFFECT_CRAFTSMANSHIP,
    EFFECT_LOGISTICS,
    EFFECT_WOODWORKING,
    HOTKEY_GROUP_BARRACKS,
    LANGUAGE_DLL_NAME_TECH_ELITE_JAVELINEER,
    LANGUAGE_DLL_NAME_UNIT_ELITE_JAVELINEER,
    LANGUAGE_DLL_NAME_UNIT_JAVELINEER,
    STRING_HOTKEY_SLINGER_TRAIN,
    STRING_HOTKEY_SLINGER_UPGRADES,
    TECH_BRONZE_AGE,
    TECH_TOOL_AGE,
    TYPE_ATTRIBUTE_MODIFIER_PLUS_MINUS,
    TYPE_ATTRIBUTE_MODIFIER_SET,
    TYPE_ENABLE_UNIT,
    TYPE_GOLD,
    TYPE_UPGRADE_UNIT,
    TYPE_WOOD,
    UNIT_CLASS_HAND_CANNONEER,
)
from mods.helpers.lang_helper import id_for_string_index_list
from mods.helpers.util import add_string_index_to_hotkey, add_to_futuraveilableunits, add_unit_from_aoe2

logger = logging.getLogger(__name__)


def add_javelineer(game_state: GameState, unit_line_disabled: dict):
    logger.debug("Adding Javelineer to all civs")
    add_unit_from_aoe2(
        game_state,
        unit_line_disabled,
        new_unit_name="Javelineer",
        required_age=AGE_ID_TOOL,
        reference_civ_id=ACHAEMENIDS_CIV_ID,
        reference_unit_id=UNIT_SKIRMISHER,
        reference_tech_icon_id=None,
        language_dll_name=LANGUAGE_DLL_NAME_UNIT_JAVELINEER,
        language_dll_help=r"Train <b>Javelineer<b> (<cost>)\nRoman regional anti-archer Skirmisher that cannot attack at close range. Strong vs. Ranged Soldiers and Spearman-line. Weak vs. units at close range.\n<GREY><i>Upgrades: attack, range (Market); pierce armor (Storage Pit); attack, accuracy, population space, creation speed (Government Center); to Elite Javelineer (Barracks).<i><DEFAULT>\n<hp> <attack> <armor> <piercearmor> <range>",
        language_name_string="Javelineer",
        train_location_unit_id=BUILDING_BARRACKS,
        train_location_button_id=3,
        node_type=TechTreeNodeType.REGIONAL_UNIT,
        parent_node_type=TechTreeNodeType.BUILDING_TECH,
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
        displayed_attack=3,
        attacks=[
            AttackOrArmor(class_=ATTACK_OR_ARMOR_PIERCE, amount=3),
            AttackOrArmor(class_=ATTACK_OR_ARMOR_ARCHERS, amount=10),
            AttackOrArmor(class_=ATTACK_OR_ARMOR_CAV_ARCHERS, amount=0),
            AttackOrArmor(class_=ATTACK_OR_ARMOR_SPEARMEN, amount=1),
        ],
        displayed_melee_armour=0,
        displayed_pierce_armour=3,
        armours=[
            AttackOrArmor(class_=ATTACK_OR_ARMOR_MELEE, amount=0),
            AttackOrArmor(class_=ATTACK_OR_ARMOR_PIERCE, amount=3),
            AttackOrArmor(class_=ATTACK_OR_ARMOR_SKIRMISHERS, amount=0),
        ],
        hit_points=30,
        speed=1.0,
        line_of_sight=7.0,
        search_radius=7.0,
        max_range=5.0,
        min_range=1.0,
        displayed_range=5.0,
        accuracy_percent=100,
        accuracy_dispersion=0.0,
        reload_time=3.0,
        displayed_reload_time=3.0,
        class_=UNIT_CLASS_HAND_CANNONEER,
    )

    add_to_futuraveilableunits(
        game_state.ror_futuravailableunits,
        unit_line_disabled,
        unit_line_index=0,
        new_unit_or_tech_id=game_state.new_units["Javelineer"],
        new_unit_or_tech_name="Javelineer",
        required_age=AGE_ID_TOOL,
        train_location_unit_id=BUILDING_BARRACKS,
    )

    logger.debug("Linking Javelineer to Slinger train hotkey")
    add_string_index_to_hotkey(
        game_state.ror_hotkeys,
        string_hotkey_id=STRING_HOTKEY_SLINGER_TRAIN,
        string_index_item=id_for_string_index_list(LANGUAGE_DLL_NAME_UNIT_JAVELINEER),
        hotkey_group_index=HOTKEY_GROUP_BARRACKS,
    )

    logger.debug("Making Logistics affect Javelineer")
    game_state.ror_data.effects[EFFECT_LOGISTICS].effect_commands.append(
        EffectCommand(
            type=TYPE_ATTRIBUTE_MODIFIER_SET,
            a=game_state.new_units["Javelineer"],
            b=-1,
            c=ATTRIBUTE_POPULATION,
            d=-0.5,
        )
    )

    logger.debug("Making Alchemy affect Javelineer")
    game_state.ror_data.effects[EFFECT_ALCHEMY].effect_commands.append(
        EffectCommand(
            type=TYPE_ATTRIBUTE_MODIFIER_PLUS_MINUS,
            a=game_state.new_units["Javelineer"],
            b=-1,
            c=ATTRIBUTE_ATTACK,
            d=769.0,
        )
    )

    logger.debug("Making wood upgrades affect Javelineer")
    for effect in [EFFECT_ARTISANSHIP, EFFECT_WOODWORKING, EFFECT_CRAFTSMANSHIP]:
        game_state.ror_data.effects[effect].effect_commands.append(
            EffectCommand(
                type=TYPE_ATTRIBUTE_MODIFIER_PLUS_MINUS,
                a=game_state.new_units["Javelineer"],
                b=-1,
                c=ATTRIBUTE_LINE_OF_SIGHT,
                d=1.0,
            )
        )
        game_state.ror_data.effects[effect].effect_commands.append(
            EffectCommand(
                type=TYPE_ATTRIBUTE_MODIFIER_PLUS_MINUS,
                a=game_state.new_units["Javelineer"],
                b=-1,
                c=ATTRIBUTE_MAX_RANGE,
                d=1.0,
            )
        )


def add_elite_javelineer(game_state: GameState, unit_line_disabled: dict):
    logger.debug("Adding Elite Javelineer to all civs")
    add_unit_from_aoe2(
        game_state,
        unit_line_disabled,
        new_unit_name="Elite Javelineer",
        required_age=AGE_ID_BRONZE,
        reference_civ_id=ACHAEMENIDS_CIV_ID,
        reference_unit_id=UNIT_ELITE_SKIRMISHER,
        reference_tech_icon_id=TECH_ICON_ID_ELITE_SKIRMISHER_ANTIQUITY,
        language_dll_name=LANGUAGE_DLL_NAME_UNIT_ELITE_JAVELINEER,
        language_dll_help=r"Train <b>Elite Javelineer<b> (<cost>)\nRoman regional anti-archer Skirmisher that cannot attack at close range. Strong vs. Ranged Soldiers and Spearman-line. Weak vs. units at close range.\n<GREY><i>Upgrades: attack, range (Market); pierce armor (Storage Pit); attack, accuracy, population space, creation speed (Government Center).<i><DEFAULT>\n<hp> <attack> <armor> <piercearmor> <range>",
        language_name_string=r"Elite\nJavelineer",
        train_location_unit_id=BUILDING_BARRACKS,
        train_location_button_id=3,
        node_type=TechTreeNodeType.REGIONAL_UNIT,
        parent_node_type=TechTreeNodeType.REGIONAL_UNIT,
        is_unit_upgrade=True,
        parent_id=game_state.new_units["Javelineer"],
        unit_line_index=1,
        tech_name=r"Elite Javelineer",
        tech_language_dll_description_text="Upgrade to Elite Javelineer",
        tech_language_dll_help_text=r"Upgrade to <b>Elite Javelineer<b> (<cost>)\nUpgrades your Javelineers and lets you train Elite Javelineers, which are stronger and better armored.",
        tech_effect_commands=[{"type": TYPE_UPGRADE_UNIT, "a": game_state.new_units["Javelineer"]}],
        tech_required_tech_1=game_state.new_techs["Javelineer (make avail)"],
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
                hot_key_id=id_for_string_index_list(LANGUAGE_DLL_NAME_TECH_ELITE_JAVELINEER),
            ),
        ],
        tech_language_dll_name_id=LANGUAGE_DLL_NAME_TECH_ELITE_JAVELINEER,
        resource_costs=None,
        displayed_attack=6,
        attacks=[
            AttackOrArmor(class_=ATTACK_OR_ARMOR_PIERCE, amount=6),
            AttackOrArmor(class_=ATTACK_OR_ARMOR_ARCHERS, amount=16),
            AttackOrArmor(class_=ATTACK_OR_ARMOR_CAV_ARCHERS, amount=2),
            AttackOrArmor(class_=ATTACK_OR_ARMOR_SPEARMEN, amount=2),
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
        reload_time=3.0,
        displayed_reload_time=3.0,
        class_=UNIT_CLASS_HAND_CANNONEER,
    )

    add_to_futuraveilableunits(
        game_state.ror_futuravailableunits,
        unit_line_disabled,
        unit_line_index=1,
        new_unit_or_tech_id=game_state.new_techs["Elite Javelineer"],
        new_unit_or_tech_name="Elite Javelineer",
        required_age=AGE_ID_BRONZE,
        train_location_unit_id=BUILDING_BARRACKS,
        is_tech=True,
    )

    logger.debug("Linking Elite Javelineer to Slinger train hotkey")
    add_string_index_to_hotkey(
        game_state.ror_hotkeys,
        string_hotkey_id=STRING_HOTKEY_SLINGER_TRAIN,
        string_index_item=id_for_string_index_list(LANGUAGE_DLL_NAME_UNIT_ELITE_JAVELINEER),
        hotkey_group_index=HOTKEY_GROUP_BARRACKS,
    )

    logger.debug("Linking Elite Javelineer upgrade to Elite Slinger upgrade hotkey")
    add_string_index_to_hotkey(
        game_state.ror_hotkeys,
        string_hotkey_id=STRING_HOTKEY_SLINGER_UPGRADES,
        string_index_item=id_for_string_index_list(LANGUAGE_DLL_NAME_TECH_ELITE_JAVELINEER),
        hotkey_group_index=HOTKEY_GROUP_BARRACKS,
    )

    logger.debug("Making Logistics affect Elite Javelineer")
    game_state.ror_data.effects[EFFECT_LOGISTICS].effect_commands.append(
        EffectCommand(
            type=TYPE_ATTRIBUTE_MODIFIER_SET,
            a=game_state.new_units["Elite Javelineer"],
            b=-1,
            c=ATTRIBUTE_POPULATION,
            d=-0.5,
        )
    )

    logger.debug("Making Alchemy affect Elite Javelineer")
    game_state.ror_data.effects[EFFECT_ALCHEMY].effect_commands.append(
        EffectCommand(
            type=TYPE_ATTRIBUTE_MODIFIER_PLUS_MINUS,
            a=game_state.new_units["Elite Javelineer"],
            b=-1,
            c=ATTRIBUTE_ATTACK,
            d=769.0,
        )
    )

    logger.debug("Making wood upgrades affect Elite Javelineer")
    for effect in [EFFECT_ARTISANSHIP, EFFECT_WOODWORKING, EFFECT_CRAFTSMANSHIP]:
        game_state.ror_data.effects[effect].effect_commands.append(
            EffectCommand(
                type=TYPE_ATTRIBUTE_MODIFIER_PLUS_MINUS,
                a=game_state.new_units["Elite Javelineer"],
                b=-1,
                c=ATTRIBUTE_LINE_OF_SIGHT,
                d=1.0,
            )
        )
        game_state.ror_data.effects[effect].effect_commands.append(
            EffectCommand(
                type=TYPE_ATTRIBUTE_MODIFIER_PLUS_MINUS,
                a=game_state.new_units["Elite Javelineer"],
                b=-1,
                c=ATTRIBUTE_MAX_RANGE,
                d=1.0,
            )
        )


def mod(game_state: GameState):
    javelineer_line_disabled = {
        "Assyrian": [1, 1],
        "Babylonian": [1, 1],
        "Carthage": [0, 0],
        "Choson": [1, 1],
        "Egyptian": [1, 1],
        "Greek": [1, 1],
        "Hittite": [1, 1],
        "Macedonian": [0, 0],
        "Minoan": [1, 1],
        "Palmyra": [0, 0],
        "Persian": [1, 1],
        "Phoenician": [1, 1],
        "Roman": [0, 0],
        "Shang": [1, 1],
        "Sumerian": [1, 1],
        "Lac Viet": [1, 1],
        "Yamato": [1, 1],
    }

    # TODO: ajustar os stats
    # TODO: classe deve ser arqueiro, mas será que deve ser afetado por armadura de arqueiro? Talvez algo específico...
    #      precisa ser afetado por Logistics e Alchemy. Precisa ser afetado por escudos (pierce) de infantaria, mas não armadura melee.
    logger.info("🆕 Adding Javelineer-line:")
    add_javelineer(game_state, unit_line_disabled=javelineer_line_disabled)
    add_elite_javelineer(game_state, unit_line_disabled=javelineer_line_disabled)
