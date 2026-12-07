import json,sys,re
W=json.load(open('www/data/words.json'));seen=set();bad=0
for i,w in enumerate(W):
    for k in('word','ipa','definition','arabic','nuance','example','exampleAr','collocations'):
        if not w.get(k):print(i,w.get('word'),'missing',k);bad+=1
    if w['word'].lower() in seen:print('duplicate',w['word']);bad+=1
    seen.add(w['word'].lower())
    st=re.sub('[ey]$','',w['word'].lower())
    if st not in w.get('example','').lower():print(w['word'],'not found in example');bad+=1
print(len(W),'words,',len(W)//5,'full lessons,',bad,'problems')
