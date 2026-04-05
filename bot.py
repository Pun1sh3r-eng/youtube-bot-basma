import requests
import threading
import time
import random
from tqdm import tqdm

# Başlık (Banner)
print("""
---------------------------------------
    YOUTUBE VIEW BOT - BY MORTEUXQQ
    Status: Termux Compatible
    Method: Requests + Proxy Scraper
---------------------------------------
""")

video_url = input("Video Linki (Örn: https://youtu.be/xxx): ")
thread_count = int(input("Thread Sayısı (Örn: 10): "))

# Otomatik Proxy Çekici
def get_proxies():
    print("[*] Taze proxyler çekiliyor...")
    try:
        # ProxyScrape API'sini kullanarak ücretsiz HTTP proxyleri alıyoruz
        url = "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=all&ssl=all&anonymity=all"
        r = requests.get(url)
        return r.text.splitlines()
    except Exception as e:
        print(f"[-] Proxy çekilemedi: {e}")
        return []

proxies = get_proxies()

def send_view():
    while True:
        proxy = random.choice(proxies)
        proxy_dict = {
            "http": f"http://{proxy}",
            "https": f"http://{proxy}"
        }
        
        # Farklı cihazlardan geliyormuş gibi görünmek için User-Agent listesi
        user_agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1",
            "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36"
        ]
        headers = {'User-Agent': random.choice(user_agents)}

        try:
            # YouTube'a istek gönderimi
            response = requests.get(video_url, proxies=proxy_dict, headers=headers, timeout=10)
            if response.status_code == 200:
                print(f"[+] Başarılı İstek: {proxy}")
        except:
            # Hatalı proxy'yi sessizce geç
            pass

# Botu Başlat
print(f"\n[*] {thread_count} koldan saldırı başlıyor...\n")
for i in range(thread_count):
    t = threading.Thread(target=send_view)
    t.daemon = True
    t.start()

# Programın kapanmaması için döngü
while True:
    time.sleep(1)
