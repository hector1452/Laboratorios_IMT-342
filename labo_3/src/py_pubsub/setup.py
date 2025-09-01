from setuptools import find_packages, setup
import os
from glob import glob
package_name = 'py_pubsub'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob(os.path.join('launch', '*launch.[pxy][yma]*')))
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='hector1452',
    maintainer_email='hector.apaza@gmail.com',
    description='TODO: Package description',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            
            'sensor_node = py_pubsub.nodes.sensor_node:main',
            'filter_node = py_pubsub.nodes.filter_node:main',
            'planner_node = py_pubsub.nodes.planner_node:main',
            'controller_node = py_pubsub.nodes.controller_node:main',
            'logger_node = py_pubsub.nodes.logger_node:main',
        ],
    },
)
