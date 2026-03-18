Installation
1. Clone the repository
git clone https://github.com/your-username/treasure-hunt-maze-game.git
cd treasure-hunt-maze-game

3. Install dependencies
pip install pygame

How to Run
python main.py

Controls

Arrow Keys — Move
Space — Start game
R — Restart after losing or winning
Q — Quit after losing or winning

Gameplay
Explore the maze and collect all treasures.
The exit remains locked until every treasure is collected.
Avoid the enemy, which roams the maze and chases the player when nearby.
Pick up the freeze power-up to stop the enemy temporarily.
Reach the unlocked exit to move to the next level.
Complete all levels to win.

Level Symbols
The level map in maze.py uses these symbols:
Symbol	Meaning
#	Wall
P	Player start
T	Treasure
M	Enemy start
E	Exit
F	Freeze power-up
Assets
The game uses custom assets stored in the assets/ folder:

Images
player sprite
enemy sprite
wall tile
treasure sprite
locked exit sprite
unlocked exit sprite
freeze power-up sprite

Sounds
treasure collection
hit sound
win sound
power-up sound

Future Improvements
smarter pathfinding enemy
animated sprites
pause menu
background music
more levels
different enemy types
save/load system
mobile-friendly version

Author
Benjik611

License
This project is open for learning and personal use.
