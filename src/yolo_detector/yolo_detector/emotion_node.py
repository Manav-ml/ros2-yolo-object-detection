import rclpy
from rclpy.node import Node

from sensor_msgs.msg import Image
from cv_bridge import CvBridge

import cv2
from deepface import DeepFace


class EmotionNode(Node):

    def __init__(self):
        super().__init__("emotion_detector")

        self.bridge = CvBridge()

        self.subscription = self.create_subscription(
            Image,
            "/image_raw",
            self.image_callback,
            10
        )

        self.get_logger().info("Emotion Detector Node Started")

    def image_callback(self, msg):

        frame = self.bridge.imgmsg_to_cv2(msg, desired_encoding="bgr8")

        try:
            results = DeepFace.analyze(
                frame,
                actions=["emotion"],
                enforce_detection=False
            )

            if isinstance(results, list):
                results = results[0]

            emotion = results["dominant_emotion"]

            region = results["region"]

            x = region["x"]
            y = region["y"]
            w = region["w"]
            h = region["h"]

            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                emotion,
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 0, 255),
                2
            )

        except Exception:
            pass

        cv2.imshow("Emotion Recognition", frame)
        cv2.waitKey(1)


def main(args=None):

    rclpy.init(args=args)

    node = EmotionNode()

    rclpy.spin(node)

    node.destroy_node()

    cv2.destroyAllWindows()

    rclpy.shutdown()


if __name__ == "__main__":
    main()
