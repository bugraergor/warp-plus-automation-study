import requests
import time
import random
import string
import datetime
import os

def gen_string(length):
    return ''.join(random.choice(string.ascii_letters + string.digits) for i in range(length))

def run_automation(referrer_id):
    # Cloudflare API bazen farklı uç noktalar bekleyebilir
    url = f"https://api.cloudflareclient.com/v0a{random.randint(100, 999)}/reg"
    install_id = gen_string(22)
    
    body = {
        "key": f"{gen_string(43)}=",
        "install_id": install_id,
        "fcm_token": f"{install_id}:APA91b{gen_string(134)}",
        "referrer": referrer_id.strip(), # ID'nin başındaki/sonundaki boşlukları temizler
        "warp_enabled": False,
        "tos": datetime.datetime.now().isoformat()[:-3] + "Z",
        "type": "Android",
        "locale": "tr_TR"
    }
    
    headers = {
        "Content-Type": "application/json; charset=UTF-8",
        "Host": "api.cloudflareclient.com",
        "Connection": "Keep-Alive",
        "Accept-Encoding": "gzip",
        "User-Agent": "okhttp/3.12.1"
    }

    try:
        response = requests.post(url, json=body, headers=headers)
        if response.status_code == 200:
            return True, None
        else:
            # Hata mesajını terminalde görmek için detay ekledik
            return False, response.text
    except Exception as e:
        return False, str(e)

if __name__ == "__main__":
    os.system('cls' if os.name == 'nt' else 'clear')
    print("--- Cloudflare WARP+ Automation Tool ---")
    
    user_id = input("Lütfen Cloudflare Device ID'nizi girin: ")
    
    print(f"\n[*] İşlem başlatıldı. ID: {user_id}")
    print("[*] Durdurmak için Ctrl+C tuşlarına basın.\n")
    
    success_count = 0
    while True:
        status, error_msg = run_automation(user_id)
        if status:
            success_count += 1
            print(f"\r[+] Başarılı! Toplam eklenen kota: {success_count} GB", end="")
        else:
            print(f"\n[!] Hata oluştu! Mesaj: {error_msg}")
            print("[*] 30 saniye sonra tekrar denenecek...")
            time.sleep(10) # Hata alınca kısa bir bekleme ekledik
        
        time.sleep(20)