from pathlib import Path
from colorama import Fore, init
import sys

init(autoreset=True)

def visualize_directory(path: Path, level: int = 0):
    indent = "    " * level
    for item in path.iterdir():
        if item.is_dir():
            print(f"{indent}{Fore.BLUE}{item.name}/")
            visualize_directory(item, level + 1)
        else:
            print(f"{indent}{Fore.GREEN}{item.name}")

def main():
    if len(sys.argv) < 2:
        print(f"{Fore.RED}❌ Please provide a path to a directory.")
        print("Usage: python main.py <path_to_directory>")
        return
    directory = Path(sys.argv[1])
    if not directory.exists():
        print(f"{Fore.RED}❌ Provided path does not exist: {directory}")
        return
    if not directory.is_dir():
        print(f"{Fore.RED}❌ Provided path is not a directory: {directory}")
        return
    print(f"{Fore.YELLOW}📁 Directory structure for: {directory}\n")
    visualize_directory(directory)

if __name__ == "__main__":
    main()