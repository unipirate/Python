import sys
# # 作业4.18.1
# def chengfa(i: int):
#     if i >= 1:
#         chengfa(i-1)
#         print("第{}行: ".format(i), end='\t')
#         for j in range(1, i+1):
#             print("{}*{}={}".format(j, i, i*j), end="\t")
#             print()
#     return
#
#
# check = 0
#
#
# while check == 0:
#     shuru = input("请输入 1 - 9 任意数字: ")
#     if shuru.isdigit():
#         if len(shuru) == 1:
#             chengfa(int(shuru))
#             check = 1
#             continue
#     print("请正确输入 1 - 9 数字!")


# # 作业4.18.2
# suShuLieBiao = []
# kaiShi = 1
# yuShuJi = []
#
# def cxss(start: int, end: int): # 查询素数
#     while start <= end:
#         start += 1
#         tjysj(kaiShi, start-1)
#         if 0 < len(globals()['yuShuJi']) < 3:
#             suShuLieBiao.append(start-1)
#     return
#
# def tjysj(yinshu: int, yuanshu: int): # 添加余数集
#     neiYuShuJi = []
#     while yinshu <= yuanshu:
#         if yuanshu % yinshu == 0:
#             neiYuShuJi.append(yinshu)
#         yinshu += 1
#     globals()['yuShuJi'] = neiYuShuJi
#     return
#
# check1 = 0
# check2 = 0
# qiShi = 0
# jieShu = 0
# while check1 != 1:
#     print("请输入起始范围: ")
#     qiShi = input()
#     if qiShi.isdigit():
#         check1 = 1
#     else:
#         print("请输入数字！")
# while check2 != 1:
#     print("请输入结束范围: ")
#     jeiShu = input()
#     if jeiShu.isdigit():
#         check2 = 1
#     else:
#         print("请输入数字!")
# if qiShi == 0:
#     qiShi += 1
# cxss(int(qiShi), int(jeiShu))
# huanHang = 0
# for i in suShuLieBiao:
#     if huanHang == 5:
#         print()
#         huanHang = 0
#     print(i, end=' ')
#     huanHang += 1

# # 作业 4.18.3
# checked = 0
# def checkrunnian(number: int):
#     if 99 < number < 400:
#         if number % 4 == 0 and number % 100 != 0:
#             globals()['checked'] = 1
#             return
#     elif number >= 0:
#         if number % 4 == 0:
#             globals()['checked'] = 1
#             return
#     elif number % 400 == 0:
#             globals()['checked'] = 1
#             return
#     elif number % 4 == 0 and number % 100 != 0:
#         globals()['checked'] = 1
#         return
#     return
#
#
# print("请输入年份: ")
# shuRuNian = input()
# while not shuRuNian.isdigit():
#     print("请输入正确年份！")
#     shuRuNian = input()
# checking = int(shuRuNian)
# checkrunnian(checking)
# if checked == 1:
#     print("这是闰年！")
# else:
#     print("这不是闰年！")

# # 作业 4.18.4
# sanShiTian = [4, 6, 9, 11]
# sanShiYiTian = [1, 3, 5, 7, 8, 10, 12]
# def checkrunnian(number: int):
#     if 99 < number < 400:
#         if number % 4 == 0 and number % 100 != 0:
#             return True
#     elif number >= 0:
#         if number % 4 == 0:
#             return True
#     elif number % 400 == 0:
#         return True
#     elif number % 4 == 0 and number % 100 != 0:
#         return True
#     return False
#
#
# def checkday(year: int, month: int, day: int):
#     if day <= 0:
#         return False
#     if month in sanShiYiTian:
#         if day > 31:
#             print("请输入正确日期！")
#             return False
#     if month in sanShiTian:
#         if day > 30:
#             print("请输入正确日期！")
#             return False
#     if month == 2:
#         if checkrunnian(year):
#             if day > 29:
#                 print("请输入正确日期！")
#                 return False
#         else:
#             if day > 28:
#                 print("请输入正确日期！")
#                 return False
#     return True
#
#
# def shurujiancha(nianyueri: str):
#     if not nianyueri.isdigit():
#         return False
#     if len(nianyueri) != 8:
#         return False
#     year = int(nianyueri[:4])
#     month = int(nianyueri[4:6])
#     day = int(nianyueri[6:])
#     if month <= 0 or month > 12:
#         print("请输入正确月份！")
#         return False
#     if checkday(year, month, day):
#         return [year, month, day]
#     return True
#
#
# shuRu = input(" 请输入年月日(格式: YYYYMMDD): ")
# while not shurujiancha(shuRu):
#     shuRu = input("请输入正确年月日格式！YYYYMMDD:")
#
# jieGuo = shurujiancha(shuRu)
#
# if len(jieGuo) == 3:
#     shuChu = (jieGuo[1] - 1) * 30
#     shuChu += jieGuo[2]
#     if jieGuo[1] in sanShiYiTian and jieGuo[1] != 1:
#         shuChu += int(sanShiYiTian.index(jieGuo[1]))
#     if checkrunnian(jieGuo[0]) and jieGuo[0] != 1:
#         shuChu -= 1
#     elif jieGuo[1] != 1:
#         shuChu -= 2
#     print("这一天是 %d 年的第 %d 天！" % (jieGuo[0], shuChu))

# # 作业 4.18.5
# testXueSheng = {"name": "Test", "id": "0000", "age": "11"}
# xueShengXinXiJi = [testXueSheng]
#
# def chaxunshuru(value):
#     for i in range(len(xueShengXinXiJi)):
#         if value in xueShengXinXiJi[i].values():
#             return xueShengXinXiJi[i]
#     return False
#
# def tianjia():
#     tjid = input("请输入添加学生的学号：")
#     while chaxunshuru(tjid) is not False:
#         tjid = input("学号已经存在! 请重新输入: ")
#
#     tjname = input("请输入添加学生的姓名：")
#     tjage = input("请输入添加学生的年龄：")
#
#     xuesheng = {"name": tjname, "id": tjid, "age": tjage}
#     xueShengXinXiJi.append(xuesheng)
#
#     print("添加成功！")
#     return
#
# def xiugai():
#     xgid = input("请输入需要修改的学生ID：")
#     xgxuesheng = chaxunshuru(xgid)
#     while not xgxuesheng:
#         xgid = input("没有查询到ID！请重新输入ID：")
#         xgxuesheng = chaxunshuru(xgid)
#
#     while True:
#         xgchoice = input("请选择修改内容: \n"
#                     "1. 修改姓名\n2. 修改学号\n3. 修改年龄\n4. 修改全部")
#         match xgchoice:
#             case '1':
#                 xgname = input("请输入修改的姓名: ")
#                 xgxuesheng['name'] = xgname
#                 break
#             case '2':
#                 xgid = input("请输入修改的学号: ")
#                 while chaxunshuru(xgid) is not False:
#                     xgid = input("学号已经存在! 请重新输入: ")
#                 xgxuesheng['id'] = xgid
#                 break
#             case '3':
#                 xgage = input("请输入修改的年龄: ")
#                 xgxuesheng['age'] = xgage
#                 break
#             case '4':
#                 xgid = input("请输入修改的学号: ")
#                 while chaxunshuru(xgid) is not False:
#                     xgid = input("学号已经存在! 请重新输入: ")
#                 xgname = input("请输入修改的姓名: ")
#                 xgage = input("请输入修改的年龄")
#                 xgxuesheng['id'] = xgid
#                 xgxuesheng['name'] = xgname
#                 xgxuesheng['age'] = xgage
#                 break
#             case _:
#                 print("请选择正确选项！")
#
# def shanchu():
#     if len(xueShengXinXiJi) == 0:
#         print("没有学生信息可以删除！")
#         return
#     while True:
#         scchoice = input("按什么类型删除？\n"
#                          "1. 姓名\n2. 学号\n")
#         match scchoice:
#             case '1':
#                 while True:
#                     scname = input("请输入删除的姓名: ")
#                     scxuesheng = chaxunshuru(scname)
#                     while scxuesheng is False:
#                         print("找不到该学生")
#                         break
#                     xueShengXinXiJi.remove(scxuesheng)
#                     return
#             case '2':
#                 while True:
#                     scid = input("请输入删除的学号：")
#                     scxuesheng = chaxunshuru(scid)
#                     while scxuesheng is False:
#                         print("找到不到该学生")
#                         break
#                     xueShengXinXiJi.remove(scxuesheng)
#                     return
#             case _:
#                 print("请输入正确选项！！")
#
#
# def chaxun():
#     print(xueShengXinXiJi)
#     return
#
# def tuichu():
#     sys.exit()
#
# print("欢迎使用学生管理系统！")
# while True:
#     print("请选择以下内容:\n"
#         "1. 添加学生\n2. 删除学生\n3. 修改学生\n4. 查询学生"
#         "\n5. 退出系统")
#
#     xuanZe = input()
#
#     match xuanZe:
#         case '1':
#             tianjia()
#         case '2':
#             shanchu()
#         case '3':
#             xiugai()
#         case '4':
#             chaxun()
#         case '5':
#             tuichu()
#         case _:
#             print("请输入正确选择！")
