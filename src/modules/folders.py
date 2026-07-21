from pathlib import Path
from datetime import datetime

def create_project(project_name: str, archive_directory: str):
    
    today = datetime.now().strftime("%Y-%m-%d")
    
    project_folder = Path(archive_directory) / f"{today} {project_name}"
    
    folders = {
        "project": project_folder,
        "raw": project_folder / "RAW",
        "proxy": project_folder / "PROXY",
        "export": project_folder / "EXPORT",
        "logs": project_folder / "LOGS",
        "thumbnails": project_folder / "THUMBNAILS"
    }
    
    for folder in folders.values():
        folder.mkdir(parents=True, exist_ok=True)
        
    return folders

def create_raw_folder():
    return null

def create_proxy_folder():
    return null