About:

It prevents a computer from going idle by monitoring the mouse cursor’s position. 
It works as follows:
- Continuously checks the current cursor location.
- Waits for 40 seconds to see if the cursor remains idle.
- If no movement is detected, it automatically moves the cursor to random positions on the screen every 5 seconds.
- The loop continues until the user manually stops the program.

Essentially, it acts as an “anti-idle” tool that simulates activity to keep
the system awake.


How to run?
open your powershall or cmd
Install requirements:
pip install -r requirements.txt

After installation is completed

run on cmd :
python ac.py

auto cursor starts working
to turn it off
enter ctrl+c in a same cmd window