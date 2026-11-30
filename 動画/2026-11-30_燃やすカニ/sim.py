import re,difflib,sys
src=open('01_基準原本_本文.txt',encoding='utf-8').read()
src=re.sub(r'^\d+:\d+(\d+ 分 ?\d* ?秒?|\d+ 秒|\d+ 分)','',src,flags=re.M).replace('[音楽]','').replace('\n','')
sents=[x for x in re.split(r'[。「」？！?!]',src) if len(x.strip())>=4]
norm=lambda x:re.sub(r'[、，,…・\s「」【】！？!?A-Za-z０-９]','',re.sub(r'【[^】]*】','',x))
S=[norm(x) for x in sents]
res=[]
for l in open(sys.argv[1],encoding='utf-8').read().splitlines():
    n=norm(l)
    if len(n)<6 or re.match(r'^第\d+章$',l): continue
    best=max(difflib.SequenceMatcher(None,n,s).ratio() for s in S)
    res.append((best,l))
hi=[(b,l) for b,l in res if b>=0.8]
ji=[x for x in hi if not x[1].startswith('「')]
se=[x for x in hi if x[1].startswith('「')]
print('行数',len(res),'0.8以上',len(hi),'地の文',len(ji),'セリフ',len(se))
if len(sys.argv)>2:
  for b,l in ji: print('地',round(b,2),l)
  for b,l in se: print('セ',round(b,2),l)
