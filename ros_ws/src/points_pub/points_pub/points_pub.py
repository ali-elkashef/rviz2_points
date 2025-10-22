import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PointStamped

class PointPublisher(Node):
    def __init__(self):
        super().__init__('point_publisher')
        self.pub1 = self.create_publisher(PointStamped, 'point1', 10)
        self.pub2 = self.create_publisher(PointStamped, 'point2', 10)
        self.timer = self.create_timer(1.0, self.publish_points)

    def publish_points(self):
        p1 = PointStamped()
        p1.header.frame_id = 'map'
        p1.point.x, p1.point.y, p1.point.z = 1.0, 2.0, 0.0

        p2 = PointStamped()
        p2.header.frame_id = 'map'
        p2.point.x, p2.point.y, p2.point.z = 3.0, 1.0, 0.0

        self.pub1.publish(p1)
        self.pub2.publish(p2)

        self.get_logger().info('Points published successfully')

def main(args=None):
    rclpy.init(args=args)
    node = PointPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
