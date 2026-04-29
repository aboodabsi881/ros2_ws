import rclpy    # Imports ROS 2 Python library.
from rclpy.node import Node  # Import Node class: Every ROS node must inherit from this.
from std_msgs.msg import String  #Import message type.

class Talker(Node):
    """Create class named Talker ,It inherits from Node.This makes it a ROS node"""

    def __init__(self):  # Constructor.
        super().__init__('talker')
        self.publisher_ = self.create_publisher(String, 'chatter', 10) 
        self.timer = self.create_timer(1.0, self.publish_message)
        self.get_logger().info('Talker node started')

    def publish_message(self):
        msg = String()
        msg.data = 'Hello ROS 2'
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: {msg.data}')

def main():
    rclpy.init()
    node = Talker()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()