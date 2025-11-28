# -*- coding:utf-8 -*-
# # 作业5.8.1
# f = open('file.txt', 'r')
#
# while True:
#     content = f.readline()
#     if content:
#         if content[0] != '#':
#             print(content)
#     else:
#         break
#
#
# f.close()
import sys


# # 作业 5.8.2
# def tianjia():
#     wenjian = open('Secret.txt', 'a+')
#     if wenjian.tell() != 0:
#         wenjian.write("\n")
#     shuruwangzhi = input("请输入网址名: ")
#     wenjian.write("网址: ")
#     wenjian.write(shuruwangzhi)
#     wenjian.write("\n")
#     shurumimia = input("请输入密码: ")
#     wenjian.write("密码: ")
#     wenjian.write(shurumimia)
#     wenjian.close()
#     return
#
#
# def xiugai():
#     try:
#         alist = []
#         i = 0
#         with open('Secret.txt', 'r+') as f:
#             content = f.readline()
#             print('请选择需要修改的部分: ')
#             while content:
#                 alist.append(content)
#                 print('%d. %s' % (i + 1, content), end='')
#                 content = f.readline()
#                 i += 1
#         print()
#         xgchoice = input()
#         while not xgchoice.isdigit():
#             xgchoice = input("请输入正确数字！")
#         weizhi = int(xgchoice) - 1
#         if weizhi >= i or weizhi < 0:
#             print("超出内容！")
#             return
#         else:
#             newxg = input("请输入修改内容: ")
#             print(alist[weizhi])
#             alist[weizhi] = alist[weizhi].replace(alist[weizhi], newxg)
#         with open('Secret.txt', 'w+') as f:
#             f.writelines("%s" % item for item in alist)
#     except FileNotFoundError:
#         print("文件不存在，无法修改!")
#     return
#
#
# def chakan():
#     try:
#         with open('Secret.txt', 'r') as f:
#             for line in f:
#                 print(line.strip())
#     except FileNotFoundError:
#         print("文件不存在，无法查看!")
#     return
#
#
# def shanchu():
#     try:
#         alist = []
#         i = 0
#         with open('Secret.txt', 'r') as f:
#             content = f.readline()
#             print('请选择需要删除的部分: ')
#             while content:
#                 alist.append(content)
#                 print('%d. %s' % (i+1, content), end='')
#                 content = f.readline()
#                 i += 1
#         print()
#         scchoice = input()
#         while not scchoice.isdigit():
#             scchoice = input("请输入正确数字！")
#         weizhi = int(scchoice) - 1
#         if weizhi >= i or weizhi < 0:
#             print("超出内容！")
#             return
#         else:
#             print(alist[weizhi])
#             del alist[weizhi]
#             print(alist)
#         with open('Secret.txt', 'w+') as f:
#             f.writelines("%s" % item for item in alist)
#     except FileNotFoundError:
#         print("文件不存在，无法删除!")
#     return
#
#
# def tuichu():
#     sys.exit()
#
#
# while True:
#     print("请选择操作：\n1. 添加密码\n2. 修改密码"
#           "\n3. 查看密码\n4. 删除密码\n5. 退出")
#     choice = input()
#     match choice:
#         case '1':
#             tianjia()
#             print("添加完成！")
#         case '2':
#             xiugai()
#         case '3':
#             chakan()
#         case '4':
#             shanchu()
#             print("删除完成！")
#         case '5':
#             tuichu()
#         case _:
#             print("请选择正确选项！")
