import json,gzip,statistics
from pathlib import Path
p=Path(__file__).resolve().parent;result={}
for variant in ('base','solution','layout-control'):
 f=p/(f'mission4-{variant}'+('' if variant=='layout-control' else '-trace')+'.json.gz')
 d=json.load(gzip.open(f)); es=d['traceEvents'];meta=next(e for e in es if e['name']=='TracingStartedInBrowser');pid=next(x['processId'] for x in meta['args']['data']['frames'] if x['isInPrimaryMainFrame']);tid=next(e['tid'] for e in es if e['name']=='thread_name' and e['pid']==pid and e['args']['name']=='CrRendererMain');main=[e for e in es if e['pid']==pid and e['tid']==tid]
 r={'main_thread':{'pid':pid,'tid':tid},'events':{}}
 for n in ['UpdateLayoutTree','Layout','PrePaint','Paint','Layerize']:
  a=[e for e in main if e['name']==n and e.get('ph')=='X'];r['events'][n]={'count':len(a),'total_ms':round(sum(e.get('dur',0) for e in a)/1000,3)}
 if variant=='layout-control':
  rows=[]
  for mode in ('inline','grid'):
   for i in range(5):
    name=f'{mode}-{i}';start=next(e['ts'] for e in main if e['name']==name+'-start');end=next(e['ts'] for e in main if e['name']==name+'-end');a=[e for e in main if e['name']=='Layout' and start<=e['ts']<end];rows.append({'mode':mode,'round':i,'elapsed_ms':round((end-start)/1000,3),'layout_ms':round(sum(e.get('dur',0) for e in a)/1000,3),'layout_count':len(a)})
  r['rounds']=rows;r['medians']={mode:{k:statistics.median(x[k] for x in rows if x['mode']==mode) for k in ('elapsed_ms','layout_ms')} for mode in ('inline','grid')}
 result[variant]=r
(p/'trace-metrics.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
