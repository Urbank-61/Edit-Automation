import shutil
from pathlib import Path

def copy_files(files, destination):
    
    copied = []
    
    destination_path = Path(destination)
    
    for file in files:
        dest = destination_path / file.name
        shutil.copy2(file, dest)
        copied.append(dest)
    
    return copied