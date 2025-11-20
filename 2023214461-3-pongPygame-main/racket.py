import pygame


class racket(pygame.sprite.Sprite):
    """
    球拍类，存放相关参数
    """

    rkth = 100  # 球拍默认宽度
    rkwh = 10  # 球拍厚度
    rkstep = 0  # 每秒球拍移动的像素个数

    def __init__(self, color, size, speed, img=False):
        pygame.sprite.Sprite.__init__(self)
        if img:  # 有图用图，忽略大小size设置，大小由图片大小确定
            try:
                self.image = pygame.image.load(img)
                self.rkwh = self.image.get_size()[0]  # 大小修正
                self.rkth = self.image.get_size()[1]
            except Exception as e:  # 图片文件发生错误用方块替代
                print("温馨提示： ", e, "， 请正确配置图片文件")
                self.image = pygame.Surface(size)
                self.width = size
                self.image.fill(color)
        else:  # 没图用方块替代
            self.image = pygame.Surface(size)
            (self.rkwh, self.rkth) = size
            self.image.fill(color)
        self.rect = self.image.get_rect()  # 位置数据
        self.rkstep = speed

    def reset(self, height):
        # 将球拍放在屏幕下方
        self.rect.y = height - self.rkwh

    def move(self, width, event=None, mouse_x=None):
        if event:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and self.rect.x - self.rkstep >= 0:
                    self.rect.x -= self.rkstep
                elif event.key == pygame.K_RIGHT and self.rect.x + self.rkth + self.rkstep <= width:
                    self.rect.x += self.rkstep
        elif mouse_x is not None:
            # 鼠标控制，确保球拍在屏幕内
            self.rect.x = max(0, min(mouse_x - self.rkth // 2, width - self.rkth))
