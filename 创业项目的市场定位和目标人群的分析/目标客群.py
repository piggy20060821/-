import numpy as np
import pandas as pd
ld = pd.read_excel("/Users/suxinping/Desktop/处理后的问卷数据.xlsx")
#用户画像,我们看看年龄
agecount = ld["您的年龄是？"].value_counts()
print(agecount)
print(len(ld))
allpeople = len(ld)
for i in agecount:
    answer = (i / allpeople) * 100
    print(answer)
#可以看到26-35岁，19-25岁的人几乎是绝对主力军，达到了63%
#我们看看男女的运动差异，男女的运动频次的差异
malecout = ld[ld["sex"] == "- A. 男"]["times"].value_counts()
malenumber = len(ld["sex"]=="- A. 男")
print(malecout)
for i in malecout:
    maleanswer = (i / malenumber) * 100
    print(maleanswer)
#可以看到懒人这一块 基本上3-4 1-2都不运动
femalecout = ld[ld["sex"] == "- B. 女"]["times"].value_counts()
femalenumber = len(ld["sex"]=="- B. 女")
print(femalecout)
for i in femalecout:
    femaleanswer = (i / femalenumber) * 100
    print(femaleanswer)
#女人这都是1-2次或者5-6次
#因为女人是26 男的15，所以说目标客户群体女人，看看他们健身目的是什么
goalforgym = ld['goal'].value_counts()
print(goalforgym)
#基本上是维持健康和塑性，少量的减脂，接下来让我们看看他们怎么下厨的
cooktime = ld['timeyouuse'].value_counts()
print(cooktime)
#达到了3-5次是21，每天是12个人，我们的市场还是很大的
#因此目标客群就是 年轻女性，主要是为了塑形和健康的，每周做菜，而且基本上已经工作了，因此为了便宜做菜的女人
