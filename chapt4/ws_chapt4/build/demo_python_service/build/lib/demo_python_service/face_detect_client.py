import rclpy
from rclpy.node import Node
from chapt4_interfaces.srv import FaceDetector
import face_recognition
import cv2
from ament_index_python.packages import get_package_share_directory
from  cv_bridge import CvBridge
import time


class FaceDetectClientNode(Node):
    def __init__(self):
        super().__init__("face_detect_node")
        self.bridge = CvBridge()
        self.number_of_times_to_upsample = 1
        self.model = "hog"
        self.default_image_path = '/home/he2700/ros2/chapt4/ws_chapt4/install/demo_python_service/share/demo_python_service/resource/test1.jpg'
        self.client_ = self.create_client(FaceDetector, "face_detect")
        self.image = cv2.imread(self.default_image_path)

    def send_request(self):
        while self.client_.wait_for_service(timeout_sec=1.0) is False:
            self.get_logger().info("Waiting for service")
        request = FaceDetector.Request()
        request.image = self.bridge.cv2_to_imgmsg(self.image)
        future = self.client_.call_async(request)
        rclpy.spin_until_future_complete(self, future)
        response = future.result()
        self.get_logger().info(f"request received, number of faces: {response.number}\n time cost: {response.use_time}")
        self.show_response(response)

    def show_response(self, response):
        for i in range(response.number):
            top = response.top[i]
            right = response.right[i]
            bottom = response.bottom[i]
            left = response.left[i]
            cv2.rectangle(self.image, (left,top), (right, bottom), (255, 0, 0), 4)

        cv2.imshow("Face Detect Result", self.image)
        cv2.waitKey(0)

def main():
    rclpy.init()
    node = FaceDetectClientNode()
    node.send_request()
    rclpy.spin(node)
    rclpy.shutdown()
