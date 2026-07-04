import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray
from geometry_msgs.msg import TransformStamped
from sensor_msgs.msg import JointState
from tf2_ros import TransformBroadcaster

class RobotCalculation(Node):
    def __init__(self):
        super().__init__('robot_calculation_node')
        
        # Internal State Variables
        self.current_speed = 0.0
        self.current_position = 0.0
        self.wheel_rotation = 0.0
        self.last_update_time = self.get_clock().now()
        
        # Subscriber to Decision Pipeline
        self.subscription = self.create_subscription(
            Float32MultiArray,
            'robot_command',
            self.listener_callback,
            10
        )
        
        # Publishers & Broadcasters for RViz2
        self.joint_publisher = self.create_publisher(JointState, 'joint_states', 10)
        self.tf_broadcaster = TransformBroadcaster(self)
        
        # Initialization of standard data containers
        self.joint_msg = JointState()
        self.transform_msg = TransformStamped()
        
        # Execution Loop (Runs at 20Hz)
        self.timer_period = 0.05
        self.timer_movement = self.create_timer(self.timer_period, self.update_robot_status)
    
    def listener_callback(self, msg):
        if len(msg.data) > 0:
            self.current_speed = msg.data[0]
            self.get_logger().info(f'Target speed updated: {self.current_speed} m/s')
        else:
            self.get_logger().warn('Received empty command array.')
            
    def update_robot_status(self):
        # 1. CRITICAL SYNC STEP: Capture time exactly once for this cycle
        time_now = self.get_clock().now()
        time_message_format = time_now.to_msg()
        
        # 2. Calculate Precise Time Passed (dt)
        time_elapsed = (time_now - self.last_update_time).nanoseconds / 1e9
        self.last_update_time = time_now

        # 3. Kinematic Math Calculations
        self.current_position += self.current_speed * time_elapsed
        self.wheel_rotation += (self.current_speed / 0.2) * time_elapsed

        # 4. Package and Broadcast Wheel Rotations
        self.joint_msg.header.stamp = time_message_format
        self.joint_msg.name = ['body_to_wheel1', 'body_to_wheel2']
        self.joint_msg.position = [self.wheel_rotation, self.wheel_rotation]
        self.joint_publisher.publish(self.joint_msg)

        # 5. Package and Broadcast Body Position
        self.transform_msg.header.stamp = time_message_format
        self.transform_msg.header.frame_id = 'odom'
        self.transform_msg.child_frame_id = 'base_link'
        
        # Translation Coordinates
        self.transform_msg.transform.translation.x = self.current_position
        self.transform_msg.transform.translation.y = 0.0
        self.transform_msg.transform.translation.z = 0.0
        
        # Neutral Facing Orientation (Quaternion)
        self.transform_msg.transform.rotation.x = 0.0
        self.transform_msg.transform.rotation.y = 0.0
        self.transform_msg.transform.rotation.z = 0.0
        self.transform_msg.transform.rotation.w = 1.0
        
        # Fire transform out to the ROS 2 Network
        self.tf_broadcaster.sendTransform(self.transform_msg)


def main(args=None):
    rclpy.init(args=args)
    node = RobotCalculation()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
