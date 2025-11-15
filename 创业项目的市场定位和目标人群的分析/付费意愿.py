import pandas as pd
import numpy as np
ld = pd.read_excel('/Users/suxinping/Desktop/处理后的问卷数据.xlsx')
print(ld.head())
#分析我们的消费意愿
logicalprice =ld['price'].value_counts()
print(logicalprice)
#看看平均价格吧，这样才有意义
ld['price'] = ld['price'].str.replace('◦ C. 21-35元','28')
ld['price'] = ld['price'].str.replace('◦ B. 11-20元','15')
ld['price'] = ld['price'].str.replace('◦ D. 36-50元','43')
ld['price'] = ld['price'].str.replace('◦ A. 10元及以下','5')
ld['price'] = ld['price'].str.replace('◦ E. 51元及以上','50')
ld['price'] = ld['price'].astype(float).astype(int)
print(ld['price'].mean())
#发现是24.4元，看看愿意付钱的人的比例
payman = ld['payfood'].value_counts()
print(payman)
#26人愿意，13人认为看差价，2人不愿意，付费意愿还不错，不过实践要打对半
paydiliver = ld['payfordiliver'].value_counts()
print(paydiliver)
#19人是1-5元 14人是不要配送，7人是6-10元，大多数人想要免配送或者少配送，可能需要看情况而定
#我想看看愿意付费的人的性别，城市，健身次数和目的，因为21元以上可以是健康运营，让我们看看
tsd = ld[ld['price'] == 43]['place'].value_counts()
tsxb = ld[ld['price'] == 43 ]['sex'].value_counts()
tsmb = ld[ld['price'] == 43 ]['goal'].value_counts()
tscs =ld[ld['price'] == 43 ]['times'].value_counts()
print(tsd)
print(tsxb)
print(tscs)
print(tsmb)
#经济发达，男女平衡，多多健身，维持健康