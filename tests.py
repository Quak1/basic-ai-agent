from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.write_file import write_file


def main():
    # test_get_files_info()
    # test_get_file_contents()
    test_write_file()


def test_get_files_info():
    test_cases = [
        ("calculator", "."),
        ("calculator", "pkg"),
        ("calculator", "/bin"),
        ("calculator", "../"),
        ("calculator", "main.py"),
    ]

    print("************************************")
    print("*          get_files_info          *")
    print("************************************")

    for case in test_cases:
        res = get_files_info(*case)
        print(f"Result for '{case[1]}' directory:")
        print(res)
        print()


def test_get_file_contents():
    test_cases = [
        # ("calculator", "lorem.txt"),
        ("calculator", "main.py"),
        ("calculator", "pkg/calculator.py"),
        ("calculator", "/bin/cat"),
        ("calculator", "pkg/does_not_exist.py"),
    ]

    print("***************************************")
    print("*          get_file_contents          *")
    print("***************************************")

    for case in test_cases:
        res = get_file_content(*case)
        print(f"Result for '{case}':")
        print(res)
        print()


def test_write_file():
    test_cases = [
        ("calculator", "lorem.txt", "wait, this isn't lorem ipsum"),
        ("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
        ("calculator", "bin/new.txt", "some file in a directory"),
        ("calculator", "/tmp/temp.txt", "this should not be allowed"),
    ]

    print("********************************")
    print("*          write_file          *")
    print("********************************")

    for case in test_cases:
        res = write_file(*case)
        print(f"Result for '{case}':")
        print(res)
        print()


if __name__ == "__main__":
    main()
