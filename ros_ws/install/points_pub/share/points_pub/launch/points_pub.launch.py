from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='points_pub',
            executable='points_pub',
            name='points_pub',
            output='screen'
        ),
    ])
