#!/usr/bin/env python3
import socket
import struct
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class UDPReceiver(Node):
    def __init__(self):
        super().__init__('udp_receiver')
        self.publisher_ = self.create_publisher(Float32, 'sensor_data', 10)
        self.udp_ip = "0.0.0.0"
        self.udp_port = 5005
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.bind((self.udp_ip, self.udp_port))
        self.sock.setblocking(False)

        self.timer = self.create_timer(0.1, self.receive_data)

    def receive_data(self):
        try:
            data, addr = self.sock.recvfrom(4)
            data_x = struct.unpack('<f', data)[0]
            msg = Float32()
            msg.data = data_x
            self.publisher_.publish(msg)
            self.get_logger().info(f"Received data: {data_x:.2f}")
        except BlockingIOError:
            pass

def main(args=None):
    rclpy.init(args=args)
    node = UDPReceiver()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()

