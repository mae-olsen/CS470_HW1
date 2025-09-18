import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

#basic layout borrowed from square example code
class TurtleController(Node):
    def __init__(self):
        super().__init__('turtle_controller')
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        timer_period = 0.5 # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.time = 0

    def create_twist(self, linear_x, angular_z):
        msg = Twist()
        msg.linear.x = linear_x #controls forward/backward motion
        msg.angular.z = angular_z #rotates
        return msg

    def get_twist_msg(self):
        if self.time < 2:
            msg = self.create_twist(0.0, 1.0)	#first rotation (adjust orientation)
        elif self.time >= 2 and self.time < 7:
            msg = self.create_twist(0.5, 0.0)   #first edge
        elif self.time >= 7 and self.time < 9:
            msg = self.create_twist(0.0, 1.0)   #second rotation
        elif self.time >= 9 and self.time < 14:
            msg = self.create_twist(0.5, 0.0)   #second edge
        elif self.time >= 14 and self.time < 16:
            msg = self.create_twist(0.0, 2.0)   #third rotation
        elif self.time >= 16 and self.time < 21:
            msg = self.create_twist(0.5, 0.0)   #fourth edge
        elif self.time >= 21 and self.time < 23:
            msg = self.create_twist(0.0, 1.0)   #fourth rotation
        elif self.time >= 23 and self.time < 28:
            msg = self.create_twist(0.5, 0.0)   #fourth edge
        else:
            msg = self.create_twist(0.0, 0.0)   #don't move
        return msg
    
    def timer_callback(self):
        msg = self.get_twist_msg()       
        self.publisher.publish(msg)
        self.time += 1
        print("time: {}".format(self.time))

def main(args=None):
    rclpy.init(args=args)

    turtle_controller = TurtleController()

    rclpy.spin(turtle_controller)

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    turtle_controller.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
