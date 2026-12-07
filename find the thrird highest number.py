a={
    "anjna":99,
    "1":68,
    "2":79,
    "5":69,
    "45":68,
    "23":75,
}
c={}
d={}
b=0
v=0
h=""

for i,j in a.items():
    if j > b:
        v=b
        b=j
        h=i
    elif j>v and j<b:
        v=j
        h=i



c[h]=v
print(c)
d={}
for i,j in a.items():

        if j not in c.values():
            if j not in d.values():
                 d[i]=j
print(d)
vv=0
vi=0
hii=""
g={}
for i,j in d.items():
    if j > vi:
        vv=vi
        vi=j
        hii=i
    elif j>vv and j<vi:
         vv=j
         hii=i
g[vv]=hii
print(g)
    