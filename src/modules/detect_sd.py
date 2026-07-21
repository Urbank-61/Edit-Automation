from pathlib import Path

def get_video_video_files(source_folder):
    
    source = Path(source_folder)
    
    print("Searching:", source.resolve())
    
    files = [
        f for f in source.iterdir()
        if f.is_file() and f.suffix.lower() == ".mp4"
    ]
    print(files)
    
    return files