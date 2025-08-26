from ucb_interfaces.srv import Rot
import rclpy
from rclpy.node import Node
import numpy as np


class MinimalService(Node):

    def __init__(self):
        super().__init__('minimal_service')
        self.srv = self.create_service(Rot, 'transform', self.transform_angles)

    def transform_angles(self, request, response):
        # Tomamos los datos de la request
        theta = np.deg2rad(request.angle)   # convertir a radianes si viene en grados
        p = np.array([request.px, request.py, request.pz])

        # Matriz de rotación respecto al eje Z
        Rz = np.array([
            [np.cos(theta), -np.sin(theta), 0.0],
            [np.sin(theta),  np.cos(theta), 0.0],
            [0.0,            0.0,           1.0]
        ])

        # Aplicamos la transformación
        p_final = Rz @ p

        # Llenamos el response
        response.fx = float(p_final[0])
        response.fy = float(p_final[1])
        response.fz = float(p_final[2])

        self.get_logger().info(
            f'Incoming request: angle={request.angle}°, '
            f'p=({request.px}, {request.py}, {request.pz}) -> '
            f'final=({response.fx:.3f}, {response.fy:.3f}, {response.fz:.3f})'
        )

        return response


def main():
    rclpy.init()
    node = MinimalService()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()
