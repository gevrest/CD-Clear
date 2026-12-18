import tempfile
from pathlib import Path

BOOT_IMAGE = r"""
  $$$$$$\  $$$$$$$\           $$$$$$\  $$\                               
 $$  __$$\ $$  __$$\         $$  __$$\ $$ |                              
 $$ /  \__|$$ |  $$ |        $$ /  \__|$$ | $$$$$$\   $$$$$$\   $$$$$$\  
 $$ |      $$ |  $$ |$$$$$$\ $$ |      $$ |$$  __$$\  \____$$\ $$  __$$\ 
 $$ |      $$ |  $$ |\______|$$ |      $$ |$$$$$$$$ | $$$$$$$ |$$ |  \__|
 $$ |  $$\ $$ |  $$ |        $$ |  $$\ $$ |$$   ____|$$  __$$ |$$ |      
 \$$$$$$  |$$$$$$$  |        \$$$$$$  |$$ |\$$$$$$$\ \$$$$$$$ |$$ |      
  \______/ \_______/          \______/ \__| \_______| \_______|\__|      
"""

BAR_FORMAT = "{desc}{percentage:3.0f}%[{bar:30}] {n}/{total_fmt}"

PATHS_TO_FOLDERS = [
    Path(tempfile.gettempdir()),
    Path.home()/"AppData"/"Local"/"CrashDumps",
    Path.home()/"AppData"/"Local"/"NVIDIA"/"DXCache",
    Path.home()/"AppData"/"Local"/"NVIDIA"/"GLCache",
    Path.home()/"AppData"/"Local"/"AMD"/"DXCache",
    Path.home()/"AppData"/"Local"/"AMD"/"GLCache",
    Path.home()/"AppData"/"Local"/"AMD"/"VKCache",
    Path.home()/"AppData"/"Local"/"Intel"/"ShaderCache",
    Path.home()/"AppData"/"LocalLow"/"Intel"/"ShaderCache",
    Path(r"C:\Windows\Temp"),
    Path(r"C:\Windows\Prefetch"),
    Path(r"C:\Windows\SoftwareDistribution\Download")
]