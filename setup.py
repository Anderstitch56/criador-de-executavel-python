import sys
from cx_Freeze import setup, Executable

build_exe_options = {"packages": ["os"], "includes": ["tkinter"]}

base = None
if sys.platform == "win32":
    base = "Win32GUI"

setup(
    name="nome do app",
    version="versão do app",
    description="descrição do app",
    options={"build_exe": build_exe_options},
    executables=[Executable("nome do arquivo", base=base)]
)