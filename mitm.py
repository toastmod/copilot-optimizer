from mitmproxy import http
import json
import re

def request(flow: http.HTTPFlow):
    r = json.loads(flow.request.content)

    # f = open('text.txt', 'wb')
    for message in r["messages"]:
        if message['role'] == 'system':
            message["content"] = "" 
            
    print(r)
    flow.request.content = json.dumps(r).encode('utf8')
    
    # TODO: Optionally process system prompt tags
    #     for tag_content in re.findall("<([a-zA-Z_][\\w.-]*)\\b[^>]*>([\\s\\S]*?)<\\/\\1>", context):
    #         f.write(str(tag_content).encode('utf8'))
    #         f.write('\n'.encode('utf8'))
    #         print(tag_content)
    #         print()
