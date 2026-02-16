import speech_recognition as sr
import pyttsx3
import os
import webbrowser
import subprocess
import datetime
import pyautogui
import time
from pathlib import Path

class VoiceAssistantLinux:
    def __init__(self):
        """Initialize the voice assistant for Linux/Ubuntu"""
        # Initialize speech recognition
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Initialize text-to-speech
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 180)  # Speech speed
        self.engine.setProperty('volume', 0.9)  # Volume level
        
        # Common applications for Linux
        self.apps = {
            'vscode': 'code',
            'terminal': 'gnome-terminal',
            'firefox': 'firefox',
            'chrome': 'google-chrome',
            'chromium': 'chromium-browser',
            'nautilus': 'nautilus',  # File manager
            'gedit': 'gedit',
            'calculator': 'gnome-calculator',
            'files': 'nautilus',
            'settings': 'gnome-control-center',
        }
        
        # Get username
        self.username = os.getlogin()
        
        print("Voice Assistant initialized for Linux!")
        self.speak("Hello! Voice Assistant is ready to help you.")
    
    def speak(self, text):
        """Convert text to speech"""
        print(f"Assistant: {text}")
        self.engine.say(text)
        self.engine.runAndWait()
    
    def listen(self):
        """Listen to microphone and convert speech to text"""
        with self.microphone as source:
            print("\nListening...")
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            try:
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
                print("Processing...")
                
                # Recognize speech using Google Speech Recognition
                command = self.recognizer.recognize_google(audio, language='en-US')
                print(f"You said: {command}")
                return command.lower()
            
            except sr.WaitTimeoutError:
                print("No speech detected")
                return ""
            except sr.UnknownValueError:
                print("Could not understand audio")
                self.speak("Sorry, I didn't catch that")
                return ""
            except sr.RequestError:
                print("Could not request results from speech recognition service")
                self.speak("Sorry, there's a connection problem")
                return ""
    
    def open_application(self, app_name):
        """Open specified application on Linux"""
        try:
            command = self.apps.get(app_name)
            if command:
                subprocess.Popen(command, shell=True)
                self.speak(f"Opening {app_name}")
            else:
                # Try to open directly
                subprocess.Popen(app_name, shell=True)
                self.speak(f"Opening {app_name}")
        
        except Exception as e:
            print(f"Error opening application: {e}")
            self.speak(f"Sorry, couldn't open {app_name}. Make sure it's installed.")
    
    def open_website(self, site):
        """Open website in default browser"""
        try:
            if 'youtube' in site:
                webbrowser.open('https://www.youtube.com')
                self.speak("Opening YouTube")
            elif 'google' in site:
                webbrowser.open('https://www.google.com')
                self.speak("Opening Google")
            elif 'facebook' in site:
                webbrowser.open('https://www.facebook.com')
                self.speak("Opening Facebook")
            elif 'github' in site:
                webbrowser.open('https://www.github.com')
                self.speak("Opening GitHub")
            elif 'stackoverflow' in site or 'stack overflow' in site:
                webbrowser.open('https://stackoverflow.com')
                self.speak("Opening Stack Overflow")
            else:
                webbrowser.open(f'https://www.{site}.com')
                self.speak(f"Opening {site}")
        except Exception as e:
            print(f"Error opening website: {e}")
            self.speak("Sorry, couldn't open the website")
    
    def search_web(self, query):
        """Search on Google"""
        try:
            search_url = f"https://www.google.com/search?q={query}"
            webbrowser.open(search_url)
            self.speak(f"Searching for {query}")
        except Exception as e:
            print(f"Error searching: {e}")
            self.speak("Sorry, couldn't perform the search")
    
    def write_code(self, code_text):
        """Type code using keyboard simulation"""
        try:
            self.speak("I'll type the code in 3 seconds. Please focus on your editor")
            time.sleep(3)
            pyautogui.write(code_text, interval=0.05)
            self.speak("Code written successfully")
        except Exception as e:
            print(f"Error writing code: {e}")
            self.speak("Sorry, couldn't write the code")
    
    def create_file(self, filename, location="Desktop"):
        """Create a new file"""
        try:
            if location.lower() == "desktop":
                desktop = Path.home() / "Desktop"
                filepath = desktop / filename
            else:
                filepath = Path(location) / filename
            
            # Create file
            filepath.touch()
            self.speak(f"File {filename} created successfully")
        except Exception as e:
            print(f"Error creating file: {e}")
            self.speak("Sorry, couldn't create the file")
    
    def create_folder(self, foldername, location="Desktop"):
        """Create a new folder"""
        try:
            if location.lower() == "desktop":
                desktop = Path.home() / "Desktop"
                folderpath = desktop / foldername
            else:
                folderpath = Path(location) / foldername
            
            # Create folder
            folderpath.mkdir(exist_ok=True)
            self.speak(f"Folder {foldername} created successfully")
        except Exception as e:
            print(f"Error creating folder: {e}")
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
            print(f"Error opening folder: {e}")
            self.speak("Sorry, couldn't open the folder")
    
    def take_screenshot(self):
        """Take a screenshot"""
        try:
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"screenshot_{timestamp}.png"
            filepath = Path.home() / "Pictures" / filename
            
            # Take screenshot
            screenshot = pyautogui.screenshot()
            screenshot.save(filepath)
            
            self.speak("Screenshot saved to Pictures folder")
        except Exception as e:
            print(f"Error taking screenshot: {e}")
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
            self.speak(f"System name is {hostname}")
        except Exception as e:
            print(f"Error getting system info: {e}")
    
    def process_command(self, command):
        """Process voice commands"""
        if not command:
            return True
        
        # Exit commands
        if any(word in command for word in ['exit', 'quit', 'stop', 'bye', 'goodbye']):
            self.speak("Goodbye! Have a great day!")
            return False
        
        # Open applications
        elif 'open vscode' in command or 'open vs code' in command or 'open visual studio code' in command:
            self.open_application('vscode')
        
        elif 'open terminal' in command:
            self.open_application('terminal')
        
        elif 'open firefox' in command:
            self.open_application('firefox')
        
        elif 'open chrome' in command:
            self.open_application('chrome')
        
        elif 'open chromium' in command:
            self.open_application('chromium')
        
        elif 'open files' in command or 'open file manager' in command or 'open nautilus' in command:
            self.open_application('nautilus')
        
        elif 'open gedit' in command or 'open text editor' in command:
            self.open_application('gedit')
        
        elif 'open calculator' in command:
            self.open_application('calculator')
        
        elif 'open settings' in command:
            self.open_application('settings')
        
        # Open websites
        elif 'open youtube' in command:
            self.open_website('youtube')
        
        elif 'open google' in command:
            self.open_website('google')
        
        elif 'open facebook' in command:
            self.open_website('facebook')
        
        elif 'open github' in command:
            self.open_website('github')
        
        elif 'open stackoverflow' in command or 'open stack overflow' in command:
            self.open_website('stackoverflow')
        
        elif 'open' in command and '.com' in command:
            site = command.split('open')[1].strip()
            self.open_website(site)
        
        # Search web
        elif 'search for' in command or 'search' in command:
            query = command.replace('search for', '').replace('search', '').strip()
            if query:
                self.search_web(query)
        
        # Write code
        elif 'write code' in command or 'type code' in command:
            self.speak("What code should I write?")
            code = self.listen()
            if code:
                self.write_code(code)
        
        elif 'write' in command and 'python' in command:
            self.speak("Writing Python code")
            code = 'print("Hello, World!")'
            self.write_code(code)
        
        # File management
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
            self.speak("I can open applications like VS Code, Terminal, Firefox, Chrome. "
                      "I can open websites like YouTube, Google, GitHub. "
                      "I can search the web, write code, create files and folders, "
                      "take screenshots, and tell you the time and date. "
                      "Just speak naturally!")
        
        else:
            self.speak("Sorry, I don't understand that command. Say 'help' for available commands.")
        
        return True
    
    def run(self):
        """Main loop for the assistant"""
        self.speak("I'm ready to help. Say 'help' to know what I can do.")
        
        while True:
            try:
                command = self.listen()
                if not self.process_command(command):
                    break
            
            except KeyboardInterrupt:
                print("\n\nStopping assistant...")
                self.speak("Assistant stopped")
                break
            
            except Exception as e:
                print(f"Error: {e}")
                continue

if __name__ == "__main__":
    print("=" * 60)
    print("       Voice Assistant for Linux/Ubuntu")
    print("=" * 60)
    print("\nStarting assistant...\n")
    
    try:
        assistant = VoiceAssistantLinux()
        assistant.run()
    except Exception as e:
        print(f"\nFatal error: {e}")
        print("\nMake sure all dependencies are installed:")
        print("pip3 install SpeechRecognition pyttsx3 PyAutoGUI pyaudio")
