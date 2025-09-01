import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist, PoseStamped
import csv

class LoggerNode(Node):
    def __init__(self):
        super().__init__('logger_node')
        self.sub_cmd = self.create_subscription(Twist, '/cmd_vel', self.cmd_cb, 10)
        self.sub_pose = self.create_subscription(PoseStamped, '/pose_feedback', self.pose_cb, 10)

        self.filename = "log_data.csv"
        self.file = open(self.filename, 'w', newline='')
        self.writer = csv.writer(self.file)
        self.writer.writerow(["time_sec", "cmd_linear_x", "cmd_angular_z", "pose_x", "pose_y"])

        self.last_cmd = (0.0, 0.0)

    def cmd_cb(self, msg):
        self.last_cmd = (msg.linear.x, msg.angular.z)

    def pose_cb(self, msg):
        t = msg.header.stamp.sec + msg.header.stamp.nanosec * 1e-9
        row = [t, self.last_cmd[0], self.last_cmd[1], msg.pose.position.x, msg.pose.position.y]
        self.writer.writerow(row)
        self.get_logger().info(f"Registrado: {row}")

    def destroy_node(self):
        try:
            self.file.close()
        finally:
            super().destroy_node()

def main(args=None):
    rclpy.init(args=args)
    node = LoggerNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
