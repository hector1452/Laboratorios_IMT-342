import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist, PoseStamped
import math

class ControllerNode(Node):
    def __init__(self):
        super().__init__('controller_node')
        self.sub = self.create_subscription(Twist, '/cmd_vel', self.cmd_cb, 10)
        self.pub = self.create_publisher(PoseStamped, '/pose_feedback', 10)

        self.x = 0.0
        self.y = 0.0
        self.theta = 0.0
        self.v = 0.0
        self.w = 0.0

        self.dt = 0.1
        self.timer = self.create_timer(self.dt, self.publish_pose)

    def cmd_cb(self, msg):
        self.v = msg.linear.x
        self.w = msg.angular.z

    def publish_pose(self):
        self.theta += self.w * self.dt
        self.x += self.v * math.cos(self.theta) * self.dt
        self.y += self.v * math.sin(self.theta) * self.dt

        msg = PoseStamped()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.pose.position.x = float(self.x)
        msg.pose.position.y = float(self.y)
        self.pub.publish(msg)
        self.get_logger().info(f"Pose feedback: x={self.x:.2f}, y={self.y:.2f}, θ={self.theta:.2f}")

def main(args=None):
    rclpy.init(args=args)
    node = ControllerNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
