# Particle Playground

A stress relieving game where your mouse emits randomized bouncing particles on screen upon clicking.

![demo](demo.gif)

## Run it

python particles.py

(needs pygame: sudo pacman -S python-pygame)

## How it works

It's built through the implementation of classes in python to form a blueprint with generalized characteristics to create multiple different particles following the blueprint.

All the particles are managed through a list which stores each particle. As the mouse button is pressed, a particle is created and its details are appended to the list. Helps in making multiple particles co-exist until they come to rest.

## Ideas for later

Adding a smooth vanishing effect to the balls, make them compress under contact with balls and make them collide with each other.
