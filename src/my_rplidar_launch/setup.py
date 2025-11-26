from setuptools import setup

package_name = 'my_rplidar_launch'

setup(
    name=package_name,
    version='0.0.0',
    packages=[],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', 
            ['launch/rplidar_a2.launch.py']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='azra',
    maintainer_email='azra@example.com',
    description='Custom launch file for RPLIDAR A2',
    license='Apache License 2.0',
)

