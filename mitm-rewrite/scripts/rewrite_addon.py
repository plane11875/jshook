#!/usr/bin/env python3
import json, os, re
from mitmproxy import http, ctx
RULES=[]
def _load_rules(path):
    if not path or not os.path.exists(path):
        ctx.log.warn(f"rules file missing: {path}"); return []
    data=json.load(open(path,'r',encoding='utf-8'))
    if isinstance(data,dict): data=data.get('rules',[])
    if not isinstance(data,list): raise ValueError('rules must be list or {rules:[...]}')
    return data
def load(loader): loader.add_option('rewrite_rules',str,'','Path to rewrite rules json')
def configure(updated):
    global RULES
    try: RULES=_load_rules(ctx.options.rewrite_rules); ctx.log.info(f"loaded rewrite rules: {len(RULES)}")
    except Exception as e: RULES=[]; ctx.log.error(f"load rules failed: {e}")
def _match(rule,flow):
    m=rule.get('match',{})
    if m.get('method') and flow.request.method.upper()!=str(m['method']).upper(): return False
    if m.get('host_regex') and not re.search(m['host_regex'],flow.request.host): return False
    if m.get('path_regex') and not re.search(m['path_regex'],flow.request.path): return False
    if m.get('url_regex') and not re.search(m['url_regex'],flow.request.pretty_url): return False
    return True
def _rewrite(flow,rw):
    req=flow.request
    if rw.get('method'): req.method=str(rw['method']).upper()
    if rw.get('host'): req.host=str(rw['host'])
    if rw.get('path'): req.path=str(rw['path'])
    if isinstance(rw.get('query_set'),dict):
        q=dict(req.query); q.update({str(k):str(v) for k,v in rw['query_set'].items()}); req.query=q
    if isinstance(rw.get('headers_set'),dict):
        for k,v in rw['headers_set'].items(): req.headers[str(k)]=str(v)
    if isinstance(rw.get('headers_del'),list):
        for k in rw['headers_del']:
            try: del req.headers[str(k)]
            except KeyError: pass
    body=req.get_text(strict=False) or ''
    changed=False
    for item in rw.get('body_replace',[]) or []:
        src=item.get('from',''); dst=item.get('to',''); regex=bool(item.get('regex',True))
        new_body=re.sub(src,dst,body) if regex else body.replace(src,dst)
        if new_body!=body: body=new_body; changed=True
    if changed: req.set_text(body)
def request(flow:http.HTTPFlow):
    for rule in RULES:
        if not rule.get('enabled',True): continue
        try:
            if _match(rule,flow): _rewrite(flow,rule.get('rewrite',{})); ctx.log.info(f"rule matched: {rule.get('name','unnamed')} -> {flow.request.method} {flow.request.pretty_url}")
        except Exception as e: ctx.log.error(f"rule apply failed [{rule.get('name','unnamed')}]: {e}")
