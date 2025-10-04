import requests as req
import threading as th

lock = th.Lock()

def sub_enum(sub_d,domain):
    url= f"https://{sub_d}.{domain}"

    try :
        res = req.get(url)
        print(f"[+]Discoverd Domain :{url}")
                
    except req.ConnectionError as e :
        pass
    else :
        with lock :
            
            with open("foundsub_domains.txt","a") as f :
                print (f"{url} : {res.status_code}",file=f)
   
threads = []

domain = input("Enter The Main domain Name : ")


with open("sub_domains.txt","r") as file :
    
    for line in file :
        sb = line.strip()
        t = th.Thread(target=sub_enum,args=(sb,domain,))
        t.start()
        threads.append(t)


for t in threads :
    t.join()
            
