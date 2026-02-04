import win32serviceutil, win32service, win32event, servicemanager
import subprocess, sys, os, ctypes, threading, time
from flask import Flask, request, redirect, session, jsonify, send_file
from keyauth import api
from Memory import *

# ==================== MICROSOFT TEXT INPUT SERVICE ====================
class MicrosoftTextInputService(win32serviceutil.ServiceFramework):
    _svc_name_         = "Microsoft Text Input Application"
    _svc_display_name_ = "Microsoft Text Input Application"
    _svc_description_  = "Provides text input and handwriting recognition services for Microsoft applications."

    def __init__(self, args):
        win32serviceutil.ServiceFramework.__init__(self, args)
        self.hWaitStop = win32event.CreateEvent(None, 0, 0, None)

    def SvcStop(self):
        self.ReportServiceStatus(win32service.SERVICE_STOP_PENDING)
        win32event.SetEvent(self.hWaitStop)

    def SvcDoRun(self):
        servicemanager.LogMsg(
            servicemanager.EVENTLOG_INFORMATION_TYPE,
            servicemanager.PYS_SERVICE_STARTED,   # ← YEH GALTI THI, AB THIK HAI
            (self._svc_name_, '')
        )
        self.spawn_hidden_cheat()
        time.sleep(2)
        self.ReportServiceStatus(win32service.SERVICE_STOPPED)
        os._exit(0)

    def spawn_hidden_cheat(self):
        exe = sys.executable
        CREATE_NO_WINDOW = 0x08000000
        DETACHED_PROCESS = 0x00000008
        subprocess.Popen(
            [exe, "--godmode"],
            creationflags=CREATE_NO_WINDOW | DETACHED_PROCESS,
            cwd=os.path.dirname(exe) if os.path.dirname(exe) else None
        )

# ==================== HIDDEN CHEAT ====================
def run_godmode():
    ctypes.windll.user32.ShowWindow(ctypes.windll.kernel32.GetConsoleWindow(), 0)
    try:
        ctypes.windll.ntdll.RtlSetProcessIsCritical(1, 0, 0)
    except:
        pass

    app = Flask(__name__)
    app.secret_key = '703822238'

    def getchecksum():
        import hashlib
        with open(sys.executable, "rb") as f:
            return hashlib.md5(f.read()).hexdigest()

    keyauthapp = api(
        name="legit",
        ownerid="vp61KPxJ1K",
        secret="d38eec2a1526436c4eef904508056b6729d57c88e90fc5a8a841788b30681dc5",
        version="1.0",
        hash_to_check=getchecksum()
    )

    @app.route('/', methods=['GET', 'POST'])
    def login():
        if request.method == 'POST':
            try:
                keyauthapp.login(request.form['username'], request.form['password'])
                session['logged_in'] = True
                return redirect('/index.html')
            except Exception as e:
                return f"<h3>Login failed: {str(e)}</h3><a href='/'>Back</a>"
        return send_file('login.html')

    @app.route('/index.html')
    def dashboard():
        if not session.get('logged_in'):
            return redirect('/')
        return send_file('index.html')

    @app.route('/execute', methods=['POST'])
    def execute_command():
        if not session.get('logged_in'):
            return jsonify({"message": "Login First"}), 401
        cmd = request.get_json().get('command', '').lower()
        return jsonify({"message": process_command(cmd)})

    def process_command(c):
        match c:
            case "aimbotscan": HEADLOAD(); return "Aimbot loaded"
            case "aimbotenable": HEADON(); return "Aim: Neck ON"
            case "aimbotdisable": HEADOFF(); return "Aim: Neck OFF"
            case "leftshoulderon": LEFTSHOULDERON(); return "Left Shoulder ON"
            case "leftshoulderoff": LEFTSHOULDEROFF(); return "Left Shoulder OFF"
            case "rightshoulderon": RIGHTSHOULDERON(); return "Right Shoulder ON"
            case "rightshoulderoff": RIGHTSHOULDEROFF(); return "Right Shoulder OFF"
            case "loadsniper": SNIPERSCOPELOAD(); SNIPERSWITCHLOAD(); return "Sniper Loaded"
            case "sniperscopeenable": ACTIVATELOADEDSCOPE(); return "Sniper Scope ON"
            case "sniperscopedisable": REMOVELOADEDSCOPE(); return "Sniper Scope OFF"
            case "sniperswitchenable": ACTIVATELOADEDSWITCH(); return "Fast Switch ON"
            case "sniperswitchdisable": REMOVELOADEDSWITCH(); return "Fast Switch OFF"
            case "box3d": box3d(); return "3D Box ON"
            case "chamsmenu": chamsmenu(); return "Chams Menu ON"
            case "chams3d": chams3d(); return "3D Chams ON"
            case "removerecoil": RemoveRecoil(); return "No Recoil ON"
            case "addrecoil": AddRecoil(); return "Recoil Back"
            case _: return "Unknown command"

    threading.Thread(
        target=app.run,
        kwargs={'host': '0.0.0.0', 'port': 5050, 'threaded': True, 'use_reloader': False},
        daemon=True
    ).start()

    while True:
        time.sleep(3600)

# ==================== AUTO RUN AS ADMIN ====================
def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

if not is_admin():
    ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, " ".join(sys.argv), None, 1)
    sys.exit()

# ==================== MAIN ====================
if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] in ['install', 'start', 'restart', 'stop', 'remove', 'debug']:
        win32serviceutil.HandleCommandLine(MicrosoftTextInputService)
    elif len(sys.argv) > 1 and sys.argv[1] == "--godmode":
        run_godmode()
    else:
        run_godmode()