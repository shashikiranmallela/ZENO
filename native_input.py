"""Windows 11 x64 keyboard delivery. VK and UTF-16 events share one queue."""
import ctypes
import struct
import time

# INPUT_KEYBOARD with an aligned 32-byte union on x64.
_RECORD = struct.Struct('<I4xHHII4xQ8x')
VK={'ctrl':17,'l':76,'t':84,'enter':13,'esc':27}

def _send(events):
    if not events:
        return
    if ctypes.sizeof(ctypes.c_void_p)!=8:
        raise RuntimeError('Use 64-bit Python')
    raw=b''.join(_RECORD.pack(1,vk,scan,flags,0,0) for vk,scan,flags in events)
    sent=ctypes.windll.user32.SendInput(len(events),ctypes.c_char_p(raw),_RECORD.size)
    if sent!=len(events):
        raise RuntimeError('Windows blocked keyboard input. Check the active app.')

def key(*names):
    sequence=[VK[name] for name in names]
    _send([(v,0,0) for v in sequence]+[(v,0,2) for v in sequence[::-1]])

def type_text(text):
    payload=text.replace('\r\n','\n').replace('\r','\n').encode('utf-16-le')
    events=[]
    for unit, in struct.iter_unpack('<H',payload):
        events.extend(((13,0,0),(13,0,2)) if unit==10 else ((0,unit,4),(0,unit,6)))
    _send(events)

def focus(window):
    import win32gui as gui
    if gui.IsIconic(window):
        gui.ShowWindow(window,9)
    try:
        gui.SetForegroundWindow(window)
    except Exception:
        return False
    for _ in range(12):
        if gui.GetForegroundWindow()==window:return True
        time.sleep(.015)
    return False
