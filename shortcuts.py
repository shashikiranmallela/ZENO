"""Create per-user shortcuts with Windows Shell APIs."""
from pathlib import Path
from win32com.shell import shell,shellcon
import win32com.client
import sys
root=Path(__file__).resolve().parent
ws=win32com.client.Dispatch('WScript.Shell')
for special in (shellcon.CSIDL_DESKTOPDIRECTORY,shellcon.CSIDL_PROGRAMS):
    folder=Path(shell.SHGetFolderPath(0,special,0,0))
    link=ws.CreateShortcut(str(folder/'ZENO Relay.lnk'))
    link.TargetPath=str(Path(sys.executable).with_name('pythonw.exe'))
    link.WorkingDirectory=str(root)
    link.Arguments='"'+str(root/'main.py')+'"'
    link.IconLocation=str(root/'zeno.ico')+',0'
    link.Description='ZENO Relay voice and desktop assistant'
    link.Save()
    print('Shortcut created in',folder)
