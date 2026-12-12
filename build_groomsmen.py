"""Builds public/groomsmen.html from public/index.html (Ricki's bridesmaid interview).
Only the config line and page titles differ; everything else is shared."""
import re
s=open('public/index.html').read()
i=s.index('const CFG={');j=s.index('};',i)+2
cfg="""const CFG={who:'Ed',grp:'groomsmen',one:'groomsman',male:true,roles:['Groomsman','Best Man'],ls:'wpf-gm-v1',voice:'voice-gm/',file:'ed-answers',toss:'the garter',
 rv:2,
 roster:['Pranav Sadhwani|Best Man|g10','Athaiah Jacob|Best Man|g11','Karl Olaño','Jared Del Mundo','Andre Lagdameo','Anaath Jacob','Charles Romey','Nikolai Del Mundo','Wesley Que','Darren Espanto','RJ Cruz']};"""
s=s[:i]+cfg+s[j:]
s=s.replace("<title>Ricki's Interview</title>","<title>Ed's Interview</title>").replace("<h1>Ricki's Interview</h1>","<h1>Ed's Interview</h1>")
assert 'Ricki' not in s, [m.start() for m in re.finditer('Ricki',s)]
open('public/groomsmen.html','w').write(s)
print('ok')
