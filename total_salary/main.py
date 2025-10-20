from pathlib import Path

def total_salary(path):
    try:
        with open(path, 'r', encoding='utf-8') as file:
            list_of_salary = [el.strip() for el in file.readlines()]
            amounts = [int(line.split(",")[1]) for line in list_of_salary if "," in line]

            total = sum(amounts)
            mean_sal = sum(amounts) / len(amounts)

            return (f"Total salary: {total}", f"Mean salary: {mean_sal}")
        
    except Exception as e:
        print(f"File not found or being corrupted. Original error: {e}")

if __name__ == "__main__":

    ROOT = Path(__file__).absolute().parent   
    path = ROOT / "salary_info.txt"

    res = total_salary(path)

    print(res)