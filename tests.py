# from functions.get_files_info import get_files_info
# from functions.get_file_content import get_files_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file
def main():
    working_directory = "calculator"
    # print(get_files_content(working_directory, "main.py"))
    # print(get_files_content(working_directory, "pkg/calculator.py"))
    # print(get_files_content(working_directory, "/bin/cat"))
    # print(write_file(working_directory, "lorem.txt", "wait, this is not lorem ipsum"))
    # print(write_file(working_directory, "pkg/marlorem.txt", "lorem ipsum dolor sit amet"))
    # print(write_file(working_directory, "pkg2/temp.txt", "this should not be allowed"))
    print(run_python_file(working_directory, "main.py", ["3 + 5"]))
    
    
main()