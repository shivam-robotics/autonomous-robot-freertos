import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
from std_msgs.msg import Float32MultiArray
from std_msgs.msg import String
import numpy as np

class Subscriber(Node):
    def __init__(self):
        super().__init__('decision_node')
        self.subscription = self.create_subscription(
            Float32,
            'Data_process', 
            self.listen,
            10
        )
        self.subscription
        self.publis1 = self.create_publisher(Float32MultiArray , 'robot_command',10)
        self.publis = self.create_publisher(String , 'robot_hardware',10)
    
    def listen(self,msg):
        self.get_logger().info(f'Data imported {msg.data :.2f}')
        a_msg = Float32MultiArray()
        b_msg = String()
        if msg.data < 20:
            self.get_logger().info("STOP")
            a_msg.data =[0.0,0.0,0.0]
            b_msg.data = "STOP"
            self.publis1.publish(a_msg)
            self.publis.publish(b_msg)
        elif msg.data >20 and msg.data <50 :
            self.get_logger().info("SLOW DOWN")
            a_msg.data = [0.2,0.0,0.0]
            b_msg.data = "SLOW DOWN"
            self.publis.publish(b_msg)
            self.publis1.publish(a_msg)
        else :
            self.get_logger().info("GO")
            a_msg.data = [0.5,0.0,0.0]
            b_msg.data = "GO"
            self.publis.publish(b_msg)
            self.publis1.publish(a_msg)

def main(args =None):
    rclpy.init(args =args)
    node = Subscriber()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
            

