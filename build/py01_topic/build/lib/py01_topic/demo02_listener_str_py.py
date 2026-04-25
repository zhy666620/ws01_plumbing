"""  
    需求：以某个固定频率发送文本“hello world!”，文本后缀编号，每发送一条消息，编号递增1。
    步骤：
        1.导包；
        2.初始化 ROS2 客户端；
        3.定义节点类；
            3-1.创建发布方；
            3-2.创建定时器；
            3-3.组织消息并发布。
        4.调用spin函数，并传入节点对象；
        5.释放资源。
"""
#1.导包：
import rclpy
from rclpy.node import Node

#3.自定义节点类
class Listener(Node):
    def __init__(self):
        super().__init__("listener_node_py")
        self.get_logger().info("订阅方创建了(python)!")
def main():
    2.#初始化ros2客户端；
    rclpy.init()
    #4.调用spain函数，并传入节点对象:
    rclpy.spin(Listener())
    #5.资源释放
    rclpy.shutdown()
if __name__ == '__main__':
    main()