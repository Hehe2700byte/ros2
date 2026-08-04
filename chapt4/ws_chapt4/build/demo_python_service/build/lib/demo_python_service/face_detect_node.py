import rclpy
from rclpy.node import Node
from chapt4_interfaces.srv import FaceDetector
import face_recognition
import cv2
from ament_index_python.packages import get_package_share_directory
from  cv_bridge import CvBridge
import time


class FaceDetectNode(Node):
    def __init__(self):
        super().__init__("face_detect_node")
        self.service_ = self.create_service(FaceDetector, "face_detect", self.detect_face_callback)
        self.bridge = CvBridge()
        self.number_of_times_to_upsample = 1
        self.model = "hog"
        self.default_image_path = '/home/he2700/ros2/chapt4/ws_chapt4/install/demo_python_service/share/demo_python_service/resource/default.jpg'

    def detect_face_callback(self, request, response):
        if request.image.data:
            cv_image = self.bridge.imgmsg_to_cv2(request.image)
        else:
            cv_image = cv2.imread(self.default_image_path)
            self.get_logger().info("No image loaded, use default image")
        start_time = time.time()
        self.get_logger().info("loading finished, start detection")

        face_locations = face_recognition.face_locations(cv_image, number_of_times_to_upsample=1, model='hog')
        response.use_time = time.time() - start_time
        response.number = len(face_locations)
        for top,right,bottom,left in face_locations:
            response.top.append(top)
            response.right.append(right)
            response.bottom.append(bottom)
            response.left.append(left)


        return response


def main():
    rclpy.init()
    node = FaceDetectNode()
    rclpy.spin(node)
    rclpy.shutdown()
