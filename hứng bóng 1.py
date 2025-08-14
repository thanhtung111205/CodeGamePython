import pygame
import random
from math import sin, cos, pi, log
from tkinter import Tk, Canvas, Label

# Khởi tạo Pygame
pygame.init()

# Các màu sắc
PINK = (255, 185, 182)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)
GRAY = (100, 100, 100)

# Cấu hình cửa sổ game
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Catch the Ball")

# Các thông số cho trò chơi
basket_width = 100
basket_height = 20
basket_x = SCREEN_WIDTH // 2 - basket_width // 2
basket_y = SCREEN_HEIGHT - basket_height - 10
basket_speed = 10

ball_radius = 20
ball_x = random.randint(ball_radius, SCREEN_WIDTH - ball_radius)
ball_y = -ball_radius
ball_speed = 5
ball_speed_increment = 0.1  # Tốc độ tăng của bóng khi điểm số tăng

score = 0
fail = 0
max_negative_score = -3  # Điểm tối đa để game over
font = pygame.font.Font(None, 36)
game_over_font = pygame.font.Font(None, 72)  # Phông chữ lớn hơn cho game over

player_name = ""  # Biến lưu tên người chơi

# Hàm vẽ rổ
def draw_basket(x, y):
    pygame.draw.rect(screen, WHITE, [x, y, basket_width, basket_height])

# Hàm vẽ quả bóng
def draw_ball(x, y):
    pygame.draw.circle(screen, RED, (x, y), ball_radius)

# Hàm vẽ nền mờ cho game over
def draw_game_over_background():
    overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    overlay.set_alpha(128)  # Đặt độ mờ cho lớp phủ
    overlay.fill(GRAY)
    screen.blit(overlay, (0, 0))

# Hàm yêu cầu người chơi nhập tên
def input_player_name():
    global player_name
    input_box = pygame.Rect(SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 - 20, 200, 40)
    color_inactive = pygame.Color('lightskyblue3')
    color_active = pygame.Color('dodgerblue2')
    color = color_inactive
    active = False
    text = 'Player: '
    done = False

    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
            if event.type == pygame.MOUSEBUTTONDOWN:
                if input_box.collidepoint(event.pos):
                    active = not active
                else:
                    active = False
                color = color_active if active else color_inactive
            if event.type == pygame.KEYDOWN:
                if active:
                    if event.key == pygame.K_RETURN:
                        player_name = text
                        done = True
                    elif event.key == pygame.K_BACKSPACE:
                        text = text[:-1]
                    else:
                        text += event.unicode

        screen.fill(PINK)
        txt_surface = font.render(text, True, color)
        width = max(200, txt_surface.get_width() + 10)
        input_box.w = width
        screen.blit(txt_surface, (input_box.x + 5, input_box.y + 5))
        pygame.draw.rect(screen, color, input_box, 2)

        pygame.display.flip()
        pygame.time.Clock().tick(30)

    return text

# Hàm hiển thị trái tim khi game over
def show_heart_with_name():
    root = Tk()
    canvas = Canvas(root, bg='black', height=CANVAS_HEIGHT, width=CANVAS_WIDTH)
    canvas.pack()
    heart = Heart()
    draw(root, canvas, heart)
    name_label = Label(root, text=f"{player_name}", bg='black', fg='white', font=("Helvetica", 16))
    name_label.pack()
    root.mainloop()

# Hàm chạy game
def run_game():
    global ball_x, ball_y, basket_x, basket_y, fail, score, ball_speed, player_name
    ball_x = random.randint(ball_radius, SCREEN_WIDTH - ball_radius)
    ball_y = -ball_radius
    running = True
    clock = pygame.time.Clock()

    # Yêu cầu nhập tên người chơi
    player_name = input_player_name()

    while running:
        screen.fill(PINK)  # Đặt màu nền trò chơi

        # Xử lý sự kiện
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Di chuyển rổ theo phím mũi tên trái/phải
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and basket_x > 0:
            basket_x -= basket_speed
        if keys[pygame.K_RIGHT] and basket_x < SCREEN_WIDTH - basket_width:
            basket_x += basket_speed

        # Di chuyển và vẽ quả bóng
        ball_y += ball_speed
        if ball_y > SCREEN_HEIGHT + ball_radius:
            ball_x = random.randint(ball_radius, SCREEN_WIDTH - ball_radius)
            ball_y = -ball_radius
            fail -= 1  # Mất điểm nếu bóng rơi xuống mà không bị bắt

        # Kiểm tra va chạm giữa quả bóng và rổ
        if ball_y + ball_radius > basket_y and ball_x >= basket_x and ball_x <= basket_x + basket_width:
            score += 1
            ball_speed += ball_speed_increment  # Tăng tốc độ bóng
            ball_x = random.randint(ball_radius, SCREEN_WIDTH - ball_radius)
            ball_y = -ball_radius

        # Vẽ rổ và điểm số
        draw_basket(basket_x, basket_y)
        draw_ball(ball_x, ball_y)
        text = font.render(f"Score: {score}", True, WHITE)
        screen.blit(text, (10, 10))
        text = font.render(f"Fail: {fail}", True, WHITE)
        screen.blit(text, (10, 80))

        # Kiểm tra điều kiện game over
        if fail <= max_negative_score:
            draw_game_over_background()
            game_over_text = game_over_font.render("Game Over", True, RED)
            screen.blit(game_over_text, (SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 - 50))
            pygame.display.update()  # Cập nhật màn hình
            pygame.time.wait(2000)  # Chờ 2 giây trước khi hiển thị trái tim
            running = False

            # Hiển thị hình trái tim và tên người chơi
            show_heart_with_name()

        pygame.display.update()  # Cập nhật màn hình
        clock.tick(60)  # Giới hạn frames per second

    pygame.quit()  # Kết thúc pygame

# Phần vẽ trái tim bằng tkinter

CANVAS_WIDTH = 640 
CANVAS_HEIGHT = 480 
CANVAS_CENTER_X = CANVAS_WIDTH / 2  
CANVAS_CENTER_Y = CANVAS_HEIGHT / 2  
IMAGE_ENLARGE = 11  
HEART_COLOR = "#DD0000" 

def heart_function(t, shrink_ratio: float = IMAGE_ENLARGE):
    x = 16 * (sin(t) ** 3)
    y = -(13 * cos(t) - 5 * cos(2 * t) - 2 * cos(3 * t) - cos(4 * t))
    x *= shrink_ratio
    y *= shrink_ratio
    x += CANVAS_CENTER_X
    y += CANVAS_CENTER_Y
    return int(x), int(y)

def scatter_inside(x, y, beta=0.15):
    ratio_x = - beta * log(random.random())
    ratio_y = - beta * log(random.random())
    dx = ratio_x * (x - CANVAS_CENTER_X)
    dy = ratio_y * (y - CANVAS_CENTER_Y)
    return x - dx, y - dy

def shrink(x, y, ratio):
    force = -1 / (((x - CANVAS_CENTER_X) ** 2 + (y - CANVAS_CENTER_Y) ** 2) ** 0.6)  
    dx = ratio * force * (x - CANVAS_CENTER_X)
    dy = ratio * force * (y - CANVAS_CENTER_Y)
    return x - dx, y - dy

def curve(p):
    return 2 * (2 * sin(4 * p)) / (2 * pi)

class Heart:
    def __init__(self, generate_frame=20):
        self._points = set()  
        self._edge_diffusion_points = set()  
        self._center_diffusion_points = set()  
        self.all_points = {}  
        self.build(2000)
        self.random_halo = 1000
        self.generate_frame = generate_frame
        for frame in range(generate_frame):
            self.calc(frame)

    def build(self, number):
        for _ in range(number):
            t = random.uniform(0, 2 * pi)  
            x, y = heart_function(t)
            self._points.add((x, y))
        for _x, _y in list(self._points):
            for _ in range(3):
                x, y = scatter_inside(_x, _y, 0.05)
                self._edge_diffusion_points.add((x, y))
        point_list = list(self._points)
        for _ in range(4000):
            x, y = random.choice(point_list)
            x, y = scatter_inside(x, y, 0.17)
            self._center_diffusion_points.add((x, y))

    @staticmethod
    def calc_position(x, y, ratio):
        force = 1 / (((x - CANVAS_CENTER_X) ** 2 + (y - CANVAS_CENTER_Y) ** 2) ** 0.520) 
        dx = ratio * force * (x - CANVAS_CENTER_X) + random.randint(-1, 1)
        dy = ratio * force * (y - CANVAS_CENTER_Y) + random.randint(-1, 1)
        return x - dx, y - dy

    def calc(self, generate_frame):
        ratio = 10 * curve(generate_frame / 10 * pi)  
        halo_radius = int(4 + 6 * (1 + curve(generate_frame / 10 * pi)))
        halo_number = int(3000 + 4000 * abs(curve(generate_frame / 10 * pi) ** 2))
        all_points = []
        heart_halo_point = set()  
        for _ in range(halo_number):
            t = random.uniform(0, 2 * pi)  
            x, y = heart_function(t, shrink_ratio=11.6)  
            x, y = shrink(x, y, halo_radius)
            if (x, y) not in heart_halo_point:
                heart_halo_point.add((x, y))
                x += random.randint(-14, 14)
                y += random.randint(-14, 14)
                size = random.choice((1, 2, 2))
                all_points.append((x, y, size))
        for x, y in self._points:
            x, y = self.calc_position(x, y, ratio)
            size = random.randint(1, 3)
            all_points.append((x, y, size))
        for x, y in self._edge_diffusion_points:
            x, y = self.calc_position(x, y, ratio)
            size = random.randint(1, 2)
            all_points.append((x, y, size))
        for x, y in self._center_diffusion_points:
            x, y = self.calc_position(x, y, ratio)
            size = random.randint(1, 2)
            all_points.append((x, y, size))
        self.all_points[generate_frame] = all_points

    def render(self, render_canvas, render_frame):
        for x, y, size in self.all_points[render_frame % self.generate_frame]:
            render_canvas.create_rectangle(x, y, x + size, y + size, width=0, fill=HEART_COLOR)

def draw(main: Tk, render_canvas: Canvas, render_heart: Heart, render_frame=0):
    render_canvas.delete('all')
    render_heart.render(render_canvas, render_frame)
    main.after(160, draw, main, render_canvas, render_heart, render_frame + 1)

# Hàm main để chạy game
if __name__ == '__main__':
    run_game()
