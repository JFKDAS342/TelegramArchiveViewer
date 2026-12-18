from pathlib import Path

def check_file(file_path):

    file_path = Path(file_path)

    if not file_path.exists():
        print("File does not exist.")
        return

    if not file_path.is_file():
        print("The provided path is not a file.")
        return

    size_bytes = file_path.stat().st_size
    if size_bytes == 0:
        print("File is empty.")
        return

    size_mib = size_bytes / 1024 ** 2
    print(f"Путь к файлу:{file_path}\n")
    print(file_path.name)
    print(size_bytes)
    print(f"File size: {size_mib:.2f} MiB")

def main():
    print("Введите путь к файлу экспорта чата: ")
    file_path = input()
    check_file(file_path)

if __name__ == "__main__":
    main()