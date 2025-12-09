import os
import time
import subprocess
import socket

chrome_host = "chrome-node-service"
chrome_port = 5555

def wait_for_chrome_node():
    print("Checking Chrome Node...")
    while True:
        s = socket.socket()
        try:
            s.connect((chrome_host, chrome_port))
            print("Chrome Node is READY!")
            s.close()
            return
        except:
            print("Waiting for chrome node...")
            time.sleep(2)

if __name__ == "__main__":
    wait_for_chrome_node()
    subprocess.run(["pytest", "-q"])
