import requests
import TaskAPI as tp
if __name__=="__main__":
    url = tp.completedUrlSetting()
    payload = tp.completedDataGenerator()
    r = requests.patch(url,json=payload)
    tp.response(r)
