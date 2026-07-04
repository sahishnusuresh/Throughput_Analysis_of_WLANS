import os
import glob
import pandas as pd
import math
import numpy as np
z=1
from decimal import *
import matplotlib.pyplot as plt


pred_path=r"C:\for_matlab\new_predictions_spyder\sce3a"
actual_path=r"C:\for_matlab\throughputs_spyder\sce3a"
f1=glob.glob(pred_path+"\*.csv")
f2=glob.glob(actual_path+"\*.csv")
sum2=0
sum3=0
sum4=0
sum5=0
sum6=0
sum7=0
sum8=0
sum9=0
res2=0
res3=0
res4=0
res5=0
res6=0
res7=0
res8=0
res9=0
for file in f1:
    for file1 in f2:
#     if((file.endswith(".csv")))& (file1.endswith(".csv")):
#         df=pd.DataFrame(file)
#         df1=pd.DataFrame(file1)
#         for(value,value1
        # f3=glob.glob.file
            if int(os.path.basename(file).split('_')[1].split('.')[0])+1 == int(os.path.basename(file1).split('_')[1].split('.')[0]):
                df=pd.read_csv(file) 
                df1=pd.read_csv(file1)
                # a1=np.loadtxt(file,delimiter=',')
                # a2=np.loadtxt(file1,delimiter=',')
                # df=df.transpose()
                df1=df1.transpose()
                n=len(df)
                n1=len(df1)
                # print(n,n1)
                l1=[]
                # a1=np.array(df)
                # a2=np.array(df1)
                
                # if z==1:
                #     print(df,df1)
                z=z+1
                for i in range(n):
                    y1=df.values[i][0]
                    y=df1.index[i]
                    
                    l1.append([y1,float(y[0:4]),])
                    
            
                    # y=Decimal(y)
                    # if(Decimal(y).is_zero()):
                    #     l1.append(Decimal(0))
                    # else:
                    #     calc=(Decimal(y)-abs(Decimal(y1)))/Decimal(y)

                    #     l1.append(calc)
                    # print(sum(l1))
                # print(file,file1)
                #print(df,df1)
                # print(sum(l1))
                # print(a1,a2)
                #print(l1)
                l2=[]
                for i in range(len(l1)):
                     calc=abs(l1[i][1]-l1[i][0])/abs(l1[i][1])
                     if calc==-np.inf or calc==np.inf:
                        calc=0
                        l2.append(calc)
                     else:
                        l2.append(calc)
                #print(l2)
                l3=[]
                sum1=0.0
                for i in range(len(l2)):
                    sum1=sum1+abs(l2[i])
                div=float(sum1)/float(len(l2))
                res2=res2+sum1
                sum2=sum2+div
                l3.append(div)
                #print(l3)

pred_path=r"C:\for_matlab\new_predictions_spyder\sce3b"
actual_path=r"C:\for_matlab\throughputs_spyder\sce3b"
f1=glob.glob(pred_path+"\*.csv")
f2=glob.glob(actual_path+"\*.csv")

for file in f1:
    for file1 in f2:
#     if((file.endswith(".csv")))& (file1.endswith(".csv")):
#         df=pd.DataFrame(file)
#         df1=pd.DataFrame(file1)
#         for(value,value1
        # f3=glob.glob.file
            if int(os.path.basename(file).split('_')[1].split('.')[0])+1 == int(os.path.basename(file1).split('_')[1].split('.')[0]):
                df=pd.read_csv(file) 
                df1=pd.read_csv(file1)
                # a1=np.loadtxt(file,delimiter=',')
                # a2=np.loadtxt(file1,delimiter=',')
                # df=df.transpose()
                df1=df1.transpose()
                n=len(df)
                n1=len(df1)
                # print(n,n1)
                l1=[]
                # a1=np.array(df)
                # a2=np.array(df1)
                
                # if z==1:
                #     print(df,df1)
                z=z+1
                for i in range(n):
                    y1=df.values[i][0]
                    y=df1.index[i]
                    
                    l1.append([y1,float(y[0:4]),])
                    
            
                    # y=Decimal(y)
                    # if(Decimal(y).is_zero()):
                    #     l1.append(Decimal(0))
                    # else:
                    #     calc=(Decimal(y)-abs(Decimal(y1)))/Decimal(y)

                    #     l1.append(calc)
                    # print(sum(l1))
                # print(file,file1)
                #print(df,df1)
                # print(sum(l1))
                # print(a1,a2)
                #print(l1)
                l2=[]
                for i in range(len(l1)):
                     calc=abs(l1[i][1]-l1[i][0])/abs(l1[i][1])
                     if calc==-np.inf or calc==np.inf:
                        calc=0
                        l2.append(calc)
                     else:
                        l2.append(calc)
                #print(l2)
                l3=[]
                sum1=0.0
                for i in range(len(l2)):
                    sum1=sum1+abs(l2[i])
                div=float(sum1)/float(len(l2))
                res3=res3+sum1
                sum3=sum3+div
                l3.append(div)
                #print(l3)
                
               
# print(sum2/50)    
pred_path=r"C:\for_matlab\new_predictions_spyder\sce3c"
actual_path=r"C:\for_matlab\throughputs_spyder\sce3c"
f1=glob.glob(pred_path+"\*.csv")
f2=glob.glob(actual_path+"\*.csv")
#sum2=0
for file in f1:
    for file1 in f2:
#     if((file.endswith(".csv")))& (file1.endswith(".csv")):
#         df=pd.DataFrame(file)
#         df1=pd.DataFrame(file1)
#         for(value,value1
        # f3=glob.glob.file
            if int(os.path.basename(file).split('_')[1].split('.')[0])+1 == int(os.path.basename(file1).split('_')[1].split('.')[0]):
                df=pd.read_csv(file) 
                df1=pd.read_csv(file1)
                # a1=np.loadtxt(file,delimiter=',')
                # a2=np.loadtxt(file1,delimiter=',')
                # df=df.transpose()
                df1=df1.transpose()
                n=len(df)
                n1=len(df1)
                # print(n,n1)
                l1=[]
                # a1=np.array(df)
                # a2=np.array(df1)
                
                # if z==1:
                #     print(df,df1)
                z=z+1
                for i in range(n):
                    y1=df.values[i][0]
                    y=df1.index[i]
                    
                    l1.append([y1,float(y[0:4]),])
                    
            
                    # y=Decimal(y)
                    # if(Decimal(y).is_zero()):
                    #     l1.append(Decimal(0))
                    # else:
                    #     calc=(Decimal(y)-abs(Decimal(y1)))/Decimal(y)

                    #     l1.append(calc)
                    # print(sum(l1))
                # print(file,file1)
                #print(df,df1)
                # print(sum(l1))
                # print(a1,a2)
                #print(l1)
                l2=[]
                for i in range(len(l1)):
                     calc=abs(l1[i][1]-l1[i][0])/abs(l1[i][1])
                     if calc==-np.inf or calc==np.inf:
                        calc=0
                        l2.append(calc)
                     else:
                        l2.append(calc)
                #print(l2)
                l3=[]
                sum1=0.0
                for i in range(len(l2)):
                    sum1=sum1+abs(l2[i])
                div=float(sum1)/float(len(l2))
                res4=res4+sum1
                sum4=sum4+div
                l3.append(div)
                #print(l3)
                
               
# print(sum3/50)
pred_path=r"C:\for_matlab\new_predictions_spyder\sce3d"
actual_path=r"C:\for_matlab\throughputs_spyder\sce3d"
f1=glob.glob(pred_path+"\*.csv")
f2=glob.glob(actual_path+"\*.csv")

for file in f1:
    for file1 in f2:
#     if((file.endswith(".csv")))& (file1.endswith(".csv")):
#         df=pd.DataFrame(file)
#         df1=pd.DataFrame(file1)
#         for(value,value1
        # f3=glob.glob.file
            if int(os.path.basename(file).split('_')[1].split('.')[0])+1 == int(os.path.basename(file1).split('_')[1].split('.')[0]):
                df=pd.read_csv(file) 
                df1=pd.read_csv(file1)
                # a1=np.loadtxt(file,delimiter=',')
                # a2=np.loadtxt(file1,delimiter=',')
                # df=df.transpose()
                df1=df1.transpose()
                n=len(df)
                n1=len(df1)
                # print(n,n1)
                l1=[]
                # a1=np.array(df)
                # a2=np.array(df1)
                
                # if z==1:
                #     print(df,df1)
                z=z+1
                for i in range(n):
                    y1=df.values[i][0]
                    y=df1.index[i]
                    
                    l1.append([y1,float(y[0:4]),])
                    
            
                    # y=Decimal(y)
                    # if(Decimal(y).is_zero()):
                    #     l1.append(Decimal(0))
                    # else:
                    #     calc=(Decimal(y)-abs(Decimal(y1)))/Decimal(y)

                    #     l1.append(calc)
                    # print(sum(l1))
                # print(file,file1)
                #print(df,df1)
                # print(sum(l1))
                # print(a1,a2)
                #print(l1)
                l2=[]
                for i in range(len(l1)):
                     calc=abs(l1[i][1]-l1[i][0])/abs(l1[i][1])
                     if calc==-np.inf or calc==np.inf:
                        calc=0
                        l2.append(calc)
                     else:
                        l2.append(calc)
                #print(l2)
                l3=[]
                sum1=0.0
                for i in range(len(l2)):
                    sum1=sum1+abs(l2[i])
                div=float(sum1)/float(len(l2))
                res5=res5+sum1
                sum5=sum5+div
                l3.append(div)
                #print(l3)
                
               
# print(sum4/50)
pred_path=r"C:\for_matlab\new_predictions_spyder\sce4a"
actual_path=r"C:\for_matlab\throughputs_spyder\sce4a"
f1=glob.glob(pred_path+"\*.csv")
f2=glob.glob(actual_path+"\*.csv")
# sum2=0
for file in f1:
    for file1 in f2:
#     if((file.endswith(".csv")))& (file1.endswith(".csv")):
#         df=pd.DataFrame(file)
#         df1=pd.DataFrame(file1)
#         for(value,value1
        # f3=glob.glob.file
            if int(os.path.basename(file).split('_')[1].split('.')[0])+1 == int(os.path.basename(file1).split('_')[1].split('.')[0]):
                df=pd.read_csv(file) 
                df1=pd.read_csv(file1)
                # a1=np.loadtxt(file,delimiter=',')
                # a2=np.loadtxt(file1,delimiter=',')
                # df=df.transpose()
                df1=df1.transpose()
                n=len(df)
                n1=len(df1)
                # print(n,n1)
                l1=[]
                # a1=np.array(df)
                # a2=np.array(df1)
                
                # if z==1:
                #     print(df,df1)
                z=z+1
                for i in range(n):
                    y1=df.values[i][0]
                    y=df1.index[i]
                    
                    l1.append([y1,float(y[0:4]),])
                    
            
                    # y=Decimal(y)
                    # if(Decimal(y).is_zero()):
                    #     l1.append(Decimal(0))
                    # else:
                    #     calc=(Decimal(y)-abs(Decimal(y1)))/Decimal(y)

                    #     l1.append(calc)
                    # print(sum(l1))
                # print(file,file1)
                #print(df,df1)
                # print(sum(l1))
                # print(a1,a2)
                #print(l1)
                l2=[]
                for i in range(len(l1)):
                     calc=abs(l1[i][1]-l1[i][0])/abs(l1[i][1])
                     if calc==-np.inf or calc==np.inf:
                        calc=0
                        l2.append(calc)
                     else:
                        l2.append(calc)
                #print(l2)
                l3=[]
                sum1=0.0
                for i in range(len(l2)):
                    sum1=sum1+abs(l2[i])
                div=float(sum1)/float(len(l2))
                res6=res6+sum1
                sum6=sum6+div
                l3.append(div)
                #print(l3)
                
               
# print(sum5/50)
pred_path=r"C:\for_matlab\new_predictions_spyder\sce4b"
actual_path=r"C:\for_matlab\throughputs_spyder\sce4b"
f1=glob.glob(pred_path+"\*.csv")
f2=glob.glob(actual_path+"\*.csv")
# sum2=0
for file in f1:
    for file1 in f2:
#     if((file.endswith(".csv")))& (file1.endswith(".csv")):
#         df=pd.DataFrame(file)
#         df1=pd.DataFrame(file1)
#         for(value,value1
        # f3=glob.glob.file
            if int(os.path.basename(file).split('_')[1].split('.')[0])+1 == int(os.path.basename(file1).split('_')[1].split('.')[0]):
                df=pd.read_csv(file) 
                df1=pd.read_csv(file1)
                # a1=np.loadtxt(file,delimiter=',')
                # a2=np.loadtxt(file1,delimiter=',')
                # df=df.transpose()
                df1=df1.transpose()
                n=len(df)
                n1=len(df1)
                # print(n,n1)
                l1=[]
                # a1=np.array(df)
                # a2=np.array(df1)
                
                # if z==1:
                #     print(df,df1)
                z=z+1
                for i in range(n):
                    y1=df.values[i][0]
                    y=df1.index[i]
                    
                    l1.append([y1,float(y[0:4]),])
                    
            
                    # y=Decimal(y)
                    # if(Decimal(y).is_zero()):
                    #     l1.append(Decimal(0))
                    # else:
                    #     calc=(Decimal(y)-abs(Decimal(y1)))/Decimal(y)

                    #     l1.append(calc)
                    # print(sum(l1))
                # print(file,file1)
                #print(df,df1)
                # print(sum(l1))
                # print(a1,a2)
                #print(l1)
                l2=[]
                for i in range(len(l1)):
                     calc=abs(l1[i][1]-l1[i][0])/abs(l1[i][1])
                     if calc==-np.inf or calc==np.inf:
                        calc=0
                        l2.append(calc)
                     else:
                        l2.append(calc)
                #print(l2)
                l3=[]
                sum1=0.0
                for i in range(len(l2)):
                    sum1=sum1+abs(l2[i])
                div=float(sum1)/float(len(l2))
                res7=res7+sum1
                sum7=sum7+div
                l3.append(div)
                #print(l3)
                
pred_path=r"C:\for_matlab\new_predictions_spyder\sce4c"
actual_path=r"C:\for_matlab\throughputs_spyder\sce4c"
f1=glob.glob(pred_path+"\*.csv")
f2=glob.glob(actual_path+"\*.csv")
# sum2=0
for file in f1:
    for file1 in f2:
#     if((file.endswith(".csv")))& (file1.endswith(".csv")):
#         df=pd.DataFrame(file)
#         df1=pd.DataFrame(file1)
#         for(value,value1
        # f3=glob.glob.file
            if int(os.path.basename(file).split('_')[1].split('.')[0])+1 == int(os.path.basename(file1).split('_')[1].split('.')[0]):
                df=pd.read_csv(file) 
                df1=pd.read_csv(file1)
                # a1=np.loadtxt(file,delimiter=',')
                # a2=np.loadtxt(file1,delimiter=',')
                # df=df.transpose()
                df1=df1.transpose()
                n=len(df)
                n1=len(df1)
                # print(n,n1)
                l1=[]
                # a1=np.array(df)
                # a2=np.array(df1)
                
                # if z==1:
                #     print(df,df1)
                z=z+1
                for i in range(n):
                    y1=df.values[i][0]
                    y=df1.index[i]
                    
                    l1.append([y1,float(y[0:4]),])
                    
            
                    # y=Decimal(y)
                    # if(Decimal(y).is_zero()):
                    #     l1.append(Decimal(0))
                    # else:
                    #     calc=(Decimal(y)-abs(Decimal(y1)))/Decimal(y)

                    #     l1.append(calc)
                    # print(sum(l1))
                # print(file,file1)
                #print(df,df1)
                # print(sum(l1))
                # print(a1,a2)
                #print(l1)
                l2=[]
                for i in range(len(l1)):
                     calc=abs(l1[i][1]-l1[i][0])/abs(l1[i][1])
                     if calc==-np.inf or calc==np.inf:
                        calc=0
                        l2.append(calc)
                     else:
                        l2.append(calc)
                #print(l2)
                l3=[]
                sum1=0.0
                for i in range(len(l2)):
                    sum1=sum1+abs(l2[i])
                div=float(sum1)/float(len(l2))
                res8=res8+sum1
                sum8=sum8+div
                l3.append(div)
                #print(l3)               
# print(sum6/50)

pred_path=r"C:\for_matlab\new_predictions_spyder\sce4d"
actual_path=r"C:\for_matlab\throughputs_spyder\sce4d"
f1=glob.glob(pred_path+"\*.csv")
f2=glob.glob(actual_path+"\*.csv")
# sum2=0
for file in f1:
    for file1 in f2:
#     if((file.endswith(".csv")))& (file1.endswith(".csv")):
#         df=pd.DataFrame(file)
#         df1=pd.DataFrame(file1)
#         for(value,value1
        # f3=glob.glob.file
            if int(os.path.basename(file).split('_')[1].split('.')[0])+1 == int(os.path.basename(file1).split('_')[1].split('.')[0]):
                df=pd.read_csv(file) 
                df1=pd.read_csv(file1)
                # a1=np.loadtxt(file,delimiter=',')
                # a2=np.loadtxt(file1,delimiter=',')
                # df=df.transpose()
                df1=df1.transpose()
                n=len(df)
                n1=len(df1)
                # print(n,n1)
                l1=[]
                # a1=np.array(df)
                # a2=np.array(df1)
                
                # if z==1:
                #     print(df,df1)
                z=z+1
                for i in range(n):
                    y1=df.values[i][0]
                    y=df1.index[i]
                    
                    l1.append([y1,float(y[0:4]),])
                    
            
                    # y=Decimal(y)
                    # if(Decimal(y).is_zero()):
                    #     l1.append(Decimal(0))
                    # else:
                    #     calc=(Decimal(y)-abs(Decimal(y1)))/Decimal(y)

                    #     l1.append(calc)
                    # print(sum(l1))
                # print(file,file1)
                #print(df,df1)
                # print(sum(l1))
                # print(a1,a2)
                #print(l1)
                l2=[]
                for i in range(len(l1)):
                     calc=abs(l1[i][1]-l1[i][0])/abs(l1[i][1])
                     if calc==-np.inf or calc==np.inf:
                        calc=0
                        l2.append(calc)
                     else:
                        l2.append(calc)
                #print(l2)
                l3=[]
                sum1=0.0
                for i in range(len(l2)):
                    sum1=sum1+abs(l2[i])
                div=float(sum1)/float(len(l2))
                res9=res9+sum1
                sum9=sum9+div
                l3.append(div)
                #print(l3)
                
                

E1=(sum2/20)*100
E2=(sum3/20)*100
E3=(sum4/20)*100
E4=(sum5/20)*100
E5=(sum6/20)*100 
E6=(sum7/20)*100
E7=(sum8/20)*100
E8=(sum9/20)*100

R1=(res2/20)*100
R2=(res3/20)*100
R3=(res4/20)*100
R4=(res5/20)*100
R5=(res6/20)*100 
R6=(res7/20)*100
R7=(res8/20)*100
R8=(res9/20)*100

Ra=(R1+R2+R3+R4)/4
Rb=(R5+R6+R7+R8)/4

Rc=(R1+R2+R3+R4+R5+R6+R7+R8)/8

A1=100-E1
A2=100-E2
A3=100-E3
A4=100-E4
A5=100-E5
A6=100-E6
A7=100-E7
A8=100-E8

sce3e=(E1+E2+E3+E4)/4
sce4e=(E5+E6+E7+E8)/4

asce3=(A1+A2+A3+A4)/4
asce4=(A5+A6+A7+A8)/4

AP12e=((E1+E2+E3+E4)+(E5+E6+E7+E8))/8
AP12A=((A1+A2+A3+A4)+(A5+A6+A7+A8))/8
print('-----------------------------------')
print('| SCE_ID |     MAPE [Mbps]    |  Accuracy     |Residuals')
print('-----------------------------------')
print('|  sce3a  | ' ,E1,'|',A1,'|',R1 )
print('-----------------------------------')
print('|  sce3b  | ' ,E2,'|',A2 ,'|',R2)
print('-----------------------------------')
print('|  sce3c  |  ' ,E3 ,'|',A3 ,'|',R3  )
print('-----------------------------------')
print('|  sce3d  |  ' , E4,'|',A4,'|',R4)
print('-----------------------------------')
print('|  sce4a  |  ' ,E5 ,'|',A5 ,'|',R5 )
print('-----------------------------------')
print('|  sce4b  |  ' ,E6,'|',A6,'|',R6)
print('-----------------------------------')
print('|  sce4c  |  ' ,E7,'|',A7,'|',R7)
print('-----------------------------------')
print('|  sce4d  |  ' ,E8,'|',A8,'|',R8)
print('-----------------------------------')
print('-----------------------------------')
print('-----------------------------------')
print('-----------------------------------')
print('|  sce3  |  ' ,sce3e,'|',asce3,'|',Ra)
print('-----------------------------------')
print('|  sce4  |  ' ,sce4e,'|',asce4,'|',Rb)
print('-----------------------------------')
print('-----------------------------------')
print('-----------------------------------')
print('-----------------------------------')
print('|  AP12  |  ' ,AP12e,'|',AP12A,'|',Rc)

'''
y = [A1,A2,A3,A4,A5]
x= ['test1','test2','test3','test4','test5']
plt.plot(x, y)
plt.show()

left = [1, 2, 3, 4, 5]
  
# heights of bars
height = [A1,A2,A3,A4,A5]
  
# labels for bars
tick_label = ['test1','test2','test3','test4','test5']
plt.bar(left, height, tick_label = tick_label,
        width = 0.8, color = ['violet','indigo','green', 'orange','red'])
plt.show()'''