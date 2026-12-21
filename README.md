## Develop of a arcade game for implementation of Oriented Objects Programming in Python (pygame)

>Prerequisites
>Python 3.13 installed (see the Bookbot project for help if you don't already have this)
>
>The uv project/package manager
><br>
>Add the pygame library as a project dependency:
><br>
>`uv add pygame==2.6.1`

### Vectors, collision detection and game loops

1) The sense of games is a 3 steps loop:
Check for player inputs, update the 'game world' and draw the game to the screen.


2) Our ship player is a triangle, whereas for collision detection we cheat a bit, secretly the player is a cicrle, so collition detection is between cricles 

![Logo](https://github.com/juroldan-max/asteroids_py_game/blob/main/triangle_circ.png?raw=true)

Sprite is an object in pygame usually a `pygame.sprite.Sprite` subclass, the object belong to a group `kill()` and `alive()`. Everything else is data that your subclass add.

Sprite class represent visual objects
CircleShape class is basis of creation of objects 
In general get atributes for rotation, position, velocity and radius

**example for Asteroid that inherit from CircleShape**
```python

from circleshape import CircleShape

class Asteroid(CircleShape):
    def __init__(self, x:float, y: float, radius: float) ->None:
        super().__init__(x,y, radius)
```

---

### Classes and Inherits

Player class in player.py inherit from CircleShape
Asteroid class in asteroid.py inherit from CircleShape
In general main.py file make the game run and contain the essential game loop logic.

