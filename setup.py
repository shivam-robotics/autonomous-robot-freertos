from setuptools import find_packages, setup
import os
from glob import glob
package_name = 'robot'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share','robot','launch'),
         glob('launch/*.launch.py')),
        (os.path.join('share','robot','urdf'),
          glob('urdf/*.urdf')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='shivam_bot',
    maintainer_email='shivam.robotics637@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'udp_receiver=robot.udp_receiver.py',
            'listener=robot.subscriber1.py',
            'decision=robot.subscriber2.py',
            'robo=robot.subscriber3.py',
            'last=robot.udp_transmitter.py'
        ],
    },
)
