# def print_quarter(x,y):
#     if x > 0 and y > 0:
#         print("I")
#     elif x > 0 and y < 0:
#         print("IV")
#     elif x < 0 and y < 0:
#         print("III")
#     elif x < 0 and y > 0:
#         print("II")
#     elif x == 0 and y == 0:
#         print("TO")
#     else:
#         print("точка на оси")

# def ask_password():
#     password = 993
#     for i in range(3):
#      correct_password = input("Введите ВЕРНЫЙ пароль")
#     if correct_password == password:
#      print("Пароль верный")
#      return
#     print("Пароль неверный")
#
# ask_password()
# def check_string(input_string):
#     balance = 0
#     for char in input_string:
#         if char =='(':
#             balance += 1
#         elif char == ")":
#             balance -= 1
#     if balance == 0:
#         print("ok")
#     else:
#         print("не ок")
# check_string("(((()))")
#


# def print_sum_two_nums(nums1,nums2):
#     result = nums1 + nums2
#     return result
# x = 23
# y = 56
# z = print_sum_two_nums(x,y)
# print(z)
import pygame
pygame.init()
win = pygame.display.set_mode((680,500))
color = (250,250,200)
win.fill(color)



pygame.display.update()
pygame.draw.lines(win,(0,0,0), True, ((200,200),(300,250)), 10)
pygame.display.update()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
pygame.display.update()