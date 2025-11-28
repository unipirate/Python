# -*- coding:utf-8 -*-

# namesList = ['xiaoWang', 'xiaoZhang', 'xiaoHua']
# for name in namesList:
#     print(name)

# 作业3.16.1
# jianPanShuRu = input("请输入数字: ")
# shuLie = []
#
#
# def jiancha(shuru):
#     if str.isdigit(shuru):
#         return True
#     else:
#         return False
#
#
# while jianPanShuRu != '':
#     if jiancha(jianPanShuRu):
#         shuLie.append(int(jianPanShuRu))
#         jianPanShuRu = input("请输入数字: ")
#     else:
#         jianPanShuRu = input("请重新输入数字: ")
#
# print("数列最大值: %d, 数列最小值: %d" % (max(shuLie), min(shuLie)))

# 作业3.16.2
# shuRuJuZi = input("请输入字符串: ")
# fuZhiJuZi = shuRuJuZi
# i = 0
# geShu = []
# neiRong = []
#
# while len(shuRuJuZi) != 0:
#     geShu.append(shuRuJuZi.count(shuRuJuZi[0]))
#     neiRong.append(shuRuJuZi[0])
#     shuRuJuZi = shuRuJuZi.translate({ord(shuRuJuZi[0]): None})
#
# print('字符串"%s"中:' % fuZhiJuZi)
# i = 0
# while i < len(geShu):
#     print('%c:%d' % (neiRong[i], geShu[i]), end=" ")
#     i += 1

# 作业3.16.3
# luJing = []
# print("请输入路径(按回车结束输入):", end=" ")
# shuRu = input()
# while shuRu != '':
#     luJing.append(shuRu)
#     print("请输入路径:", end=" ")
#     shuRu = input()
#
# i = 0
# print("路径为:", end=" ")
# while i < len(luJing):
#     print('/', end='')
#     print(luJing[i], end='')
#     i += 1

# 作业3.16.4
# tuiChu = 0
# mingPian = {'name': 'test', 'number': '444444'}
# mingPianJiHe = [mingPian]
#
#
# # 查找函数 如果有，返回查询值；如果没有，返回空
# def cha(index, value):
#     if value in mingPianJiHe[index].values():
#         return mingPianJiHe[index]
#     return ''
#
#
# # 添加功能
# def tianjia():
#     xingming = input("请输入姓名: ")
#     haoma = input("请输入手机号: ")
#     # 检查手机号是否正确
#     while not haoma.isdigit():
#         haoma = input("请输入正确手机号！")
#     mingPian['name'] = xingming
#     mingPian['number'] = haoma
#
#     # 检查是否已经有重复名片存在 若有返回空
#     chaming = 0
#     while chaming < len(mingPianJiHe):
#         tjcham = cha(chaming, xingming)
#         if tjcham != '':
#             chahao = 0
#             while chahao < len(mingPianJiHe):
#                 tjchah = cha(chahao, haoma)
#                 if tjchah != '':
#                     return ''
#                 chahao += 1
#         chaming += 1
#     return mingPian
#
#
# # 删除功能
# def shanchu():
#     print("请选择:\n1. 按姓名删除\n2. 按手机号删除")
#     xuanze = input()
#     check = 0
#     while check != 1:
#         if xuanze == '1' or xuanze == '2':
#             check = 1
#             continue
#         print("请输入 1 或者 2 ！")
#         xuanze = input()
#     changdu = len(mingPianJiHe)
#     fanhui = shan(xuanze, changdu)
#     if fanhui == 'wancheng':
#         return True
#     return False
#
#
# # 删除函数
# def shan(i, j):
#     if i == '1':
#         xingming = input("请输入姓名: ")
#         check = 0
#         chazhao = 0
#         while chazhao < j:
#             chachu = cha(chazhao, xingming)
#             if chachu != '':
#                 mingPianJiHe.remove(chachu)
#                 check += 1
#                 chazhao -= 1
#                 j -= 1
#             chazhao += 1
#         if check != 0:
#             print("已删除%d条相关名片！" % check)
#             return 'wancheng'
#         print("未找到姓名与手机号！")
#         return ''
#     elif i == '2':
#         haoma = input("请输入手机号: ")
#         chazhao = 0
#         check = 0
#         while chazhao < j:
#             chachu = cha(chazhao, haoma)
#             if chachu != '':
#                 mingPianJiHe.remove(chachu)
#                 check += 1
#                 chazhao -= 1
#                 j -= 1
#             chazhao += 1
#         if check != 0:
#             print("已删除%d条相关名片！" % check)
#             return 'wancheng'
#         print("未找到手机号与姓名！")
#         return ''
#     return ''
#
#
# # 查询功能
# def chaxun(i):
#     if i == '1':
#         xingming = input("请输入姓名: ")
#         check = 0
#         chazhao = 0
#         while chazhao < len(mingPianJiHe):
#             chachu = cha(chazhao, xingming)
#             if chachu != '':
#                 print(chachu)
#                 check += 1
#             chazhao += 1
#         if check != 0:
#             return 'wancheng'
#         print("未找到姓名与手机号！")
#         return ''
#     elif i == '2':
#         check = 0
#         haoma = input("请输入手机号: ")
#         chazhao = 0
#         while chazhao < len(mingPianJiHe):
#             chachu = cha(chazhao, haoma)
#             if chachu != '':
#                 print(chachu)
#             chazhao += 1
#         if check != 0:
#             return 'wancheng'
#         print("未找到手机号与姓名！")
#         return ''
#     elif i == '3':
#         print("查询所有信息: ")
#         print(mingPianJiHe)
#         return True
#     return ''
#
#
# # 修改功能
# def xiugai():
#     check = 0
#     while check == 0:
#         print("请选择需要修改到名片: ")
#         i = 0
#         while i < len(mingPianJiHe):
#             print("%d" % (i+1), end=' ')
#             print(mingPianJiHe[i])
#             i += 1
#         xuanze = input()
#         if xuanze.isdigit():
#             gai = int(xuanze)
#             if 0 < gai <= i:
#                 print("请选择修改的信息: \n1. 姓名\n2. 手机号\n3. 所有")
#                 check += 1
#             else:
#                 print("请输入范围内数字！")
#         else:
#             print("请输入正确数字！")
#     xunhuan = 1
#     while xunhuan != 0:
#         xiugaixuanze = input()
#         match xiugaixuanze:
#             case '1':
#                 gai -= 1
#                 xiuGaiMingPian = mingPianJiHe[gai]
#                 xiuGaiMingPian['name'] = input("请输入新的姓名: ")
#                 print("修改成功！")
#                 xunhuan = 1
#             case '2':
#                 gai -= 1
#                 xiuGaiMingPian = mingPianJiHe[gai]
#                 xiuGaiHaoMa = input("请输入新的号码: ")
#                 haomajiancha = 0
#                 while haomajiancha != 1:
#                     if xiuGaiHaoMa.isdigit():
#                         xiuGaiMingPian['number'] = xiuGaiHaoMa
#                         haomajiancha = 1
#                     else:
#                         xiuGaiHaoMa = input("请输入正确手机号: ")
#                 xunhuan = 1
#             case '3':
#                 gai -= 1
#                 xiuGaiMingPian = mingPianJiHe[gai]
#                 xiuGaiMingPian['name'] = input("请输入新的姓名: ")
#                 xiuGaiMingPian = mingPianJiHe[gai]
#                 xiuGaiHaoMa = input("请输入新的号码: ")
#                 haomajiancha = 0
#                 while haomajiancha != 1:
#                     if xiuGaiHaoMa.isdigit():
#                         xiuGaiMingPian['number'] = xiuGaiHaoMa
#                         haomajiancha = 1
#                     else:
#                         xiuGaiHaoMa = input("请输入正确手机号: ")
#                 xunhuan = 1
#             case _:
#                 print("请输入 1 - 3。")
#     return
#
#
# # 主程序
# while tuiChu != 1:
#    print("需要完成的基本功能:\n"
#           "1. 添加名片\n2. 删除名片\n3. 修改名片\n4. 查询名片"
#           "\n5. 退出系统")
#     xuanZe = input()
#     if len(xuanZe) != 1:
#         print("请输入单个字符！")
#         xuanZe = ''
#         continue
#     elif xuanZe == '1':
#         print("已选添加名片！")
#         mingPian = {'name': '', 'number': ''}
#         xinzeng = tianjia()
#         if xinzeng != '':
#             mingPianJiHe.append(xinzeng)
#             print("成功添加名片!")
#         else:
#             print("已存储该名片，不予添加！")
#     elif xuanZe == '2':
#         print("已选删除名片！")
#         if shanchu():
#             print("删除成功！")
#         else:
#             print("删除失败！")
#     elif xuanZe == '3':
#         print("已选修改名片！")
#         xiugai()
#         print("已经完成修改！")
#     elif xuanZe == '4':
#         print("已选查询名片！")
#         chakan = input("请选择如何查询:\n1. 按姓名查询\n2. 按手机号查询\n3. 查询所有\n")
#         fanHui = chaxun(chakan)
#         if fanHui != '' and fanHui is not True:
#             print("查询到以上信息: ")
#     elif xuanZe == '5':
#         print("已选退出系统！")
#         tuiChu = 1
#     else:
#         print("请输入数字1-5！")
