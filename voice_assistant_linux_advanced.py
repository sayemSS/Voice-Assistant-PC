import speech_recognition as sr
import pyttsx3
import os
import webbrowser
import subprocess
import datetime
import pyautogui
import time
from pathlib import Path
import json

class AdvancedVoiceAssistantLinux:
    def __init__(self):
        """Initialize the advanced voice assistant for Linux/Ubuntu"""
        # Initialize speech recognition
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Initialize text-to-speech
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 180)
        self.engine.setProperty('volume', 0.9)
        
        # Load or create settings
        self.settings_file = Path("assistant_settings_linux.json")
        self.load_settings()
        
        # Get username
        self.username = os.getlogin()
        
        # Code snippets library
        self.code_snippets = {
            'python hello world': 'print("Hello, World!")',
            'python function': 'def function_name():\n    pass',
            'python class': 'class ClassName:\n    def __init__(self):\n        pass',
            'python for loop': 'for i in range(10):\n    print(i)',
            'python if else': 'if condition:\n    pass\nelse:\n    pass',
            'bash script': '#!/bin/bash\n\necho "Hello, World!"',
            'html basic': '<!DOCTYPE html>\n<html>\n<head>\n    <title>Page Title</title>\n</head>\n<body>\n    <h1>Hello World</h1>\n</body>\n</html>',
            'javascript function': 'function functionName() {\n    // code here\n}',
            'css flexbox': '.container {\n    display: flex;\n    justify-content: center;\n    align-items: center;\n}',
        }
        
        print("Advanced Voice Assistant initialized for Linux!")
        self.speak("Advanced Voice Assistant is ready to help you!")
    
    def load_settings(self):
        """Load settings from file or create default"""
        if self.settings_file.exists():
            with open(self.settings_file, 'r') as f:
                self.settings = json.load(f)
        else:
            self.settings = {
                'apps': {
                    'vscode': 'code',
                    'terminal': 'gnome-terminal',
                    'firefox': 'firefox',
                    'chrome': 'google-chrome',
                    'chromium': 'chromium-browser',
                    'nautilus': 'nautilus',
                    'gedit': 'gedit',
                    'vim': 'vim',
                    'nano': 'nano',
                    'calculator': 'gnome-calculator',
                    'files': 'nautilus',
                    'settings': 'gnome-control-center',
                    'libreoffice': 'libreoffice',
                    'gimp': 'gimp',
                    'vlc': 'vlc',
                },
                'websites': {
                    'youtube': 'https://www.youtube.com',
                    'google': 'https://www.google.com',
                    'facebook': 'https://www.facebook.com',
                    'github': 'https://www.github.com',
                    'stackoverflow': 'https://stackoverflow.com',
                    'gmail': 'https://mail.google.com',
                    'twitter': 'https://twitter.com',
                    'linkedin': 'https://www.linkedin.com',
                    'reddit': 'https://www.reddit.com',
                },
                'language': 'en-US',
            }
            self.save_settings()
    
    def save_settings(self):
        """Save settings to file"""
        with open(self.settings_file, 'w') as f:
            json.dump(self.settings, indent=4, fp=f)
    
    def speak(self, text):
        """Convert text to speech"""
        print(f"Assistant: {text}")
        self.engine.say(text)
        self.engine.runAndWait()
    
    def listen(self, timeout=5):
        """Listen to microphone and convert speech to text"""
        with self.microphone as source:
            print("\n🎤 Listening...")
            self.recognizer.adjust_for_ambient_noise(source, duration=0.3)
            try:
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=10)
                print("⏳ Processing...")
                
                command = self.recognizer.recognize_google(
                    audio, 
                    language=self.settings['language']
                )
                print(f"✓ You said: {command}")
                return command.lower()
            
            except sr.WaitTimeoutError:
                return ""
            except sr.UnknownValueError:
                print("❌ Could not understand")
                return ""
            except sr.RequestError as e:
                print(f"❌ Error: {e}")
                return ""
    
    def open_application(self, app_name):
        """Open specified application"""
        try:
            command = self.settings['apps'].get(app_name)
            if not command:
                self.speak(f"I don't know how to open {app_name}")
                return
            
            subprocess.Popen(command, shell=True)
            self.speak(f"Opening {app_name}")
        
        except Exception as e:
            print(f"Error: {e}")
            self.speak(f"Sorry, couldn't open {app_name}. Make sure it's installed.")
    
    def open_website(self, site_name):
        """Open website in default browser"""
        try:
            url = self.settings['websites'].get(site_name)
            if url:
                webbrowser.open(url)
                self.speak(f"Opening {site_name}")
            else:
                # Try to open as .com domain
                webbrowser.open(f'https://www.{site_name}.com')
                self.speak(f"Opening {site_name}")
        except Exception as e:
            print(f"Error: {e}")
            self.speak("Sorry, couldn't open the website")
    
    def search_web(self, query):
        """Search on Google"""
        try:
            search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
            webbrowser.open(search_url)
            self.speak(f"Searching for {query}")
        except Exception as e:
            print(f"Error: {e}")
            self.speak("Sorry, couldn't perform the search")
    
    def write_code(self, code_key=None, custom_code=None):
        """Type code using keyboard simulation"""
        try:
            if code_key and code_key in self.code_snippets:
                code = self.code_snippets[code_key]
            elif custom_code:
                code = custom_code
            else:
                self.speak("What code should I write?")
                code = self.listen()
                if not code:
                    return
            
            self.speak("I'll type the code in 3 seconds. Please focus on your editor")
            time.sleep(3)
            
            # Type code with proper formatting
            lines = code.split('\n')
            for line in lines:
                pyautogui.write(line, interval=0.02)
                if line != lines[-1]:  # If not last line
                    pyautogui.press('enter')
            
            self.speak("Code written successfully")
        
        except Exception as e:
            print(f"Error: {e}")
            self.speak("Sorry, couldn't write the code")
    
    def create_file(self, filename, location=None, content=""):
        """Create a new file with optional content"""
        try:
            if not location:
                location = Path.home() / "Desktop"
            else:
                location = Path(location)
            
            filepath = location / filename
            
            with open(filepath, 'w') as f:
                f.write(content)
            
            self.speak(f"File {filename} created successfully")
        
        except Exception as e:
            print(f"Error: {e}")
            self.speak("Sorry, couldn't create the file")
    
    def create_folder(self, foldername, location=None):
        """Create a new folder"""
        try:
            if not location:
                location = Path.home() / "Desktop"
            else:
                location = Path(location)
            
            folderpath = location / foldername
            folderpath.mkdir(exist_ok=True)
            
            self.speak(f"Folder {foldername} created successfully")
        
        except Exception as e:
            print(f"Error: {e}")
            self.speak("Sorry, couldn't create the folder")
    
    def open_folder(self, foldername):
        """Open a folder in file manager"""
        try:
            common_folders = {
                'desktop': str(Path.home() / "Desktop"),
                'documents': str(Path.home() / "Documents"),
                'downloads': str(Path.home() / "Downloads"),
                'pictures': str(Path.home() / "Pictures"),
                'videos': str(Path.home() / "Videos"),
                'music': str(Path.home() / "Music"),
                'home': str(Path.home()),
            }
            
            folder_path = common_folders.get(foldername.lower())
            if folder_path:
                subprocess.Popen(['xdg-open', folder_path])
                self.speak(f"Opening {foldername} folder")
            else:
                self.speak(f"I don't know where the {foldername} folder is")
        
        except Exception as e:
            print(f"Error: {e}")
            self.speak("Sorry, couldn't open the folder")
    
    def take_screenshot(self):
        """Take a screenshot"""
        try:
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"screenshot_{timestamp}.png"
            filepath = Path.home() / "Pictures" / filename
            
            screenshot = pyautogui.screenshot()
            screenshot.save(filepath)
            
            self.speak("Screenshot saved to Pictures folder")
        
        except Exception as e:
            print(f"Error: {e}")
            self.speak("Sorry, couldn't take screenshot")
    
    def get_time(self):
        """Get current time"""
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        self.speak(f"The time is {current_time}")
    
    def get_date(self):
        """Get current date"""
        current_date = datetime.datetime.now().strftime("%B %d, %Y")
        day = datetime.datetime.now().strftime("%A")
        self.speak(f"Today is {day}, {current_date}")
    
    def system_info(self):
        """Get system information"""
        try:
            # Get hostname
            hostname = subprocess.check_output(['hostname']).decode().strip()
            # Get OS info
            os_info = subprocess.check_output(['lsb_release', '-d']).decode().strip()
            
            self.speak(f"System name is {hostname}")
            print(f"OS: {os_info}")
        except Exception as e:
            print(f"Error getting system info: {e}")
    
    def list_commands(self):
        """List all available commands"""
        commands = """
        ========================================
        AVAILABLE COMMANDS
        ========================================
        
        APPLICATIONS:
        - Open VS Code / Terminal / Firefox / Chrome
        - Open Gedit / Calculator / Files / Settings
        - Open VLC / GIMP / LibreOffice
        
        WEBSITES:
        - Open YouTube / Google / Facebook / GitHub
        - Open Stack Overflow / Gmail / Twitter / LinkedIn
        
        WEB SEARCH:
        - Search for [topic]
        - Google [query]
        
        CODE WRITING:
        - Write Python hello world
        - Write HTML basic
        - Write JavaScript function
        - Write bash script
        - Write code (for custom code)
        
        FILE MANAGEMENT:
        - Create file
        - Create folder
        - Open desktop/documents/downloads folder
        
        SYSTEM:
        - Take screenshot
        - What time is it
        - What's the date
        - System info
        
        CONTROL:
        - Help (show this list)
        - Exit / Quit / Goodbye
        
        ========================================
        """
        print(commands)
        self.speak("Check the terminal for the full list of commands")
    
    def process_command(self, command):
        """Process voice commands"""
        if not command:
            return True
        
        # Exit commands
        if any(word in command for word in ['exit', 'quit', 'stop assistant', 'goodbye']):
            self.speak("Goodbye! Have a great day!")
            return False
        
        # Applications - check all apps in settings
        for app in self.settings['apps'].keys():
            if f'open {app}' in command:
                self.open_application(app)
                return True
        
        # Special cases for common variations
        if any(phrase in command for phrase in ['open vs code', 'open visual studio code']):
            self.open_application('vscode')
            return True
        
        if 'open file manager' in command:
            self.open_application('nautilus')
            return True
        
        if 'open text editor' in command:
            self.open_application('gedit')
            return True
        
        # Websites
        for site in self.settings['websites'].keys():
            if f'open {site}' in command:
                self.open_website(site)
                return True
        
        # Search
        if 'search for' in command:
            query = command.split('search for')[1].strip()
            self.search_web(query)
        
        elif 'google' in command and 'search' in command:
            query = command.replace('google', '').replace('search', '').strip()
            self.search_web(query)
        
        # Code writing with snippets
        elif 'write' in command and any(lang in command for lang in ['python', 'javascript', 'html', 'css', 'bash']):
            for snippet_key in self.code_snippets.keys():
                if snippet_key in command:
                    self.write_code(code_key=snippet_key)
                    return True
            self.speak("I don't have that code snippet. Say 'write code' for custom code")
        
        elif 'write code' in command or 'type code' in command:
            self.write_code()
        
        # File operations
        elif 'create file' in command:
            self.speak("What should I name the file?")
            filename = self.listen()
            if filename:
                if '.' not in filename:
                    filename += '.txt'
                self.create_file(filename)
        
        elif 'create folder' in command:
            self.speak("What should I name the folder?")
            foldername = self.listen()
            if foldername:
                self.create_folder(foldername)
        
        elif 'open' in command and 'folder' in command:
            folder = command.replace('open', '').replace('folder', '').strip()
            self.open_folder(folder)
        
        # Screenshot
        elif 'take screenshot' in command or 'screenshot' in command:
            self.take_screenshot()
        
        # Time and date
        elif 'time' in command or 'what time' in command:
            self.get_time()
        
        elif 'date' in command or 'what date' in command or 'what day' in command:
            self.get_date()
        
        # System info
        elif 'system info' in command or 'system name' in command:
            self.system_info()
        
        # Help
        elif 'help' in command or 'what can you do' in command:
            self.list_commands()
        
        else:
            self.speak("I didn't understand that. Say 'help' for available commands")
        
        return True
    
    def run(self):
        """Main loop for the assistant"""
        self.speak("I'm ready to help. Say a command or say 'help' for options.")
        
        consecutive_errors = 0
        max_errors = 3
        
        while True:
            try:
                command = self.listen()
                
                if command:
                    consecutive_errors = 0
                    if not self.process_command(command):
                        break
                else:
                    consecutive_errors += 1
                    if consecutive_errors >= max_errors:
                        print(f"\n⚠️  No input detected for {max_errors} attempts")
                        consecutive_errors = 0
            
            except KeyboardInterrupt:
                print("\n\nStopping assistant...")
                self.speak("Assistant stopped")
                break
            
            except Exception as e:
                print(f"Error: {e}")
                consecutive_errors += 1
                if consecutive_errors >= max_errors:
                    self.speak("I'm having trouble. Please restart me.")
                    break

if __name__ == "__main__":
    print("=" * 60)
    print("  🤖 Advanced Voice Assistant for Linux/Ubuntu")
    print("=" * 60)
    print("\nStarting assistant...\n")
    
    try:
        assistant = AdvancedVoiceAssistantLinux()
        assistant.run()
    except Exception as e:
        print(f"\n❌ Fatal error: {e}")
        print("\nMake sure all dependencies are installed:")
        print("pip3 install SpeechRecognition pyttsx3 PyAutoGUI pyaudio")
