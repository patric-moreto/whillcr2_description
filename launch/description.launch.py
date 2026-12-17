from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import Command, LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare
import os

def generate_launch_description():
    pkg_share = FindPackageShare(package='whillcr2_description').find('whillcr2_description')
    default_model_path = os.path.join(pkg_share, 'src', 'description', 'whill_model_cr2.urdf')

    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{'robot_description': ParameterValue(Command(['xacro ', LaunchConfiguration('model')]), value_type=str)}]
    )
    joint_state_publisher_node = Node(
        package='joint_state_publisher',
        executable='joint_state_publisher',
        name='joint_state_publisher'
    )
    left_lidar_link = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        arguments=[
                '--x', '0.5', '--y', '-1', '--z', '0.5',
                '--yaw', '0', '--pitch', '0', '--roll', '0',
                '--frame-id', 'base_link', '--child-frame-id', 'unilidar_left_imu_initial']
        )
    right_lidar_link = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        arguments=[
                '--x', '0.5', '--y', '1', '--z', '0.5',
                '--yaw', '0', '--pitch', '0', '--roll', '0',
                '--frame-id', 'base_link', '--child-frame-id', 'unilidar_right_imu_initial']
        )

    return LaunchDescription([
        DeclareLaunchArgument(name='model', default_value=default_model_path, description='Absolute path to robot model file'),
        robot_state_publisher_node,
        joint_state_publisher_node,
        left_lidar_link,
        right_lidar_link
    ])
