import os
import shutil

base_path = os.path.expanduser('~')
current_path = os.getcwd()

folder_name = input("Enter folder name: ")

def create_project(folder_name):
    project_path = os.path.join(base_path, folder_name)

    # Create folder
    os.makedirs(project_path, exist_ok=True)

    # Copy notebook
    src = f"{current_path}/data-extraction.ipynb"
    dst = os.path.join(project_path, "data-extraction.ipynb")
    shutil.copy(src, dst)
    
    src = f"{current_path}/analysis.ipynb"
    dst = os.path.join(project_path, "analysis.ipynb")
    shutil.copy(src, dst)

    print(f"Project created at: {project_path}")

create_project(folder_name)
