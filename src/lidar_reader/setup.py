from setuptools import setup

package_name = 'lidar_reader'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='azra',
    maintainer_email='example@example.com',
    description='Lidar engel mesafesi okuma',
    license='MIT',
    entry_points={
        'console_scripts': [
            'lidar_reader = lidar_reader.lidar_reader_node:main',
        ],
    },
)

