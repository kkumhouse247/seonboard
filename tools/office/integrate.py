import re,io
s=open('/home/claude/backup26.html',encoding='utf8').read()
back=open('/home/claude/gen/back.svg').read();front=open('/home/claude/gen/front.svg').read()
W,H=1000,1540
hots=[("qlsp","Quản lý sản phẩm",78,1086,362,294),("kd","Phòng kinh doanh",78,766,362,294),("kh","Phòng kế hoạch, marketing",78,446,362,294),("ts","Phòng thư ký",560,446,362,294),("gd","Phòng giám đốc",78,126,362,294)]
signs=[(215,168,166,30,"Phòng giám đốc"),(225,474,186,30,"Kế hoạch · Marketing"),(700,474,116,30,"Thư ký"),(150,790,140,30,"Kinh doanh"),(700,790,130,30,"Phòng họp"),(840,172,150,30,"Ban công chill"),(300,1226,176,28,"Quản lý sản phẩm")]
h="".join('<button class="of-hot" data-d="%s" style="left:%g%%;top:%g%%;width:%g%%;height:%g%%" title="%s" aria-label="%s"></button>\n    '%(i,x/W*100,y/H*100,w/W*100,hh/H*100,t,t) for i,t,x,y,w,hh in hots)
sg="".join('<div class="of-sign" style="left:%g%%;top:%g%%;width:%g%%;height:%g%%">%s</div>'%(cx/W*100,cy/H*100,w/W*100,hh/H*100,t) for cx,cy,w,hh,t in signs)
a=s.index('<div class="of-wrap" id="ofWrap">');b=s.index('<div class="of-ag" id="ofAg"></div>')+len('<div class="of-ag" id="ofAg"></div>')
s=s[:a]+'<div class="of-wrap" id="ofWrap">\n    '+back+'\n    '+h+sg+'\n    <div class="of-ag" id="ofAg"></div>\n    '+front+s[b:]
# css
s=s.replace('.of-wrap>img{width:100%;display:block}','.of-wrap{max-width:600px;margin:0 auto}.of-wrap>svg{display:block;width:100%;height:auto}#ofBack{position:relative;z-index:1}.of-fr{position:absolute;left:0;top:0;z-index:3;pointer-events:none}.of-hot{z-index:2}')
s=re.sub(r'\.of-sign\{[^\n]*\}',lambda m:'.of-sign{position:absolute;z-index:2;transform:translate(-50%,-50%);display:flex;align-items:center;justify-content:center;text-align:center;white-space:nowrap;background:#EBCF9F;border:.2cqw solid #B98C57;border-radius:.8cqw;color:#5A3D20;font-weight:700;font-size:1.85cqw;line-height:1;pointer-events:none;box-shadow:0 .3cqw .6cqw rgba(90,61,32,.25)}',s,count=1)
s=re.sub(r'(\.of-a \.bub\{[^\n]*?)font-size:calc\(var\(--s\)\*16px\)',r'\1font-size:clamp(7.5px,calc(var(--s)*20px),12px)',s,count=1)
# js
spm=re.search(r'var SPM=(\{.*?\}),SPK=',s).group(1)
js=open('/home/claude/gen/js_new.js',encoding='utf8').read().replace('__SPM__',spm)
a=s.index('// ----- nhân viên đi lại trong văn phòng -----');b=s.index('// ===== chuyển trang =====')
s=s[:a]+js+s[b:]
open('/home/claude/kkh/kakao-tin-hang-ngay.html','w',encoding='utf8').write(s)
print('ok',len(s))
