import requests
import TaskAPI as tp
if __name__=='__main__':
    url = tp.titleUrlSetting()
    payload = tp.titleDataGenerator()
    r = requests.patch(url,json=payload)
    tp.response(r)
