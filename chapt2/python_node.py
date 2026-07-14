import rclpy

from rclpy.node import Node

def main():
    rclpy.init()
    node = Node("python_node")
    node.get_logger().info("hello pythonnode")
    node.get_logger().warn("hello pythonnode")
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()