from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.run_python_file import run_python_file
from functions.write_file import write_file


def main():
    # test_get_files_info()
    # test_get_file_contents()
    # test_write_file()
    test_run_python_file()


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

    run_cases(test_cases, get_file_content)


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

    run_cases(test_cases, write_file)


def test_run_python_file():
    test_cases = [
        ("calculator", "main.py"),
        ("calculator", "main.py", ["3 + 5"]),
        ("calculator", "tests.py"),
        ("calculator", "../main.py"),
        ("calculator", "nonexistent.py"),
    ]

    print("********************************")
    print("*          run_python          *")
    print("********************************")

    run_cases(test_cases, run_python_file)


def run_cases(test_cases, f):
    for case in test_cases:
        res = f(*case)
        print(f"Result for '{case}':")
        print(res)
        print()


if __name__ == "__main__":
    main()
