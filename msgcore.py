from configurator import BOOT_IMAGE

def display_boot_image():
    print(BOOT_IMAGE)

def get_choice(msg: str) -> bool:
    print(f"[?] {msg}")
    while True:
        choice = input("[yes(y) / no(n)]: ")
        if choice in ["yes", "y"]:
            return True
        elif choice in ["no", "n"]:
            return False
        else:
            print("[x] Invalid response")