from flask import Flask, render_template, request, jsonify
import sms  # เรียกใช้ไฟล์ sms.py ที่เราแก้ไขกันก่อนหน้านี้
import threading

app = Flask(__name__)

# Route สำหรับหน้าแรก (โหลดไฟล์ index.html)
@app.route('/')
def index():
    return render_template('index.html')

# API สำหรับรับคำสั่งยิงจากหน้าเว็บ
@app.route('/api/attack', methods=['POST'])
def attack():
    # รับข้อมูล JSON จากหน้าเว็บ
    data = request.json
    phone = data.get('phone')
    amount = data.get('amount')

    # ตรวจสอบว่ากรอกข้อมูลครบไหม
    if not phone or not amount:
        return jsonify({'status': 'error', 'message': 'กรุณากรอกเบอร์โทรและจำนวนให้ครบถ้วน'}), 400

    try:
        amt = int(amount)
        
        # ป้องกันการกรอกตัวเลขติดลบ หรือใส่มาเยอะเกินไปจน Server ค้าง (Render Free Tier รับภาระหนักไม่ได้)
        if amt < 1:
            return jsonify({'status': 'error', 'message': 'จำนวนต้องมากกว่า 0'}), 400
        if amt > 200: 
            return jsonify({'status': 'error', 'message': 'จำกัดสูงสุด 200 รอบต่อครั้ง (เพื่อความเสถียร)'}), 400
            
        # สั่งให้ sms.py ทำงานใน Background Thread (แยกการทำงานออกมา ไม่ให้หน้าเว็บหมุนค้าง)
        # เราเรียกฟังก์ชัน run_smart_attack ที่เราสร้างไว้ท้ายไฟล์ sms.py
        threading.Thread(target=sms.run_smart_attack, args=(phone, amt)).start()
        
        # ส่งข้อความตอบกลับไปที่หน้าเว็บว่ารับงานแล้ว
        return jsonify({
            'status': 'success', 
            'message': f'Server รับคำสั่งเรียบร้อย: กำลังดำเนินการส่งไปที่ {phone} จำนวน {amt} รอบ'
        })

    except ValueError:
        return jsonify({'status': 'error', 'message': 'จำนวนต้องเป็นตัวเลขเท่านั้น'}), 400
    except Exception as e:
        return jsonify({'status': 'error', 'message': f'Server Error: {str(e)}'}), 500

if __name__ == '__main__':
    # รัน Server
    app.run(host='0.0.0.0', port=5000)
