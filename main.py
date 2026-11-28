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
pygame.display.set_mode((1200,800))

