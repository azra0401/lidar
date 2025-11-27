import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan

class LidarReader(Node):
    def __init__(self):
        super().__init__('lidar_reader')
        self.subscription = self.create_subscription(
            LaserScan,
            '/scan',
            self.scan_callback,
            10)
        self.get_logger().info()

    def scan_callback(self, msg):
        min_distance = min(msg.ranges)
        self.get_logger().info(f"En yakın engel: {min_distance:.2f} metre")

def main(args=None):
        rclpy.init(args=args)
        node = LidarReader()
        rclpy.spin(node)
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
