from pathlib import Path

def rename_files(files, project_name):
    
    renamed = []
    
    for i, file in enumerate(files, start=1):
        new_name = f"{project_name}_{i:03d}{file.suffix}"
        new_path = file.parent / new_name
        file.rename(new_path)
        renamed.append(new_path)
        
    return renamed