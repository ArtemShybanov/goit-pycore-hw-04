from pathlib import Path

def get_cat_info(path: Path) -> dict:
    try:
        final_list = []
        with open(path, 'r', encoding='utf-8') as file:
            list_of_cats = [line.strip() for line in file.readlines()]
            details = [el.split(",") for el in list_of_cats]
            for cat in details:
                cat_dict = {
                        "id": cat[0],
                        "name": cat[1],
                        "age": cat[2]
                    }
                final_list.append(cat_dict)
            return final_list
    except FileNotFoundError:
        print(f"File does not exist on provided path: {path}")
    except Exception as e:
        print(f"Another exeption detected! See the original message: {e}")

if __name__ == "__main__":

    ROOT = Path(__file__).absolute().parent
    path = ROOT / "cat_info.txt"

    res = get_cat_info(path)
    print(res)

