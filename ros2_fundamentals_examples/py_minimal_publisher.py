#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalPublisher(Node):
    def __init__(self) -> None:
        super().__init__("minimal_py_publisher")
        self.publisher_ = self.create_publisher(
            String,
            "/py_example_topic",
            10,
        )

        timer_period = 0.5
        self.timer = self.create_timer(
            timer_period,
            self.timer_callback,
        )

        self.i = 0

    def timer_callback(self) -> None:
        msg = String()
        msg.data = "Hello World: %d" % self.i
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.data)
        self.i += 1


def main(args=None) -> None:
    rclpy.init(args=args)
    minimal_py_publisher = MinimalPublisher()
    try:
        rclpy.spin(minimal_py_publisher)
    except KeyboardInterrupt:
        pass
    finally:
        minimal_py_publisher.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()