import pygame

class Platform:
    def __init__(self, x, y, length, section_height=None, section_width=None, screen=None):
        self.x = x * section_width
        self.y = y
        self.length = length
        self.top = self.draw(section_height, section_width, screen)

    def draw(self, section_height, section_width, screen):
        line_width = 7
        platform_color = (225, 51, 129)
        for i in range(self.length):
            bot_coord = self.y + section_height
            left_coord = self.x + (section_width * i)
            mid_coord = left_coord + (section_width * 0.5)
            right_coord = left_coord + section_width
            top_coord = self.y
            # draw 4 lines, top, bot, left diag, right diag
            pygame.draw.line(screen, platform_color, (left_coord, top_coord),
                             (right_coord, top_coord), line_width)
            pygame.draw.line(screen, platform_color, (left_coord, bot_coord),
                             (right_coord, bot_coord), line_width)
            pygame.draw.line(screen, platform_color, (left_coord, bot_coord),
                             (mid_coord, top_coord), line_width)
            pygame.draw.line(screen, platform_color, (mid_coord, top_coord),
                             (right_coord, bot_coord), line_width)
        # get the top platform 'surface'
        top_line = pygame.rect.Rect(
            (self.x, self.y), (self.length * section_width, 2))
        # pygame.draw.rect(screen, 'blue', top_line)
        return top_line
