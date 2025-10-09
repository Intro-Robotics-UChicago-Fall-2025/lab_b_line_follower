import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from geometry_msgs.msg import Twist
import cv2
import cv_bridge
import numpy as np
import os

class LineFollower(Node):

    def __init__(self):
        super().__init__('line_follower')

        # get the ROS_DOMAIN_ID aka robot number
        ros_domain_id = os.getenv("ROS_DOMAIN_ID")
        if (int(ros_domain_id)< 10):
            ros_domain_id = "0" + ros_domain_id
        self.get_logger().info(f'ROS_DOMAIN_ID: {ros_domain_id}')

        # set up ROS / OpenCV bridge
        self.bridge = cv_bridge.CvBridge()

        # initialize the debugging window
        cv2.namedWindow("window", 1)

        # subscribe to the robot's RGB camera data stream
        self.image_sub = self.create_subscription(
            Image,
            f'/tb{ros_domain_id}/oakd/rgb/preview/image_raw',
            self.image_callback,
            10
        )

        # TODO: set up cmd_vel publisher

    def image_callback(self, msg):
        # converts the incoming ROS message to OpenCV format and HSV
        image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

        # TODO: define the upper and lower bounds for orange
        # Note: see class page for hints/tips for this
        lower_orange = np.array([0, 0, 0]) # TODO
        upper_orange = np.array([0, 0, 0]) # TODO

        # erase all pixels that aren't orange
        mask = cv2.inRange(hsv, lower_orange, upper_orange)

        # limit the search to a slice near the ground
        h, w, d = image.shape
        search_top = int(3*h/4)
        search_bot = h
        mask[0:search_top, 0:w] = 0
        mask[search_bot:h, 0:w] = 0

        # draw a rectangle around the search box
        cv2.rectangle(image, (0, search_top), (w, search_bot), (0, 0, 0), 1)

        # calculate moments to find the center of orange pixels
        M = cv2.moments(mask)

        # if there are any pixels found
        if M['m00'] > 0:
            cx = int(M['m10']/M['m00'])
            cy = int(M['m01']/M['m00'])

            # draw a red circle at the center
            cv2.circle(image, (cx, cy), 20, (0, 0, 255), -1)

            # TODO: based on the location of the line (approximated
            #       by the center of the orange pixels), implement
            #       proportional control to have the robot follow 
            #       the orange line



        # show debugging window
        cv2.imshow("window", image)
        cv2.waitKey(3)

def main(args=None):
    rclpy.init(args=args)
    line_follower_node = LineFollower()
    try:
        rclpy.spin(line_follower_node)
    except KeyboardInterrupt:
        pass
    finally:
        line_follower_node.destroy_node()
        cv2.destroyAllWindows()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
