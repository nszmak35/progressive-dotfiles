import os
import time
import random

screenshot_name = f"screenshot_{time.strftime("%m_%H_%M_%S")}-{random.randint(1,100)}.png"

os.system(f"grim {screenshot_name}")
