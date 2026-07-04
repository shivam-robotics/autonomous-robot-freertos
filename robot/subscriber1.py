import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import numpy as np

class SimpleSubscriber(Node):
    def __init__(self):
        super().__init__('subscription_node')
        self.data_history = []
        self.filterout = []
        # Create a subscription to the 'Data' topic
        self.subscription = self.create_subscription(
            Float32,
            'sensor_data',
            self.listener_callback,
            10
        )
        self.subscription
        # Create a publisher to the topic 'Data'
        self.pub = self.create_publisher(Float32,'Data_process',10)


    def listener_callback(self,msg):
        #this function runs everytime when a new message arrives
        self.get_logger().info(f'I heard : {msg.data :2f}')
        if msg.data <2 :
            pass
        elif msg.data > 400:
            pass
        else:
            self.data_history.append(msg.data)
            self.data_history = self.data_history[-10:]

        if len(self.data_history) >= 3:
            self.average = np.mean(self.data_history)
            self.get_logger().info(f'average value of current 10 elements : {self.average}')
            avg_msg = Float32()
            avg_msg.data = float(self.average)
            self.pub.publish(avg_msg)
            self.filterout.append(self.average)
         
   




def main(args = None):
    rclpy.init(args=args)
    node = SimpleSubscriber()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()