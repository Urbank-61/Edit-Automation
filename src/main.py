from pathlib import Path

from config import load_config
from modules.folders import create_project
from modules.rename import rename_files
from modules.detect_sd import get_video_video_files
from modules.copy_files import copy_files
from models import IngestSessions
from tkinter import Tk
from tkinter.filedialog import askdirectory

Tk().withdraw()  # Hide the root window

source = askdirectory(title="Select SD Card Folder")  # Open folder selection dialog

session = IngestSessions(
    project_name_=input("Project Name: "),
    source=Path(source + "/" + input("SD Card Folder: ")),
    destination=Path(load_config()["archive_directory"])
)

#cfg = load_config()
#project = input("Project Name: ")
#source += "/" + input("SD Card Folder: ")

folders = create_project(session.project_name_, session.destination)
files = get_video_video_files(session.source)
copied = copy_files(files, folders["raw"])
rename_files(copied, session.project_name_)

print(f"Project '{session.project_name_}' created successfully in {folders['project']}")