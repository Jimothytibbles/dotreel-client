import sys
from pathlib import Path
import webview
from updater import update

VERSION = "dev"  # the release build writes the tag here
update("Jimothytibbles/dotreel-client", "DotReelPlayer.exe", VERSION)

page = Path(getattr(sys, "_MEIPASS", Path(__file__).parent)) / "index.html"
# file:// URL and private_mode=False keep the saved server address between launches
webview.create_window("DotReel", page.resolve().as_uri(), width=1000, height=700, background_color="#000000")
webview.start(private_mode=False)
