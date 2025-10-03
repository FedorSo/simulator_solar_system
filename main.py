import pygame as pg
import math

pg.init()

SCREEN_WIDTH = 1300
SCREEN_HEIGHT = 900

FPS = 60

font = pg.font.Font(None, 40)

class Planet(pg.sprite.Sprite):
    def __init__(self, radius, orbit_radius, speed):
        self.radius = radius
        self.orbit_radius = orbit_radius
        self.speed = speed
        self.angle = 0

    def update(self):
        x = SCREEN_WIDTH / 2 + self.orbit_radius * math.cos(self.angle)
        y = SCREEN_HEIGHT / 2 + self.orbit_radius * math.sin(self.angle)

        self.coords = (x, y)

        self.angle += self.speed


class Game:
    def __init__(self):

        self.screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pg.display.set_caption("Solar System")

        self.clock = pg.time.Clock()

        self.is_running = True
        self.speed = 0.1

        self.venus = Planet(15, 80, 0.8 * self.speed)
        self.earth = Planet(16, 140, 0.5 * self.speed)
        self.mars = Planet(7.5, 200, 0.2 * self.speed)
        self.jupiter = Planet(40, 280, 0.1 * self.speed)
        self.saturn = Planet(35, 400, 0.07 * self.speed)
        self.uranus = Planet(21, 490, 0.05 * self.speed)
        self.neptune = Planet(20, 560, 0.03 * self.speed)

        self.run()

    def event(self):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                self.is_running = False

    def run(self):
        self.is_running = True
        while self.is_running:
            self.event()
            self.update()
            self.draw()
            self.clock.tick(FPS)
            pg.display.flip()
        pg.quit()
        quit()

    def draw(self):
        self.screen.fill("black")
        pg.draw.circle(self.screen, "yellow", (SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2), 50)
        pg.draw.circle(self.screen, "#AC5300", self.venus.coords, self.venus.radius)
        pg.draw.circle(self.screen, "#115CB1", self.earth.coords, self.earth.radius)
        pg.draw.circle(self.screen, "#B30E0E", self.mars.coords, self.mars.radius)
        pg.draw.circle(self.screen, "#C7A431", self.jupiter.coords, self.jupiter.radius)
        pg.draw.circle(self.screen, "#974C07", self.saturn.coords, self.saturn.radius)
        pg.draw.circle(self.screen, "#12D3B3", self.uranus.coords, self.uranus.radius)
        pg.draw.circle(self.screen, "#0032D6", self.neptune.coords, self.neptune.radius)

    def update(self):
        self.venus.update()
        self.earth.update()
        self.mars.update()
        self.jupiter.update()
        self.saturn.update()
        self.uranus.update()
        self.neptune.update()

if __name__ == "__main__":
    game = Game()