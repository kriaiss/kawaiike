import subprocess
import os
from PyQt6.QtGui import QAction
from PyQt6.QtCore import QTimer

class Plugin:
    def __init__(self, ktools):
        self.ktools = ktools
        self.name = "kawaiike"
        self.process = None
        self.is_active = False
        
        self.action = QAction("kawaiike inactive", self.ktools.menu)
        self.action.triggered.connect(self.toggle)
        
    def toggle(self):
        if not self.is_active:
            self.start()
        else:
            self.stop()

    def start(self):
        try:
            self.process = subprocess.Popen(['caffeinate', '-i'])
            self.is_active = True
            self.action.setText("kawaiike active")
            print("kawaiike: system will stay awake")
            self.ktools.notify("system will stay awake")
        except Exception as e:
            print(f"kawaiike failed to start: {e}")
            self.ktools.notify("kawaiike start failed")

    def stop(self):
        if self.process:
            self.process.terminate()
            self.process = None
        self.is_active = False
        self.action.setText("kawaiike inactive")
        print("kawaiike: system can now sleep")
        self.ktools.notify("system can now sleep")

    def unload(self):
        self.stop()

    def get_actions(self):
        return [self.action]

    def update_theme(self):
        pass