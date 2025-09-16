from setuptools import find_packages, setup

package_name = 'lab_b_line_follower'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Sarah Sebo',
    maintainer_email='sarahsebo@uchicago.edu',
    description='Enable a robot to follow and orange line on the floor',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'line-follower = lab_b_line_follower.line_follower:main',
        ],
    },
)
