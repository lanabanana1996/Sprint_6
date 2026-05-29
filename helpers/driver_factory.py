import os
import subprocess
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service as FirefoxService


class QuietFirefoxService(FirefoxService):
    def _terminate_process(self):
        try:
            if self.process is None:
                return

            for stream in (
                self.process.stdin,
                self.process.stdout,
                self.process.stderr,
            ):
                try:
                    stream.close()
                except AttributeError:
                    pass

            self.process.terminate()
            try:
                self.process.wait(60)
            except subprocess.TimeoutExpired:
                self.process.kill()
        except PermissionError:
            # Snap Firefox can finish the session but deny SIGTERM during teardown.
            return
        except OSError:
            return


def get_firefox_binary():
    firefox_binary = os.getenv("FIREFOX_BINARY")
    if firefox_binary:
        return firefox_binary

    snap_firefox_binary = Path("/snap/firefox/current/usr/lib/firefox/firefox")
    if snap_firefox_binary.exists():
        return str(snap_firefox_binary)

    return None


def get_firefox_options():
    options = Options()
    firefox_binary = get_firefox_binary()
    if firefox_binary:
        options.binary_location = firefox_binary

    if os.getenv("HEADLESS", "false").lower() == "true":
        options.add_argument("--headless")

    return options


def create_firefox_driver():
    service = QuietFirefoxService(log_output=subprocess.DEVNULL)
    driver = webdriver.Firefox(options=get_firefox_options(), service=service)
    driver.set_window_size(1920, 1080)
    return driver
