import pika, json

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()
channel.exchange_declare(exchange='dang_ky_mon', exchange_type='fanout', durable=True)
channel.queue_declare(queue='queue_email', durable=True)
channel.queue_bind(exchange='dang_ky_mon', queue='queue_email')

def callback(ch, method, properties, body):
    data = json.loads(body)
    print(f"[Email] Đã gửi email xác nhận cho SV {data['ma_sv']} - Môn {data['ma_mon']} (Mã TB: {data['ma_thong_bao']})")
    ch.basic_ack(delivery_tag=method.delivery_tag)

channel.basic_consume(queue='queue_email', on_message_callback=callback)
print("[Email] Đang chờ thông báo...")
channel.start_consuming()