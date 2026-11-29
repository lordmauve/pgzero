Examples
========
Pygame Zero has a collection of examples which you can use to learn by reading
or modifying the code of the game. You can also play with them! These examples
aren't provided with a normal installation of Pygame Zero but they're available
in the source code repository. If you have not installed Pygame Zero yet,
follow the :doc:`installation` guide first. To download and run the examples:

- Check your installed version with ``python -m pip show pgzero``. On the
  `GitHub repository <https://github.com/lordmauve/pgzero>`_, select the
  corresponding release tag before choosing **Code**, then **Download ZIP**.
  Examples from the development branch may use features that are not available
  in your installed release.
- Extract the ZIP file. You can move the ``examples`` folder to another
  location, but keep each game's files and asset folders together. The games
  need their images, sounds and music as well as their Python files.
- Open a terminal in the folder containing ``examples``.

For example, to run Pong, use::

    pgzrun examples/pong/pong.py

Reading & editing the source code is a great way to learn to code, so start
by changing a game's speed, colours or rules. Close the game window before
running another example.

List of example games
---------------------

Asteroids
^^^^^^^^^
Explore how to split a larger game into modules. The game uses vector movement,
actor collisions, timed callbacks and separate states for menus and gameplay.

.. image:: _static/asteroids.png
   :alt: Asteroids
   :height: 500
   :align: center

To play, run::

    pgzrun examples/asteroids/main.py

Basic
^^^^^
Start here for short examples of drawing, keyboard and mouse input, animation
and sound. Some of these examples are also explained in the documentation.
For example, run::

    pgzrun examples/basic/demo1.py

Flappybird
^^^^^^^^^^
See how an update loop combines gravity, keyboard input and collision detection.
Try changing the pipe gap, scrolling speed or flap strength.

.. image:: _static/flappybird.png
   :alt: Flappybird
   :height: 500
   :align: center

To play, run::

    pgzrun examples/flappybird/flappybird.py

Lander
^^^^^^
Learn how rotation, thrust and gravity affect a spacecraft's movement. The
update function uses elapsed time to control when the physics is updated.

.. image:: _static/lander.png
   :alt: Lander
   :height: 500
   :align: center

To play, run::

    pgzrun examples/lander/lander.py

Maze
^^^^
Generate a random maze and move through it with the arrow keys. The code shows
how to represent neighbouring cells and convert grid positions into screen
coordinates. Try the suggested changes in the game's opening comment.

To play, run::

    pgzrun examples/maze/maze.py

Memory
^^^^^^
Use mouse events to reveal cards on a grid and match pairs. Scheduled callbacks
hide unmatched cards after a delay without blocking the game loop.

.. image:: _static/memory.png
   :alt: Memory
   :height: 500
   :align: center

To play, run::

    pgzrun examples/memory/memory.py

Mines
^^^^^
Represent a board as a grid, place mines at random and count neighbouring mines.
Mouse events translate screen positions into cells to reveal or flag.

.. image:: _static/mines.png
   :alt: Mines
   :height: 300
   :align: center

To play, run::

    pgzrun examples/mines/mines.py

Pong
^^^^
Use rectangles for paddles and a ball, detect collisions and keep score. The
code groups the game's state and behaviour into classes.

.. image:: _static/pong.png
   :alt: Pong
   :height: 500
   :align: center

To play, run::

    pgzrun examples/pong/pong.py

Snake
^^^^^
Represent a moving snake on a tile grid using a deque. Follow how key events
change direction and scheduled ticks advance the snake.

.. image:: _static/snake.png
   :alt: Snake
   :height: 300
   :align: center

To play, run::

    pgzrun examples/snake/snake.py

Tetra puzzle
^^^^^^^^^^^^
Work with falling pieces, rotations and a grid-based board. The example's
``readme.rst`` lists the controls, including pause and reset.

.. image:: _static/tetra-puzzle.png
   :alt: Tetra Puzzle
   :height: 500
   :align: center

To play, run::

    pgzrun examples/tetra_puzzle/main.py

Tron
^^^^
Draw a bike's trail onto a separate surface and use it to detect collisions.
The code converts screen coordinates into a lower-resolution grid.

.. image:: _static/tron.png
   :alt: Tron
   :height: 500
   :align: center

To play, run::

    pgzrun examples/tron/tron.py
