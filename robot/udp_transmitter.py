import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
from std_msgs.msg import String
from std_msgs.msg import Int32
import socket

ESP32_ip = '10.159.9.119'  # Replace with your ESP32's IP address
ESP32_port = 5008
class last(Node):
    def __init__(self):
        super().__init__('last')
        self.subs = self.create_subscription(
            String,
            'robot_hardware',
            self.listener,
            10
        )
        self.subs
        self.socket_= socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.get_logger().info("UDP node created")
    def listener(self,msg):
        self.get_logger().info(f'Robot hardware status: {msg.data}')
        pwm_value = 0
        data_packet = 0
        if msg.data == "STOP":
            pwm_value = 0
            data_packet =bytes([pwm_value])
            self.socket_.sendto(data_packet, (ESP32_ip, ESP32_port))
        elif msg.data == "SLOW DOWN":
            pwm_value = 128
            data_packet = bytes([pwm_value])
            self.socket_.sendto(data_packet, (ESP32_ip, ESP32_port))
        else :
            pwm_value = 255
            data_packet = bytes([pwm_value])
            self.socket_.sendto(data_packet, (ESP32_ip, ESP32_port))

def main(args=None):
    rclpy.init(args=args)
    node = last()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()    

if __name__ == '__main__':
    main()