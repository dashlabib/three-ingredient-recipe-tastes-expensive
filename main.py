import os

LINE = "Pan-crisped gnocchi tossed in foaming brown butter with crackling sage, finished with flaky salt — tastes like the £40 plate, costs £2."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
