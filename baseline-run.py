import json,time,urllib.request,pathlib
p=pathlib.Path(__file__).parent
sample=(p/'input.txt').read_text()
prompt='你是严谨的游戏UX作品集评审。只使用提供的信息，输出三部分：可证事实、最多3个证据缺口、可执行的补证建议。不得编造数据。\n'+sample+'\n/no_think'
payload={'model':'qwen3:4b','prompt':prompt,'stream':False,'think':False,'options':{'temperature':0,'num_predict':450}}
t=time.monotonic()
req=urllib.request.Request('http://127.0.0.1:11434/api/generate',data=json.dumps(payload).encode(),headers={'Content-Type':'application/json'})
with urllib.request.urlopen(req,timeout=120) as res: data=json.load(res)
result={'elapsed_seconds':round(time.monotonic()-t,2),'model':data.get('model'),'response':data.get('response'),'eval_count':data.get('eval_count')}
(p/'result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
print(json.dumps(result,ensure_ascii=False,indent=2))
