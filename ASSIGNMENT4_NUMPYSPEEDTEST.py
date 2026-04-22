import time 
import numpy as np 
size=1000000
list1=list(range(size))
list2=list(range(size))
start=time.time()
result=[x+y for x,y in zip(list1,list2)]
print("python: ",time.time()-start)
a=np.arange(size)
b=np.arange(size)
start=time.time()
c=a+b
print('numpy: ',time.time()-start)
#output 1
#python:  0.12858867645263672
#numpy:  0.005225419998168945
#output 2 
#python:  0.12617230415344238
#numpy:  0.0036869049072265625
# output 3 
#python:  0.115020751953125
#numpy:  0.0037238597869873047