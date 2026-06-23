#!/usr/bin/env python3

import pytest
import rclpy
from std_msgs.msg import String

from ros2_fundamentals_examples.py_minimal_publisher import MinimalPublisher


def test_publisher_creation() -> None:
    rclpy.init()
    try:
        node = MinimalPublisher()
        assert node.get_name() == "minimal_py_publisher"
        assert hasattr(node, "publisher_")
        assert node.publisher_.topic_name == "/py_example_topic"
        node.destroy_node()
    finally:
        rclpy.shutdown()


def test_message_counter() -> None:
    rclpy.init()
    try:
        node = MinimalPublisher()
        initial_count = node.i
        node.timer_callback()
        assert node.i == initial_count + 1
        node.destroy_node()
    finally:
        rclpy.shutdown()


def test_message_content() -> None:
    rclpy.init()
    try:
        node = MinimalPublisher()
        node.i = 5
        message = String()
        message.data = f"Hello World: {node.i}"
        assert message.data == "Hello World: 5"
        node.destroy_node()
    finally:
        rclpy.shutdown()


if __name__ == "__main__":
    pytest.main(["-v"])