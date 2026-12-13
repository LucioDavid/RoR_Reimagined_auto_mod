import json
import logging
import shlex

from dotenv import load_dotenv
from genieutils.datfile import DatFile
from os import getenv
from pathlib import Path

from mods.helpers.files import (
    AOE2_DAT_FILE_PATH,
    AOE2_STRINGS_FILE_PATH_EN,
    AOE2_UI_FOLDER_PATH,
    CIV_TECH_TREES_FILE_PATH,
    FUTURAVAILABLEUNITS_FILE_PATH,
    HOTKEYS_FILE_PATH,
    MODDED_STRINGS_FILE_PATH_EN,
    ROR_DAT_FILE_PATH,
    ROR_DAT_FOLDER_PATH,
    ROR_STRINGS_FILE_PATH_EN,
    ROR_UI_FOLDER_PATH,
)

logger = logging.getLogger(__name__)


def _load_dat_file(file_str_path: str) -> DatFile:
    logger.debug(f"Loading dat file {file_str_path}")
    return DatFile.parse(file_str_path)


def _load_json_file(file_str_path: str) -> dict:
    logger.debug(f"Loading JSON file {file_str_path}")
    with open(file_str_path) as json_data:
        return json.load(json_data)


def _load_json_files(file_str_paths: dict[str, str], base_path: Path) -> dict[str, dict]:
    data = {}
    for key, file_str_path in file_str_paths.items():
        data[key] = _load_json_file(rf"{base_path}\{file_str_path}")
    return data


def _load_en_key_value_strings(file_str_path: str) -> dict:
    ron_en_strings = {}
    with open(file_str_path, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()
            if not line or line.startswith("//"):
                continue
            lexer = shlex.shlex(line, posix=True)
            lexer.whitespace_split = True
            lexer.commenters = "//"
            parts = list(lexer)[:2]
            if len(parts) != 2:
                raise ValueError(f"Line {line_number} with unexpected format.\n{parts}")
            key, value = parts
            ron_en_strings[key] = value
    return ron_en_strings


def _save_json_file(file_path: Path, data: dict, indent_size: int | None):
    logger.debug(f"Saving JSON file {file_path}")
    file_path.parent.mkdir(parents=True, exist_ok=True)
    with open(file_path, "w") as f:
        json.dump(data, f, indent=indent_size)


def _save_json_files(file_paths: dict[str, Path], base_path: Path, data: dict, indent_size: int | None):
    for key, file_path in file_paths.items():
        _save_json_file(Path(rf"{base_path}\{file_path}"), data[key], indent_size)


def _save_language_file(file_path: Path, data: dict):
    logger.debug(f"Saving language file {file_path}")
    file_path.parent.mkdir(parents=True, exist_ok=True)
    with open(file_path, "w") as f:
        for key, value in data.items():
            f.write(f'{key} "{value}"\n')


class GameState:
    def __init__(self):
        logger.debug("📦 Loading files from RoR and AoE2")
        load_dotenv()
        self.aoe2_data = _load_dat_file(rf'{getenv("BASE_AOE2_DIR")}\{AOE2_DAT_FILE_PATH}')
        self.ror_data = _load_dat_file(rf'{getenv("BASE_AOE2_DIR")}\{ROR_DAT_FILE_PATH}')
        self.ror_hotkeys = _load_json_file(rf'{getenv("BASE_AOE2_DIR")}\{HOTKEYS_FILE_PATH}')
        self.ror_civ_tech_trees = _load_json_files(
            CIV_TECH_TREES_FILE_PATH, rf'{getenv("BASE_AOE2_DIR")}\{ROR_DAT_FOLDER_PATH}'
        )
        self.ror_futuravailableunits = _load_json_file(rf'{getenv("BASE_AOE2_DIR")}\{FUTURAVAILABLEUNITS_FILE_PATH}')
        self.aoe2_strings_en = _load_en_key_value_strings(rf'{getenv("BASE_AOE2_DIR")}\{AOE2_STRINGS_FILE_PATH_EN}')
        self.ror_strings_en = _load_en_key_value_strings(rf'{getenv("BASE_AOE2_DIR")}\{ROR_STRINGS_FILE_PATH_EN}')
        self.ror_modded_strings_en = {}
        self.aoe2_icons = _load_json_file(rf'{getenv("BASE_AOE2_DIR")}\{AOE2_UI_FOLDER_PATH}\icons.json')
        self.ror_icons = _load_json_file(rf'{getenv("BASE_AOE2_DIR")}\{ROR_UI_FOLDER_PATH}\icons.json')
        self.more_materials = _load_json_file(rf'{getenv("BASE_AOE2_DIR")}\{ROR_UI_FOLDER_PATH}\morematerials.json')
        self.new_units = {}
        self.new_techs = {}

    def save(self):
        logger.debug("💾 Saving files")

        output_dat_file_path = rf"dist\{ROR_DAT_FILE_PATH}"
        logger.debug(f"Saving dat file {output_dat_file_path}")
        self.ror_data.save(output_dat_file_path)

        _save_json_file(Path(rf"dist\{HOTKEYS_FILE_PATH}"), data=self.ror_hotkeys, indent_size=3)
        _save_json_files(
            file_paths=CIV_TECH_TREES_FILE_PATH,
            base_path=rf"dist\{ROR_DAT_FOLDER_PATH}",
            data=self.ror_civ_tech_trees,
            indent_size=2,
        )
        _save_json_file(
            Path(rf"dist\{FUTURAVAILABLEUNITS_FILE_PATH}"), data=self.ror_futuravailableunits, indent_size=2
        )
        _save_language_file(Path(rf"dist\{MODDED_STRINGS_FILE_PATH_EN}"), self.ror_modded_strings_en)
        _save_json_file(Path(rf"dist\{ROR_UI_FOLDER_PATH}\icons.json"), data=self.ror_icons, indent_size=2)
        _save_json_file(Path(rf"dist\{ROR_UI_FOLDER_PATH}\morematerials.json"), data=self.more_materials, indent_size=2)
