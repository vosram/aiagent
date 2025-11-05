from functions.run_python import run_python_file

def test():
    result = run_python_file("calculator", "main.py")
    print("\nResult for running 'calculator/main.py':")
    print(result)

    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print("\nResult for running 'calculator/main.py \"3 + 5\"':")
    print(result)

    result = run_python_file("calculator", "tests.py")
    print("\nResult for running 'calculator/tests.py':")
    print(result)

    result = run_python_file("calculator", "../main.py")
    print("\nResult for running '../main.py': (Expect Error)")
    print(result)

    result = run_python_file("calculator", "nonexistent.py")
    print("\nResult for running 'calculator/nonexistent.py': (Expect Error)")
    print(result)

    result = run_python_file("calculator", "lorem.txt")
    print("\nResult for running 'calculator/lorem.txt': (Expect Error)")
    print(result)

if __name__ == "__main__":
    test()