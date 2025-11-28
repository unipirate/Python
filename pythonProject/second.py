# -*- coding:utf-8 -*-
# 练习2.1
# changDu = input("请输入刀子长度： ")
# if str.isdigit(changDu):
#     if int(changDu) <= 10:
#         print("允许上火车")
#     else:
#         print("禁止上火车")
# else:
#     print("请输入数字:")

# 练习2.3
# yuE = input("请输入公交卡当前余额：")
# kongWei = input("请输入空座数量：")
# if str.isdigit(yuE) and str.isdigit(kongWei):
#     if int(kongWei) >= 0:
#         if int(yuE) >= 2 and int(kongWei) > 0:
#             print("请上车并请坐。")
#         elif int(yuE) >= 2 and int(kongWei) == 0:
#             print("请上车站立。")
#         else:
#             print("公交卡余额不足，无法上车。")
#     else:
#         print("空位必须大于0")
# else:
#     print("公交价格与空座必须是数字或大于0。")

# 练习2.12.1
# user = 'ffdd'
# passwprd = '3434'
# yongHuMing = input("请输入用户名： ")
# miMa = input("请输入密码： ")
# if yongHuMing == user:
#     if miMa == passwprd:
#         print("登陆成功\n亲爱的" + yongHuMing +", 欢迎登陆 爱学习管理系统")
#     else:
#         print("密码错误")
# else:
#     print("没有该用户")

# 练习2.12.2
# i = 0
# j = 0
# while j <= 4:
#     print((j+1)*"*")
#     j +=1
#     i +=1
# while j > 0 and i <= 8:
#     print((j-1)*"*")
#     i += 1
#     j -= 1

# 练习2.12.3
# tianShu = 2
# danCi = 5
# baZhe = 0.8
# wuZhe = 0.5
# zongTianShu = 20
# zongXiaoFei = 0
# while zongTianShu > 0:
#     tianShu -= 1
#     if tianShu == 0:
#         zongTianShu -= 1
#         tianShu = 2
#     if zongXiaoFei < 100:
#         zongXiaoFei += danCi
#     elif 100 <= zongXiaoFei < 150:
#         zongXiaoFei += danCi*baZhe
#     elif 150 <= zongXiaoFei <= 400:
#         zongXiaoFei += danCi*wuZhe
#     else:
#         zongXiaoFei += danCi
# print("小明20天总消费：%0.2f" %zongXiaoFei)