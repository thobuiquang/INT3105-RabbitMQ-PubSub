import pika, json

thoi_khoa_bieu = {}

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()
channel.exchange_declare(exchange='dang_ky_mon', exchange_type='fanout', durable=True)
channel.queue_declare(queue='queue_tkb', durable=True)
channel.queue_bind(exchange='dang_ky_mon', queue='queue_tkb')

def callback(ch, method, properties, body):
    data = json.loads(body)
    ma_sv = data['ma_sv']
    ma_mon = data['ma_mon']

    if ma_sv not in thoi_khoa_bieu:
        thoi_khoa_bieu[ma_sv] = []
    if ma_mon not in thoi_khoa_bieu[ma_sv]:
        thoi_khoa_bieu[ma_sv].append(ma_mon)

    print(f"[Thời khóa biểu] Đã thêm môn {ma_mon}. Danh sách môn của SV {ma_sv}: {thoi_khoa_bieu[ma_sv]}")
    ch.basic_ack(delivery_tag=method.delivery_tag)

channel.basic_consume(queue='queue_tkb', on_message_callback=callback)
print("[Thời khóa biểu] Đang chờ thông báo...")
channel.start_consuming()