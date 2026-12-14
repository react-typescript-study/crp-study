import gzip,json,re,base64
from pathlib import Path
p=Path(__file__).resolve().parent;out={}
for n in [5,6]:
 for v in ['base','solution']:
  es=json.load(gzip.open(p/f'mission{n}-{v}-trace.json.gz'))['traceEvents']
  meta=next(e for e in es if e['name']=='TracingStartedInBrowser');frame=next(x for x in meta['args']['data']['frames'] if x['isInPrimaryMainFrame']);pid=frame['processId'];tid=next(e['tid'] for e in es if e['name']=='thread_name' and e['pid']==pid and e['args']['name']=='CrRendererMain');main=[e for e in es if e['pid']==pid and e['tid']==tid]
  nav=next((e['ts'] for e in main if e['name']=='navigationStart' and e.get('args',{}).get('data',{}).get('documentLoaderURL','').endswith('/'+v+'.html')),min(e['ts'] for e in main)); clicks=[e for e in main if e['name']=='EventDispatch' and e.get('args',{}).get('data',{}).get('type')=='click']
  shifts=[e for e in main if e['name']=='LayoutShift' and not e['args']['data'].get('had_recent_input') and e['args']['data'].get('is_main_frame')];windows=[];start=last=score=0
  for e in sorted(shifts,key=lambda e:e['ts']):
   if not start or e['ts']-last>1e6 or e['ts']-start>5e6:
    if start: windows.append(score)
    start=e['ts'];score=0
   score+=e['args']['data']['score'];last=e['ts']
  windows.append(score)
  req=[e for e in main if e['name']=='ResourceSendRequest']; images=[e for e in req if 'picsum.photos/' in e['args']['data']['url'] and 'fastly' not in e['args']['data']['url']];initial=[e for e in images if e['ts'] < (clicks[0]['ts'] if clicks else float('inf'))]
  r={'network_conditions':'3G' if n==5 else 'No throttling','cpu':'No throttling','cache_disabled':True,'cls_session_window':round(max(windows),6),'clicks':[{'offset_ms':round((e['ts']-nav)/1000,3),'wall_ms':round(e['dur']/1000,3),'thread_ms':round(e.get('tdur',0)/1000,3)} for e in clicks], 'initial_image_urls':len(set(e['args']['data']['url'] for e in initial)),'image_urls_entire_recording':len(set(e['args']['data']['url'] for e in images)),'images':[{'url':e['args']['data']['url'],'start_ms':round((e['ts']-nav)/1000,3)} for e in images]}
  r['long_main_tasks']=[{'start_ms':round((e['ts']-nav)/1000,3),'wall_ms':round(e['dur']/1000,3),'thread_ms':round(e.get('tdur',0)/1000,3)} for e in main if e['name']=='RunTask' and e.get('dur',0)>50000]
  if n==6 and v=='solution':
   screenshots=[e for e in es if e['name']=='Screenshot'];
   for name,c in zip(['coupon','pay'],clicks[-2:]):
    selected=min(screenshots,key=lambda e:abs(e['ts']-(c['ts']+100000)))
    (p/f'mission6-{name}-filmstrip.jpg').write_bytes(base64.b64decode(selected['args']['snapshot']));r[name+'_filmstrip_offset_from_click_ms']=round((selected['ts']-c['ts'])/1000,3)
  out[f'{n}-{v}']=r
(p/'mission56-metrics.json').write_text(json.dumps(out,indent=2));print(json.dumps({k:{a:b for a,b in v.items() if a not in ['images','long_main_tasks']} for k,v in out.items()},indent=2))
# Use the dedicated final navigation recording for mission 5 loading results.
for n,v,file in [(5,'base','mission5-base-trace.json.gz'),(5,'solution-final-load','mission5-solution-load-trace.json.gz'),(6,'base','mission6-base-trace.json.gz'),(6,'solution','mission6-solution-trace.json.gz')]:
 es=json.load(gzip.open(p/file))['traceEvents']
 nav=next((e for e in es if e['name']=='navigationStart' and e.get('args',{}).get('data',{}).get('documentLoaderURL','').endswith(('/base.html','/solution.html'))),None)
 if nav:
  fid=nav['args']['frame'];lcp=[e for e in es if e['name']=='largestContentfulPaint::Candidate' and e['args'].get('frame')==fid]
  out.setdefault(f'{n}-{v}',{}).update({'navigation_ts':nav['ts'],'lcp_ms':round((lcp[-1]['ts']-nav['ts'])/1000,3) if lcp else None})
es=json.load(gzip.open(p/'mission5-solution-load-trace.json.gz'))['traceEvents']
assert not any(e['name']=='LayoutShift' for e in es)
images={e['args']['data']['url'] for e in es if e['name']=='ResourceSendRequest' and e['args']['data']['url'].startswith('https://picsum.photos/')}
out['5-solution-final-load'].update({'cls_session_window':0,'initial_image_urls':len(images),'network_conditions':'3G','cache_disabled':True})
out['5-solution']['capture_note']='Interaction trace misses initial navigation/preload start. Use solution-final-load for loading comparison.'
(p/'mission56-metrics.json').write_text(json.dumps(out,indent=2))
