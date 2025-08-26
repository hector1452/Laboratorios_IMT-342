from setuptools import setup

package_name = 'rotations_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='hector1452',
    maintainer_email='hector.apaza@gmail.com',
    description='TODO: Package description',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'rot_server = rotations_pkg.server_angles:main',
            'rot_client = rotations_pkg.client_angles:main',
        ],
    },
)


