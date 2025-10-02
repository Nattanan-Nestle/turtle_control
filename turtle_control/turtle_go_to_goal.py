#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
import math

class TurtleController(Node):
    def __init__(self):
        super().__init__('turtle_controller')
        self.publisher_ = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.subscription = self.create_subscription(Pose, '/turtle1/pose', self.pose_callback, 10)
        self.pose = Pose()
        self.goal_x = 5.0
        self.goal_y = 5.0
        self.timer = self.create_timer(0.1, self.move_to_goal)

    def pose_callback(self, msg):
        self.pose = msg

    def move_to_goal(self):
        vel_msg = Twist()

        # คำนวณระยะและมุมไปยังเป้าหมาย
        dx = self.goal_x - self.pose.x
        dy = self.goal_y - self.pose.y
        distance = math.sqrt(dx**2 + dy**2)
        angle_to_goal = math.atan2(dy, dx)

        # คำนวณความต่างมุม
        angle_diff = angle_to_goal - self.pose.theta
        angle_diff = math.atan2(math.sin(angle_diff), math.cos(angle_diff))  # normalize -pi..pi

        if distance > 0.1:  # ถ้ายังไม่ถึงเป้า
            if abs(angle_diff) > 0.1:
                vel_msg.angular.z = 2.0 * angle_diff
            else:
                vel_msg.linear.x = 1.5 * distance
        else:
            vel_msg.linear.x = 0.0
            vel_msg.angular.z = 0.0
            self.get_logger().info("Goal reached!")

        self.publisher_.publish(vel_msg)

def main(args=None):
    rclpy.init(args=args)
    node = TurtleController()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
