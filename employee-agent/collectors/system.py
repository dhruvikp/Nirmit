import getpass, platform, socket, uuid

def device_info():
    return {
        "username": getpass.getuser(),
        "hostname": socket.gethostname(),
        "platform": platform.platform(),
        "machine": platform.machine(),
    }

def device_id():
    # Stable-ish ID for the machine (you can replace with your own scheme)
    return str(uuid.getnode())
