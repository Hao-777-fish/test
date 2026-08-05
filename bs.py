import pandas as pd
import requests

def get_bone_data():
    url="https://www.chinamoney.com.cn/ags/ms/cm-u-bond-md/BondMarketInfoListEN"
    headers={
        "Accept": "application/json, text/javascript, */*; q=0.01",
        "Accept-Encoding": "gzip, deflate, br, zstd",
        "Accept-Language": "zh-CN,zh;q=0.9",
        "Connection": "keep-alive",
        "Content-Length": "109",
        "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
        "Cookie": "AlteonP10=CSAHdyw/F6zniJM8ITERaw$$; _ulta_id.ECM-Prod.e9dc=6986315abb04b88c; _ulta_ses.ECM-Prod.e9dc=a19773a9dda86507",
        "Host": "www.chinamoney.com.cn",
        "Origin": "https://www.chinamoney.com.cn",
        "Referer": "https://www.chinamoney.com.cn/english/bdInfo/",
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "same-origin",
        "User-Agent": "Mozilla/5.0 (Linux; Android 15; Pixel 9) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Mobile Safari/537.36",
        "X-Requested-With": "XMLHttpRequest",
        "sec-ch-ua-mobile": "?1",
        "sec-ch-ua-platform": "Android"
    }
    payload={
        "pageNo":"1",
        "pageSize":"15",
        "isin":"",
        "bondCode":"",
        "issueEnty":"",
        "bondType":"100001",
        "couponType":"",
        "issueYear":"2023",
        "bondSpclPrjctVrty":""
    }
    response=requests.post(url,headers=headers,data=payload)
    result=response.json()
    data=result.get("data",[])
    df = pd.DataFrame(data)
    df.to_csv("doc2023.csv",Encoding="utf-8")
    print("success")