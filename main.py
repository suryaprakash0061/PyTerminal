# main.py
import os
import shutil

# Optional system monitoring
try:
    import psutil
    PSUTIL_AVAILABLE = True
except ImportError:
    PSUTIL_AVAILABLE = False


class PyTerminal:
    def __init__(self):
        self.history = []  # store command history

    # Main executor
    def execute(self, command: str):
        parts = command.strip().split()
        if not parts:
            return

        cmd = parts[0].lower()

        # --- File and directory commands ---
        if cmd == "pwd":
            print(os.getcwd())

        elif cmd == "ls":
            files = os.listdir()
            print("  ".join(files) if files else "(empty)")

        elif cmd == "cd":
            if len(parts) > 1:
                try:
                    os.chdir(parts[1])
                except FileNotFoundError:
                    print(f"No such directory: {parts[1]}")
            else:
                print("Usage: cd <directory>")

        elif cmd == "mkdir":
            if len(parts) > 1:
                os.makedirs(parts[1], exist_ok=True)
                print(f"Directory '{parts[1]}' created.")
            else:
                print("Usage: mkdir <folder_name>")

        elif cmd == "rm":
            if len(parts) > 1:
                target = parts[1]
                try:
                    if os.path.isdir(target):
                        shutil.rmtree(target)
                        print(f"Directory '{target}' removed.")
                    elif os.path.isfile(target):
                        os.remove(target)
                        print(f"File '{target}' removed.")
                    else:
                        print(f"No such file or directory: '{target}'")
                except Exception as e:
                    print(f"Error removing '{target}': {e}")
            else:
                print("Usage: rm <file_or_folder>")

        # --- System monitoring ---
        elif cmd == "cpu":
            if PSUTIL_AVAILABLE:
                print(f"CPU Usage: {psutil.cpu_percent(interval=1)}%")
            else:
                print("psutil not installed. Install with: pip install psutil")

        elif cmd == "mem":
            if PSUTIL_AVAILABLE:
                mem = psutil.virtual_memory()
                print(f"Memory Usage: {mem.percent}% ({mem.used//(1024**2)}MB used of {mem.total//(1024**2)}MB)")
            else:
                print("psutil not installed. Install with: pip install psutil")

        elif cmd == "ps":
            if PSUTIL_AVAILABLE:
                print("PID\tName")
                for proc in psutil.process_iter(['pid', 'name']):
                    try:
                        print(f"{proc.info['pid']}\t{proc.info['name']}")
                    except (psutil.NoSuchProcess, psutil.AccessDenied):
                        continue
            else:
                print("psutil not installed. Install with: pip install psutil")

        # --- AI commands ---
        elif cmd == "ai":
            query = " ".join(parts[1:])
            self.handle_ai(query)

        # --- History ---
        elif cmd == "history":
            for i, h in enumerate(self.history, 1):
                print(f"{i}: {h}")

        # --- Help ---
        elif cmd == "help":
            print("Commands: pwd, ls, cd, mkdir, rm, cpu, mem, ps, history, ai <query>, exit")

        # --- Exit ---
        elif cmd == "exit":
            print("Exiting terminal...")
            exit(0)

        else:
            print(f"Command not found: {cmd}")

    # Rule-based AI interpreter
    def handle_ai(self, query: str):
        q = query.lower()

        # --- Create folder ---
        if "create" in q and "folder" in q:
            words = q.split()
            folder_name = "new_folder"
            if "called" in words:
                folder_name = words[words.index("called") + 1]
            elif "named" in words:
                folder_name = words[words.index("named") + 1]
            os.makedirs(folder_name, exist_ok=True)
            print(f"[AI] Created folder '{folder_name}'")
            return

        # --- Move file ---
        if "move" in q and "into" in q:
            words = q.split()
            try:
                file_name = words[words.index("move") + 1]
                folder_name = words[words.index("into") + 1]
                if os.path.isfile(file_name) and os.path.isdir(folder_name):
                    shutil.move(file_name, os.path.join(folder_name, file_name))
                    print(f"[AI] Moved '{file_name}' into '{folder_name}'")
                else:
                    print("[AI] File or folder does not exist")
            except Exception as e:
                print(f"[AI] Could not interpret command: {e}")
            return

        # --- Remove folder or file ---
        if ("remove" in q or "delete" in q) and ("folder" in q or "file" in q):
            words = q.split()
            target_name = words[-1]  # last word assumed as target
            if os.path.isdir(target_name):
                shutil.rmtree(target_name)
                print(f"[AI] Removed folder '{target_name}'")
            elif os.path.isfile(target_name):
                os.remove(target_name)
                print(f"[AI] Removed file '{target_name}'")
            else:
                print(f"[AI] No such file or folder: '{target_name}'")
            return

        print("[AI] Sorry, I didn't understand that query.")

    # Terminal loop
    def start(self):
        print("===== Python Terminal =====")
        print("Type 'help' for commands, 'exit' to quit.")
        while True:
            try:
                command = input(f"{os.getcwd()}$ ").strip()
                if command:
                    self.history.append(command)
                    self.execute(command)
            except KeyboardInterrupt:
                print("\nUse 'exit' to quit.")
            except EOFError:
                print("\nExiting terminal...")
                break


if __name__ == "__main__":
    terminal = PyTerminal()
    terminal.start()
