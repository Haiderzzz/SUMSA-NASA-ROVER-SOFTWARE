"""Load a saved occupancy map and localize the simulated rover with AMCL."""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('map', description='Absolute path to the saved map YAML'),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(PathJoinSubstitution([
                FindPackageShare('nav2_bringup'), 'launch', 'localization_launch.py',
            ])),
            launch_arguments={
                'map': LaunchConfiguration('map'),
                'params_file': PathJoinSubstitution([
                    FindPackageShare('osr_gazebo'), 'config', 'localization.yaml',
                ]),
                'use_sim_time': 'true',
                'autostart': 'true',
                'use_composition': 'False',
            }.items(),
        ),
    ])
