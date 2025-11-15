import numpy as np
import pandas as pd
ld = pd.read_excel("/Users/suxinping/Desktop/处理后的问卷数据.xlsx")
#看看关联性，健身频率和愿意使用的关联性
#下厨频率和配料使用的关联性
#健身目标是否影响需求
ld['times'] = ld['times'].str.replace('- A. 每周1-2次','1.5')
ld['times'] = ld['times'].str.replace('- B. 每周3-4次','3.5')
ld['times'] = ld['times'].str.replace('- C. 每周5-6次','5.5')
ld['times'] = ld['times'].str.replace('- D. 几乎每天','7')
ld['times'] = ld['times'].astype(float).astype(int)
ld['doyouuse'] = ld['doyouuse'].str.replace('- A. 非常接受','1')
ld['doyouuse'] = ld['doyouuse'].str.replace('- B. 接受','2')
ld['doyouuse'] = ld['doyouuse'].str.replace('- C. 不确定','3')
ld['doyouuse'] = ld['doyouuse'].astype(float).astype(int)
ld['cooktime'] = ld['cooktime'].str.replace('◦ B. 1-2次','1.5')
ld['cooktime'] = ld['cooktime'].str.replace('◦ C. 3-4次','3.5')
ld['cooktime'] = ld['cooktime'].str.replace('◦ E. 7次及以上（几乎每天都下厨）','7')
ld['cooktime'] = ld['cooktime'].str.replace('◦ D. 5-6次','5.5')
ld['cooktime'] = ld['cooktime'].astype(float).astype(int)
ld['damn_experience'] = ld['damn_experience'].str.replace('- B. 偶尔','1')
ld['damn_experience'] = ld['damn_experience'].str.replace('- A. 经常','2')
ld['damn_experience'] = ld['damn_experience'].str.replace('- C. 很少','0')
ld['damn_experience'] = ld['damn_experience'].astype(float).astype(int)
ld['goal'] = ld['goal'].str.replace('- D. 维持健康','1')
ld['goal'] = ld['goal'].str.replace('- E. 提升运动表现','0')
ld['goal'] = ld['goal'].str.replace('- C. 塑形','2')
ld['goal'] = ld['goal'].str.replace('- B. 减脂','3')
ld['goal'] = ld['goal'].str.replace('- A. 增肌','4')
ld['goal'] = ld['goal'].astype(float).astype(int)
ld['function_needed'] = ld['function_needed'].str.replace('- A. 必须有','2')
ld['function_needed'] = ld['function_needed'].str.replace('- B. 有最好','1')
ld['function_needed'] = ld['function_needed'].str.replace('- C. 无所谓','0')
ld['function_needed'] = ld['function_needed'].astype(float).astype(int)
#所有数据都量化完成了，我们看看关联
print(ld["times"].corr(ld["doyouuse"]))
print(ld["cooktime"].corr(ld["damn_experience"]))
print(ld["goal"].corr(ld["function_needed"]))
#-0.2 0.12 0.06
#看来关联不大