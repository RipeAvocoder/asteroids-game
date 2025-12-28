import pygame


# In circleshape.py
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        # Use self.__class__.containers to get the class-level containers
        if hasattr(self.__class__, "containers"):
            pygame.sprite.Sprite.__init__(self, self.__class__.containers)
            print(f"{self.__class__.__name__} added to groups: {self.groups()}")
        else:
            pygame.sprite.Sprite.__init__(self)
            print(f"WARNING: {self.__class__.__name__} has no containers!")

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        raise NotImplementedError

    def update(self, dt):
        raise NotImplementedError

    def collides_with(self, other):
        distance = self.position.distance_to(other.position)
        return distance <= self.radius + other.radius

