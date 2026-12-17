import math,csv
# Synthetic fixed-horizon experiment, one binary outcome per user
with open('study/demo.csv') as f:
    (_,n,x),(_,m,y)=list(csv.reader(f))[1:]
n,x,m,y=map(int,(n,x,m,y))
a,b=x/n,y/m
p=(x+y)/(n+m)
z=(b-a)/math.sqrt(p*(1-p)*(1/n+1/m))
h=1.96*math.sqrt(a*(1-a)/n+b*(1-b)/m)
print(a,b,b-a,math.erfc(abs(z)/math.sqrt(2)),b-a-h,b-a+h)
