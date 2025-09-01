from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(package='py_pubsub', executable='sensor_node', output='screen'),
        Node(package='py_pubsub', executable='filter_node', output='screen'),
        Node(package='py_pubsub', executable='planner_node', output='screen'),
        Node(package='py_pubsub', executable='controller_node', output='screen'),
        Node(package='py_pubsub', executable='logger_node', output='screen'),
    ])
