import pygame


class ball(pygame.sprite.Sprite):
    def __init__(self, color, width, size, speed, img=False):
        pygame.sprite.Sprite.__init__(self)
        if img:
            try:
                self.image = pygame.image.load(img)
            except Exception as e:
                print("温馨提示： ", e, "， 请正确配置图片文件")
                self.image = pygame.Surface((width, width))
                self.image.fill(color)
        else:
            self.image = pygame.Surface((width, width))
            self.image.fill(color)
        self.rect = self.image.get_rect()
        self.speedx, self.speedy = speed
        self.width = width
        self.size = size

    def update(self):
        self.rect.x += self.speedx
        self.rect.y += self.speedy

        # 左右边界检测
        if self.rect.x < 0 or self.rect.x + self.width > self.size[0]:
            self.speedx = -self.speedx

        # 上边界检测
        if self.rect.y < 0:
            self.speedy = -self.speedy

    def reset(self, speed):
        self.speedx, self.speedy = speed
        self.rect.x = 490
        self.rect.y = 80