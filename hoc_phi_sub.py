import pika, json

DON_GIA = 500000
tong_tien = {}
da_xu_ly = set()

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()
channel.exchange_declare(exchange='dang_ky_mon', exchange_type='fanout', durable=True)
channel.queue_declare(queue='queue_hoc_phi', durable=True)
channel.queue_bind(exchange='dang_ky_mon', queue='queue_hoc_phi')

def callback(ch, method, properties, body):
    data = json.loads(body)
    ma_tb = data['ma_thong_bao']
    ma_sv = data['ma_sv']
    tien_mon = data['so_tin_chi'] * DON_GIA

    if ma_tb in da_xu_ly:
        print(f"[Học phí] BỎ QUA thông báo trùng {ma_tb} của SV {ma_sv}!")
    else:
        da_xu_ly.add(ma_tb)
        tong_tien[ma_sv] = tong_tien.get(ma_sv, 0) + tien_mon
        print(f"[Học phí] +{tien_mon:,}đ cho SV {ma_sv} (Môn {data['ma_mon']}). Tổng học phí: {tong_tien[ma_sv]:,}đ")

    ch.basic_ack(delivery_tag=method.delivery_tag)

channel.basic_consume(queue='queue_hoc_phi', on_message_callback=callback)
print("[Học phí] Đang chờ thông báo...")
channel.start_consuming()