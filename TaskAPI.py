import requests

def getId():
    id = int(input("Enter id: "))
    return id

def getTitle():
    title = input("Enter title: ")
    return title

def getCompleted():
    completed = input("Enter completed status: ")
    if(completed=='f'):
        return 'false'
    return 'true'

def dataGenerator():
    data = {"title":getTitle() , "completed":getCompleted().lower()}
    return data

def titleDataGenerator():
    data = {"title": getTitle(), "completed": "false"}
    return data

def completedDataGenerator():
    data = {"title": "idk", "completed": getCompleted().lower()}
    return data

def urlSetting():
    base_url = "http://localhost:8081/tasks"
    print(f'Visit here: {base_url}')
    return base_url

def updateUrlSetting():
    base_url = "http://localhost:8081/tasks"
    print(f'Visit here: {base_url}')
    return f'{base_url}/{getId()}'

def titleUrlSetting():
    return f'{updateUrlSetting()}/title'

def completedUrlSetting():
    return f'{updateUrlSetting()}/completed'

def response(r):
    print(f'Response status code: {r.status_code}')
    return r.status_code

def deleteTask():
    url = f'{updateUrlSetting()}/delete'
    r = requests.delete(url)
    return r