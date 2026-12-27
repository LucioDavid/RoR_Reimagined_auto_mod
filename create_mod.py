import argparse
import logging
import time

from datetime import datetime, timezone
from dotenv import load_dotenv
from pathlib import Path

from mods.classes.game_state import GameState
from mods.helpers.files import (
    ROR_DAT_FOLDER_PATH,
    ROR_TEXTURES_INGAME_FOLDER_PATH,
    ROR_UNIT_GRAPHICS_FOLDER_PATH,
)
from mods import bowman_line, javelineer_line, slinger_line, spearman_line

logger = logging.getLogger(__name__)


def ensure_dist_dat_folder():
    logger.debug(rf"Ensure dat folder dist\{ROR_DAT_FOLDER_PATH}")
    Path(rf"dist\{ROR_DAT_FOLDER_PATH}").mkdir(parents=True, exist_ok=True)


def ensure_dist_drs_graphics_folder():
    logger.debug(rf"Ensure language en folder dist\{ROR_UNIT_GRAPHICS_FOLDER_PATH}")
    Path(rf"dist\{ROR_UNIT_GRAPHICS_FOLDER_PATH}").mkdir(parents=True, exist_ok=True)


def ensure_dist_icons_folder():
    for icon_type in ["tech"]:
        logger.debug(rf"Ensure icons dist\{ROR_TEXTURES_INGAME_FOLDER_PATH}\{icon_type} folder")
        Path(rf"dist\{ROR_TEXTURES_INGAME_FOLDER_PATH}\{icon_type}").mkdir(parents=True, exist_ok=True)


def main():
    start = time.time()
    parser = argparse.ArgumentParser(
        prog="create_mod",
        description="Programmatically mod Genie engine dat files of "
        " Age of Empires II Definitive Edition: Return of Rome",
    )
    parser.add_argument("--log-to-file", action=argparse.BooleanOptionalAction)
    parser.add_argument("--loglevel", choices=["info", "debug"], required=False, default="info")
    args = parser.parse_args()
    log_level = {
        "debug": logging.DEBUG,
        "info": logging.INFO,
    }
    log_filename = None
    if args.log_to_file:
        log_filename = f"create_mod_{datetime.now(timezone.utc).strftime('%Y%m%d%H%M%S')}.log"
    logging.basicConfig(filename=log_filename, level=log_level[args.loglevel])

    logger.info("Loading game state")
    game_state = GameState()

    logger.info("Creating dist directories")
    ensure_dist_dat_folder()
    ensure_dist_drs_graphics_folder()
    ensure_dist_icons_folder()

    logger.info("Applying mods")
    bowman_line.mod(game_state)
    slinger_line.mod(game_state)
    javelineer_line.mod(game_state)
    spearman_line.mod(game_state)

    # TODO: mod unit_lines.json (what is it used for?)
    # TODO: tech tree preview (do only after having all units)
    # TODO: balance everything (14!)

    logger.info("Saving files")
    game_state.save()

    end = time.time()
    logger.info(f"Took {end - start:.2f} seconds")


if __name__ == "__main__":
    main()
