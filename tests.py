from functions.get_file_content import get_file_content

def test():

    result = get_file_content("calculator", "main.py")
    print("\nResult for 'main.py' file:")
    print(result)
    print("")

    result = get_file_content("calculator", "pkg/calculator.py")
    print("\nResult for 'pkg/calculator.py' file:")
    print(result)

    result = get_file_content("calculator", "/bin/cat")
    print("\nResult for '/bin/cat' file:")
    print(result)

    result = get_file_content("calculator", "pkg/does_not_exist.py")
    print("\nResult for non-existing file 'pkg/does_not_exist.py':")
    print(result)

if __name__ == "__main__":
    test()