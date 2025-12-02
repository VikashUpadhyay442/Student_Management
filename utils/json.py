import json
from colorama import Fore,init
init(autoreset=True)

ERROR=Fore.RED
OTHER=Fore.BLUE

JSON_FILE = "data.json"

def load_json() ->dict:
    try:
        with open(JSON_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return{}
    except json.JSONDecodeError:
        print(f"{ERROR}[WARNING]: File {JSON_FILE} is corrupt or empty.")
        input(f"{OTHER}Press Enter key to start a new file:")
        return {}
    except Exception as e:
        print(f"{ERROR}[WARNING]: An unexpected Error occurred when loading {JSON_FILE} : {e}")
        return {}

def dump_json(data):
    with open(JSON_FILE, "w") as f:
        json.dump(data, f, indent=4)
