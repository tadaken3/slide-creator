import json
d=json.load(open('project/deck.json')); css=open('project/deck.css').read(); B=json.load(open('assets.json'))
body=''.join(open(f'project/slides/{i}.html').read() for i in d['order'])
for k,v in B.items(): body=body.replace(f'/_blob/{v}', f'assets/{k}.png')
open('preview.html','w').write(f'<!doctype html><meta charset=utf-8><title>{d["title"]}</title><link rel=stylesheet href="{d["faces"]["noto-sans-jp"]["href"]}"><style>body{{margin:0;background:#333}}section{{width:1920px;height:1080px;box-sizing:border-box;position:relative;overflow:hidden;margin-bottom:8px}}x-shape{{display:block;clip-path:polygon(0 35%,60% 35%,60% 0,100% 50%,60% 100%,60% 65%,0 65%)}}aside{{display:none}}{css}</style>{body}')
