import os
import shutil
from configurator import BAR_FORMAT
from tqdm import tqdm

def check_paths(paths: list) -> list:
    checked = []
    for path in paths:
        try:
            os.listdir(path)
            checked.append(path)
        except OSError:
            pass
    return checked

def get_item_paths(folder_paths: list) -> list:
    item_paths = []
    for folder_path in folder_paths:
        try:
            item_list = os.listdir(folder_path)
            for item in item_list:
                item_paths.append(os.path.join(folder_path, item))
        except OSError:
            pass
    return item_paths

def delete_items(item_paths: list):
    deleted_items = 0
    skipped_items = 0
    items = tqdm(item_paths, desc = "Progress: ", bar_format = BAR_FORMAT, colour = "green", ascii = "-#")
    for item in items:
        try:
            if os.path.isfile(item) or os.path.islink(item):
                os.remove(item)
                deleted_items += 1
            if os.path.isdir(item):
                shutil.rmtree(item, onexc = lambda func, path, exc: None)
                deleted_items += 1
        except OSError:
            skipped_items += 1
    print(f"Items deleted: {deleted_items}\n"
          f"Items skipped: {skipped_items}")