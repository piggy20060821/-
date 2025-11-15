#这是一个，根据本人大学期间所思考的创业项目，进行的调察，所做出的数据分析
#经过计算，证明其要实现扩张，毛利率过高，市场难以接受,付费意愿低，天使投资表示前景暗淡而放弃
import pandas as pd
import numpy as np
lp = pd.read_excel("/Users/suxinping/Desktop/task.xlsx")
print(lp.shape)
#重新命名
lp = lp.rename(columns={"您的年龄是?":"age",
                        "您每周的下厨次数大约是？":"cooktime",
                        "对于一款“提供5步做法，几步即可完成烹饪、低脂肪含量且味美新鲜的食物”，您愿意支付的价格范围是？":"price",
                        "您在减脂时期，更倾向于以下哪种方式？":"whichway",
                        "对于一款“几步即可完成烹饪、低脂肪含量且味道美味”的减脂餐方式，您是否愿意尝试，或在之后做减脂餐时更多使用这种方式？，还是说您更倾向于轻食和低脂外卖":"tend",
                        "您的性别：":"sex",
                        "您的健身频率：":"times",
                        "您的健身目标（可多选）：":"goal",
                        "您健身期间的饮食是否有明确规划（如控制热量/蛋白质/碳水）：":"doyouhaveaplan",
                        "您平时制作健身餐时，最困扰的问题是（可多选）：":"plablem",
                        "您采购健身餐食材的主要渠道（可多选）：":"waygetfood",
                        "您平均每周为制作健身餐花费的采购时间：":"averagetime",
                        "您是否有过“想做某道健身菜，但因缺少部分配料而放弃”的经历：":"damn_experience",
                        "对于“查看菜谱后，一键购买该菜品全部配料并送货上门”的功能，您的接受度：":"doyouuse",
                        "您是否需要菜谱标注详细营养信息（如热量/蛋白质/碳水/脂肪含量）：":"function_needed",
                        "若使用该APP的配料配送服务，您能接受的配送费范围：":"payfordiliver",
                        "2. 您是否愿意为“精准配料包”（按菜谱分量搭配好的食材）支付略高于单独采购的价格：":"payfood",
                        "本题检测是否认真作答，请输入：“你好” （仅输入引号内的内容）":"test",
                        "您希望APP提供哪些额外服务（可多选）：":"additionalact",
                        "您使用该APP的频率可能是：":"timeyouuse",
                        "哪些因素会影响您是否使用这款APP（可多选）：":"function_on_use",
                        "对于这款“健身菜谱+配料配送”APP，您还有哪些期待或建议？":"suggestion",
                        '省份':"place",
                        

                        })
print(lp.columns)
#检查是否有任何人重复作答
id_count = lp["用户ID"].value_counts()
repeatid = id_count[id_count > 1]
print(id_count)
#可以发现没有重复作答
#看看平均作答时长
lp = lp.drop(0)
print(lp.head())
lp['开始时间'] = pd.to_datetime(lp['开始时间'])
lp['结束时间'] = pd.to_datetime(lp['结束时间'])
lp['时间差'] = lp['结束时间'] - lp['开始时间']
lp['时间差_秒'] = lp['时间差'].dt.total_seconds()
print(lp["时间差_秒"].mean())
#我们发现是225.7375
#删除没有用的东西
lp = lp.drop(['作答ID','用户ID','开始时间','结束时间','作答总时长(秒)','作答渠道'
              ,'发布ID','问卷发布名称','IP','经度','纬度','城市','设备类型'
              ,'操作系统类型','浏览器类型','屏幕分辨率','若有一款APP，点开健身菜就能查看详细做法（含步骤/用量/营养配比），您的使用意愿：'],axis=1)
print(lp)
print(lp.columns)
#我觉得比平均值低是没认真，我们把比平均值低的时间行给删了
averagetime = 225.73
lp = lp[lp["时间差_秒"] >= averagetime * 0.9]
print(len(lp))
#把这个东西变成新的文件
# 保存为新的 Excel 文件
lp.to_excel("/Users/suxinping/Desktop/处理后的问卷数据.xlsx", index=False)