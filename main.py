from configurator import PATHS_TO_FOLDERS
from cdclear import *
from msgcore import *

def main():
    display_boot_image()

    checked_paths = check_paths(PATHS_TO_FOLDERS)
    print("The following folders will be cleaned:")
    for path in checked_paths:
        print(f" - {path}")
    print("\n[*] Close other programs for better result\n")

    choice = get_choice("Do you want to continue?")
    if choice:
        print("\n[~] Gathering items for deletion...")
        items = get_item_paths(checked_paths)
        print("[~] Deleting...")
        delete_items(items)
    else:
        print("\n[-] Canceled")

    input("\nPress [Enter] to quit the program\n")

if __name__ == "__main__":
    main()