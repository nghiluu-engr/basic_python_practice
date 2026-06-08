import pygame, sys
pygame.init()

screen = pygame.display.set_mode((800, 500))
pygame.display.set_caption("Tô màu đơn giản")

# 5 vùng chữ nhật, kiểm tra click bằng .collidepoint() #tọa độ 5 vùng trống tô màu
REGIONS = [
    {"name": "Vùng 1", "rect": pygame.Rect(50,  50,  150, 150), "color": (255,255,255)},
    {"name": "Vùng 2", "rect": pygame.Rect(250, 50,  150, 150), "color": (255,255,255)},
    {"name": "Vùng 3", "rect": pygame.Rect(450, 50,  150, 150), "color": (255,255,255)},
    {"name": "Vùng 4", "rect": pygame.Rect(150, 280, 150, 150), "color": (255,255,255)},
    {"name": "Vùng 5", "rect": pygame.Rect(400, 280, 150, 150), "color": (255,255,255)},
]

PALETTE = [(231,76,60),(39,174,96),(52,152,219),(241,196,15),(155,89,182),(230,126,34)] #bảng màu

selected = None

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit(); sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos

            #khi chuột được click, ctrinh sẽ kiểm tra, trước tiên xem có vùng nào đã được chọn trước đó chưa, nếu chưa thì 
            #lưu địa chỉ vùng vừa được click --> if selected is None
            #nếu đã được click thì chọn màu --> else
            if selected is None: #trường hợp chưa vùng nào được chọn
                for i, r in enumerate(REGIONS): #xét qua REGIONS, i là index, r là giá trị phần tử tại index tương ứng
                    if r["rect"].collidepoint(mx, my):  #xét vị trí click chuột có nằm trong vùng trống cần tô không
                        selected = i #nếu có thì lưu địa chỉ đó
                        print(i)
                        break
            else: #trường hợp đã được chọn, tiến hành tô màu
                for i, color in enumerate(PALETTE): 
                    cx, cy = 80 + i * 60, 460 #xét tọa độ cx, cy từng hình tròn bảng màu
                    if ((mx-cx)**2 + (my-cy)**2) ** 0.5 < 20: #dùng công thức tính độ dài vector, nếu độ dài vector (điểm click
                                                                #đến trung tâm hình tròn) có vượt quá bán bánh kính hay không, nếu vượt quá
                                                                #chứng tỏ điểm nằm ngoài hình tròn
                        REGIONS[selected]["color"] = color
                        selected = None
                        break

    screen.fill((240, 240, 240))

    for i, r in enumerate(REGIONS):
        pygame.draw.rect(screen, r["color"], r["rect"])
        border = (100,149,237) if i == selected else (50,50,50)
        pygame.draw.rect(screen, border, r["rect"], 3)

    # Vẽ bảng màu
    for i, color in enumerate(PALETTE):
        cx, cy = 80 + i * 60, 460
        pygame.draw.circle(screen, color, (cx, cy), 20)
        # pygame.draw.circle(screen, (50,50,50), (cx, cy), 20, 2)

