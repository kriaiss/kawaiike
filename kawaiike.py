import subprocess
import os
from PyQt6.QtGui import QAction

class Plugin:
    def __init__(self, ktools):
        self.ktools = ktools
        self.name = "kawaiike"
        self.process = None
        self.is_active = False

        self.action = QAction("kawaiike inactive", self.ktools.manager)
        self.action.setCheckable(True)
        self.action.setChecked(False)
        self.action.triggered.connect(self.toggle_kawaiike)

    def get_actions(self):
        return [self.action]

    def update_theme(self):
        pass

    def unload(self):
        self.stop_caffeinate()

    def toggle_kawaiike(self, checked=None):
        if not self.is_active:
            self.start_caffeinate()
        else:
            self.stop_caffeinate()

    def start_caffeinate(self):
        if self.is_active: 
            return
            
        try:
            self.process = subprocess.Popen(
                ['caffeinate', '-d', '-i', '-s'],
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
            self.is_active = True
            
            self.action.setText("kawaiike active")
            self.action.setChecked(True)
            self.ktools.refresh_menu()
            
            print("kawaiike: strict caffeinate process started")
            self.ktools.notify("system will stay awake")
            
        except Exception as e:
            print(f"kawaiike failed to start: {e}")
            self.ktools.notify("kawaiike start failed")

    def stop_caffeinate(self):
        if not self.is_active: 
            return
            
        if self.process:
            self.process.terminate()
            try:
                # if the process high, wait 1 sec and move on
                self.process.wait(timeout=1)
            except subprocess.TimeoutExpired:
                self.process.kill()
            self.process = None
            
        self.is_active = False
        
        self.action.setText("kawaiike inactive")
        self.action.setChecked(False)
        self.ktools.refresh_menu()
        
        print("kawaiike: caffeinate stopped")
        self.ktools.notify("system can now sleep")
