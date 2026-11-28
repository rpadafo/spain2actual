import logging
import os
import shutil


logger = logging.getLogger(__name__)


def process(input_path, output_path, file_name):
    base_name = os.path.splitext(file_name)[0]
    prefix = os.environ.get("PREFIX_MONZO", "MONZO")
    csv_path = os.path.join(output_path, f"{prefix}_{base_name}.csv")
    shutil.copyfile(input_path, csv_path)
    logger.info("[Monzo] CSV copied without changes to: %s", csv_path)
