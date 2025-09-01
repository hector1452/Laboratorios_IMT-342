import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped, Twist
import math

class PlannerNode(Node):
    def __init__(self):
        super().__init__('planner_node')
        self.sub = self.create_subscription(PoseStamped, '/pose_filtered', self.pose_cb, 10)
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)

        self.safe_distance = 0.5  # m

    def pose_cb(self, msg):
        x = msg.pose.position.x
        y = msg.pose.position.y
        dist = math.hypot(x, y)

        cmd = Twist()
        if dist < self.safe_distance:
            cmd.linear.x = 0.0
            cmd.angular.z = 0.5
            self.get_logger().info(f"⚠️ Obstáculo cerca ({dist:.2f} m). Girando…")
        else:
            cmd.linear.x = 0.5
            cmd.angular.z = 0.0
            self.get_logger().info(f"✔️ Avanzando ({dist:.2f} m libre).")

        self.pub.publish(cmd)

def main(args=None):
    rclpy.init(args=args)
    node = PlannerNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
