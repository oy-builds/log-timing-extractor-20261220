import glob,re
print(sum(map(int,re.findall('took=(\d+)ms',open(p:=glob.glob('/input/*')[0]).read()))),file=open(f'/out{p[3:-2]}out','w'))