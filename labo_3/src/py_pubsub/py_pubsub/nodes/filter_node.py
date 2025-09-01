import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from collections import deque
import numpy as np

class FilterNode(Node):
    def __init__(self):
        super().__init__('filter_node')
        self.sub = self.create_subscription(PoseStamped, '/pose', self.listener_cb, 10)
        self.pub = self.create_publisher(PoseStamped, '/pose_filtered', 10)

        self.window_size = 5
        self.buffer_x = deque(maxlen=self.window_size)
        self.buffer_y = deque(maxlen=self.window_size)

    def listener_cb(self, msg):
        self.buffer_x.append(msg.pose.position.x)
        self.buffer_y.append(msg.pose.position.y)

        if len(self.buffer_x) == self.window_size:
            filt_x = float(np.mean(self.buffer_x))
            filt_y = float(np.mean(self.buffer_y))
            msg.pose.position.x = filt_x
            msg.pose.position.y = filt_y
            self.pub.publish(msg)
            self.get_logger().info(f"Pose filtrada: x={filt_x:.2f}, y={filt_y:.2f}")

def main(args=None):
    rclpy.init(args=args)
    node = FilterNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
