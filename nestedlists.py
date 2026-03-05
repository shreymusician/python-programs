if __name__ == '__main__':
    
    n = int(input())
    d = {}

    for _ in range(n):
        key = input()
        d[key] = float(input())

#print(n)
#print(d)

marks = d.values()
marks = sorted(set(marks))
#print(marks)

seclow = marks[1]
#print(seclow)

flist = []
for k,v in d.items():
    if(v == seclow):
        flist.append(k)

flist = sorted(flist)

for ele in flist:
    print(ele)
