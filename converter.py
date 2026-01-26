import sys
import re

# ==========================================
# ตั้งค่าชื่อไฟล์
# ==========================================
INPUT_FILE = 'sms.py'       # ชื่อไฟล์ต้นฉบับของคุณ
OUTPUT_FILE = 'sms_render.py' # ชื่อไฟล์ใหม่ที่จะได้ (เปลี่ยนเป็น sms.py ก่อนขึ้น Render)

# ==========================================
# 1. ส่วนหัวใหม่ (Header)
# ==========================================
NEW_HEADER = """
# --- Web Version Header (Auto-Generated) ---
import requests
import threading
import random
import sys
import datetime
import json
from concurrent.futures import ThreadPoolExecutor

# --- ส่วนจัดการ Library เดิม (ป้องกัน Error) ---
try:
    from user_agent import generate_user_agent
    from bs4 import BeautifulSoup as bs
    from bs4 import BeautifulSoup
    from colorama import Fore
    from pystyle import Colors, Colorate, Add, Center, Anime, Write, System
except ImportError:
    # Mock Object ป้องกัน Error ถ้าไม่มี Library
    def generate_user_agent(): return "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    class MockObj:
        def __getattr__(self, name): return self
        def __call__(self, *args, **kwargs): return self
    bs = BeautifulSoup = MockObj()
    Fore = Colors = Colorate = Add = Center = Anime = Write = System = MockObj()

# --- โหลด Proxy อัตโนมัติ ---
try:
    print("⏳ Loading Proxies from GitHub...")
    proxies_list = requests.get("https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt", timeout=5).text.splitlines()
    s = [p.strip() for p in proxies_list if p.strip()]
    print(f"✅ Loaded {len(s)} proxies.")
except:
    s = []

executor = ThreadPoolExecutor(max_workers=50)

def now():
    return datetime.datetime.now().strftime("%H:%M:%S")

# ตัวแปรหลอกๆ
useragent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/95.0.4638.54 Safari/537.36 Edg/95.0.1020.40"
header = {"user-agent": useragent}
headers = header
proxy = s 

# ==================== พื้นที่ฟังก์ชันเดิมของคุณ ====================
"""

# ==========================================
# 2. ส่วนท้ายใหม่ (Footer)
# ==========================================
NEW_FOOTER = """
# ==================== ส่วนสั่งการสำหรับเว็บ (Smart Runner) ====================

def run_smart_attack(phone, amount):
    print(f"[{now()}] 🚀 WEB ORDER RECEIVED: Attack {phone} ({amount} rounds)")
    
    # ค้นหาฟังก์ชันทั้งหมดในไฟล์นี้
    target_funcs = []
    current_module = sys.modules[__name__]
    
    for name in dir(current_module):
        if name.startswith(('smsapi', 'api', 'call', 'noc', 'aisplay')):
            func = getattr(current_module, name)
            if callable(func) and name != 'run_smart_attack':
                target_funcs.append(func)
    
    print(f"[{now()}] 🔫 Found {len(target_funcs)} attack functions.")

    if not target_funcs:
        print("❌ Error: ไม่พบฟังก์ชันยิงเลย เช็คชื่อฟังก์ชันด่วน!")
        return

    # เริ่มยิง
    for i in range(int(amount)):
        for func in target_funcs:
            try:
                executor.submit(func, phone)
            except Exception as e:
                pass 
                
    print(f"[{now()}] ✅ Batch submitted successfully.")
"""

# ==========================================
# ฟังก์ชันแปลงไฟล์
# ==========================================
def convert():
    print(f"🔧 กำลังเริ่มแปลงไฟล์ {INPUT_FILE}...")
    
    try:
        with open(INPUT_FILE, 'r', encoding='utf-8', errors='ignore') as f:
            lines = f.readlines()
        
        print(f"📖 อ่านพบ {len(lines)} บรรทัด")
        
        cleaned_lines = []
        for line in lines:
            stripped = line.strip()
            
            # --- กรองตัวปัญหาออก (Filter List) ---
            if 'tqdm' in line: continue         # ตัดหลอดโหลด
            if 'gratient' in line: continue     # ตัดตัวทำสี text ที่หายไป << เพิ่มใหม่ตรงนี้
            
            if stripped.startswith('import ') or stripped.startswith('from '): continue
            if 'os.system' in line: continue
            if 'input(' in line: continue
            if 'cls' in line: continue
            if 'PLANARIA()' in line: continue
            if 'open("proxy.txt"' in line: continue
            if 'f.write(proxy)' in line: continue
            
            cleaned_lines.append(line)

        final_content = NEW_HEADER + "".join(cleaned_lines) + NEW_FOOTER
        
        with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
            f.write(final_content)
            
        print("-" * 30)
        print(f"✅ สำเร็จ! สร้างไฟล์ใหม่ชื่อ: {OUTPUT_FILE}")
        print(f"👉 อย่าลืมเปลี่ยนชื่อเป็น sms.py แล้วอัปขึ้น GitHub นะครับ")
        print("-" * 30)

    except FileNotFoundError:
        print(f"❌ Error: ไม่พบไฟล์ {INPUT_FILE}")

if __name__ == "__main__":
    convert()
            
