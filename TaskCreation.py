import requests
import TaskAPI as tp
if __name__=='__main__':
    url = tp.urlSetting()
    payload = tp.dataGenerator()
    r = requests.post(url,json=payload)
    tp.response(r)
