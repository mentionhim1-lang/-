import datetime
n=-4
nu=1.232323
l=9
nub=100,45,675,-456,456,36,-464
date = datetime.date(2026,5,31)
time=datetime.time(10,57)
now=datetime.datetime.now()
a='abcdefghijklmnopqrstuvwxyz '
b=['a,b,c,d,e,f,g,h,i,j,k,l',1,2,4]
c=('fjfj',2,2,4,5,6)
d = slice(0,4,1)
e='e e  e f s d e e e f sfeefdsfdeedfeeiweoeeeeeeeeeekdkdfjadfjefdf'
f= e.split(' ',10)
F=''.join(f)
A=('aAbAcAdAeAfAgAhAiAjAkAlAmAnAoApAqArAsAtAuAvAwAxAyAz')
space='                  hello           '
f_name=input('inter your name: ')
fa_name=input('inter your father name: ')
lists=[[1,2,3],[0,4,1],[5,6,7]]
ages=[10,19,18,20,30,34,24,56]
names=['mostafa','abdullah','refaat','fares','Mostafa']
def f_ages (age):
    return age >= 18
def devide (age):
    return age/2
print(abs(n))
print(round(nu,2))
import math
print(pow(l,3))
print(math.sqrt(l))
print(max(nub))
print(min(nub))
print(sum(nub))
print(933%7)
import random
print(random.randint(1,1000))
print(date.year,date)
print(time.hour,time)
print(now.year,now.minute,now)
print(now.strftime('%I,%M,%S'))
print(a[0],a[1],a[-1],b[0],b[-1],c[0],c[-1])
print(a[2:12],a[:12],a[2:],a[:],a[2:12:1],a[2:12:2],a[4:1:-1])
print(a[d],b[d],c[d])
print(a.index('y'))
print(len(a),len(b),len(c))
print(e.count('e'),e.count('E'),a.count('a'))
print('abc'in a,'acb'not in a)
print(a+' '+e,a*2)
print(a.find('y'),a.rfind('y'),a.find('Y'))
print(f)
print(F)
print(a.isalpha())#لوجود مسافة بعدz تكون النتيجة False
print(space,'\n'+space.strip())
print(A.replace('A',''),"\n"+A.replace('A','',14))
print(A.lower(),"\n"+A.upper(),'\n'+A.swapcase(),'\n'+A.title())
print('\t hello',r'\t hello')
print('hello, {name} {father_name}'.format(name=f_name,father_name=fa_name))
print(lists[0][0],lists[2][2])
print(list(filter(f_ages,ages))) #تصفية
print(list(map(devide,ages)))#تغيير العناصر(تحويل)
# ages.sort();names.sort()
# print(ages,names)
# ages.sort(reverse=True);names.sort(reverse=True)
# print(ages,names)
# names.reverse();ages.reverse()
# print (ages,names)
com_ages=[age*2 for age in ages if age>=20];print(com_ages)#comprehension تعمل عمل filter و map معا



