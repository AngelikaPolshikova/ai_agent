from functions.run_python_file import run_python_file

print(run_python_file("calculator", "main.py")) #should print calc usage instructions
print(run_python_file("calculator", "main.py", ["3 + 5"])) #should run the calc
print(run_python_file("calculator", "tests.py")) #should run sucessfully
print(run_python_file("calculator", "../main.py")) #should error
print(run_python_file("calculator", "nonexistent.py")) #should error
print(run_python_file("calculator", "lorem.txt")) #should error
