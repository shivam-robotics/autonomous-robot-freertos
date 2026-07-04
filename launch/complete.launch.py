# combined_launch.py
from launch import LaunchDescription
from launch_ros.actions import Node
import os
from ament_index_python import get_package_share_directory

def generate_launch_description():
    package_name = 'robot'
    urdf_file_path = os.path.join(
        get_package_share_directory(package_name),
        'urdf',
        'my_robot.urdf'
    )
    
    with open(urdf_file_path, 'r') as xml_file:
        robot_xml_string = xml_file.read()
    
    # Pipeline nodes
    udp_receiver_node = Node(
        package='robot',
        executable='udp_receiver',
        name='udp_receiver_node'
    )
    
    subscriber1_node = Node(
        package='robot',
        executable='listener',
        name='subscriber1_node'
    )
    
    subscriber2_node = Node(
        package='robot',
        executable='decision',
        name='subscriber2_node'
    )
    
    # CRITICAL: Robot calculation node (publishes joint_states + transforms)
    subscriber3_node = Node(
        package='robot',
        executable='robo',
        name='subscriber3_node'
    )

    # The udp transmission node that sends data back to the ESP32
    udp_transmitter = Node(
        package='robot',
        executable='last',
        name='udp_transmitter'
    )
    
    # Visualization nodes
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{'robot_description': robot_xml_string}]
    )
    
    rviz_node = Node(
        package='rviz2',
        executable='rviz2'
    )
    
    return LaunchDescription([
        # Pipeline
        udp_receiver_node,
        subscriber1_node,
        subscriber2_node,
        subscriber3_node,  # This publishes joint_states + odom → base_link
        # Visualization
        robot_state_publisher_node,
        rviz_node,
        udp_transmitter])