import pika, json

si_so = {}
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()
channel.exchange_declare(exchange='dang_ky_mon', exchange_type='fanout', durable=True)
channel.queue_declare(queue='queue_thong_ke', durable=True)
channel.queue_bind(exchange='dang_ky_mon', queue='queue_thong_ke')

def callback(ch, method, properties, body):
    data = json.loads(body)
    mon = data['ma_mon']
    si_so[mon] = si_so.get(mon, 0) + 1
    print(f"[Thống kê] Môn {mon} hiện có {si_so[mon]} SV đăng ký")
    ch.basic_ack(delivery_tag=method.delivery_tag)

channel.basic_consume(queue='queue_thong_ke', on_message_callback=callback)
print("[Thống kê] Đang chờ thông báo...")
channel.start_consuming()