import numpy as np
import pandas as pd
ld = pd.read_excel("/Users/suxinping/Desktop/处理后的问卷数据.xlsx")
#我要看看地域区别，主要目的是为了确定市场，就如同你不可能在城市开农机
#统计用户数量的省份，最多的几个
number = ld['place'].value_counts()
print(number)
#广东山东黑龙江，剩下的主要是山河四省
#我看看人们平均的健身频率
ld['times'] = ld['times'].str.replace('- A. 每周1-2次','1.5')
ld['times'] = ld['times'].str.replace('- B. 每周3-4次','3.5')
ld['times'] = ld['times'].str.replace('- C. 每周5-6次','5.5')
ld['times'] = ld['times'].str.replace('- D. 几乎每天','7')
ld['times'] = ld['times'].astype(float)
print(ld['times'].mean())
#3次基本上 我们看看广东人得健身频率吧
gdwork = ld[ld['place'] == '广东省']['times'].dropna().mean()
print(gdwork)#广东人评均4.6次
hljwork = ld[ld['place'] == '黑龙江省']['times'].dropna().mean()
print(hljwork)#评均4次
#我们看看运动多的这几个省，经济发达的省份平均怎么采购的
food = ld[ld['place'] == '广东省']['waygetfood'].value_counts()
print(food)
#线下超市5，美团3，看看总体吧
print(ld['waygetfood'].value_counts()) 
#我要对经济的省份和采购方式进行建模，看看经济发达和采购方式的是否线上有没有线形关系
ld['place'] = ld['place'].str.replace('宁夏回族自治区','0')
ld['place'] = ld['place'].str.replace('海南省','1')
ld['place'] = ld['place'].str.replace('新疆维吾尔自治区','2')
ld['place'] = ld['place'].str.replace('内蒙古自治区','3')
ld['place'] = ld['place'].str.replace('甘肃省','4')
ld['place'] = ld['place'].str.replace('吉林省','5')
ld['place'] = ld['place'].str.replace('黑龙江省','6')
ld['place'] = ld['place'].str.replace('山西省','7')
ld['place'] = ld['place'].str.replace('广西壮族自治区','8')
ld['place'] = ld['place'].str.replace('云南省','9')
ld['place'] = ld['place'].str.replace('辽宁省','10')
ld['place'] = ld['place'].str.replace('江西省','11')
ld['place'] = ld['place'].str.replace('陕西省','12')
ld['place'] = ld['place'].str.replace('河北省','13')
ld['place'] = ld['place'].str.replace('北京市','14')
ld['place'] = ld['place'].str.replace('安徽省','15')
ld['place'] = ld['place'].str.replace('湖南省','16')
ld['place'] = ld['place'].str.replace('福建省','17')
ld['place'] = ld['place'].str.replace('河南省','18')
ld['place'] = ld['place'].str.replace('四川省','19')
ld['place'] = ld['place'].str.replace('山东省','20')
ld['place'] = ld['place'].str.replace('江苏省','21')
ld['place'] = ld['place'].str.replace('广东省','22')
ld['waygetfood'] = ld['waygetfood'].str.replace('- A. 线下超市','1')
ld['waygetfood'] = ld['waygetfood'].str.replace('- B. 生鲜电商（美团优选/多多买菜等）','3')
ld['waygetfood'] = ld['waygetfood'].str.replace('- E. 直接点外卖','4')
ld['waygetfood'] = ld['waygetfood'].str.replace('- D. 菜市场','0')
ld['waygetfood'] = ld['waygetfood'].str.replace('- C. 专门的健身食材店','2')
print(ld["place"].corr(ld["waygetfood"]))
#0.11说真的没有什么关系