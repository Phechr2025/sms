from flask import Flask, render_template, request, jsonify
import sms
import threading

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/attack', methods=['POST'])
def start_attack():
    data = request.json
    phone = data.get('phone')
    amount = data.get('amount')

    if not phone or not amount:
        return jsonify({'status': 'error', 'message': 'กรุณากรอกข้อมูลให้ครบ'}), 400

    try:
        amt = int(amount)
        if amt > 200: return jsonify({'status': 'error', 'message': 'Max 200 rounds'}), 400
        
        # เรียกฟังก์ชัน Smart Runner ที่เราเพิ่งเติมท้ายไฟล์ sms.py
        threading.Thread(target=sms.run_smart_attack, args=(phone, amt)).start()
        
        return jsonify({'status': 'success', 'message': f'Server accepted: {phone} x {amt}'})
    except:
        return jsonify({'status': 'error', 'message': 'Invalid Input'}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
                                      
