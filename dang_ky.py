import pika, json, uuid

def gui_thong_bao(payload):
    connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
    channel = connection.channel()
    channel.exchange_declare(exchange='dang_ky_mon', exchange_type='fanout', durable=True)
    channel.basic_publish(
        exchange='dang_ky_mon',
        routing_key='',
        body=json.dumps(payload),
        properties=pika.BasicProperties(delivery_mode=2)
    )
    connection.close()

tin_nhan_cu = None

while True:
    print("\n--- HỆ THỐNG ĐĂNG KÝ MÔN ---")
    print("1. Đăng ký môn mới")
    print("2. Gửi lại thông báo cũ (Test gửi trùng)")
    print("0. Thoát")
    chon = input("Chọn chức năng: ")

    if chon == '1':
        ma_sv = input("Nhập mã SV (VD: SV01): ")
        ma_mon = input("Nhập mã môn (VD: INT3306): ")
        so_tin_chi = int(input("Nhập số tín chỉ (VD: 3): "))
        
        payload = {
            "ma_thong_bao": str(uuid.uuid4())[:8],
            "ma_sv": ma_sv,
            "ma_mon": ma_mon,
            "so_tin_chi": so_tin_chi
        }
        tin_nhan_cu = payload
        gui_thong_bao(payload)
        print(f"[Đăng ký] Đã phát thông báo: {payload}")

    elif chon == '2':
        if tin_nhan_cu is None:
            print("Chưa có thông báo cũ nào để gửi lại!")
        else:
            gui_thong_bao(tin_nhan_cu)
            print(f"[Đăng ký] ĐÃ GỬI LẠI thông báo cũ: {tin_nhan_cu}")

    elif chon == '0':
        break