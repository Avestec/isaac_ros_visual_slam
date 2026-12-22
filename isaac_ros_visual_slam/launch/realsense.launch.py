# SPDX-FileCopyrightText: NVIDIA CORPORATION & AFFILIATES
# Copyright (c) 2021-2024 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
# http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
# SPDX-License-Identifier: Apache-2.0

import launch
from launch_ros.actions import ComposableNodeContainer, Node
from launch_ros.descriptions import ComposableNode


def generate_launch_description():
    """Launch file which brings up visual slam node configured for RealSense."""
    realsense_camera_node = Node(
        name='camera',
        namespace='camera',    #OG
        package='realsense2_camera',
        executable='realsense2_camera_node',
        parameters=[{
            'enable_infra1': True,
            'enable_infra2': True,
            'enable_color': True,
            'enable_depth': True,
            'depth_module.emitter_enabled': 1,  # 1=always on (best coverage for D405); 2=alternating if VSLAM needed simultaneously
            #'depth_module.profile': '1280x720x30',       # OG: '640x360x90'
            'depth_module.depth_profile': '1280x720x30',    # add by david for ros-humble-realsense2-camera lib
            'depth_module.infra_profile': '1280x720x30',    # add by david for ros-humble-realsense2-camera lib
            'depth_module.color_profile': '1280x720x30',    # add by david for ros-humble-realsense2-camera lib
            # 'depth_module.depth_profile': '848x480x90',   # add by david for ros-humble-realsense2-camera lib
            # 'depth_module.infra_profile': '848x480x90',   # add by david for ros-humble-realsense2-camera lib
            # 'depth_module.color_profile': '848x480x90',   # add by david for ros-humble-realsense2-camera lib
            'rgb_camera.color_profile': '1280x720x30',      # don't seem to have effect, but add by david for ros-humble-realsense2-camera lib
            'enable_gyro': False,
            'enable_accel': False,
            'gyro_fps': 200,
            'accel_fps': 200,
            'unite_imu_method': 2,
            # --- Depth tuning ---
            'depth_module.visual_preset': 1,            # 1 = Default (4 = High Density); sizing is calibrated for 1
            'depth_module.enable_auto_exposure': True,   # let camera adapt to scene
            'depth_module.gain': 16,                    # lowest gain = least noise
            'depth_module.hdr_enabled': False,          # HDR OFF — causes flicker on D405 (alternating exposures)
            # All filters explicitly DISABLED — depth_enhancer.py handles post-processing
            'spatial_filter.enable': False,
            'temporal_filter.enable': False,
            'hole_filling_filter.enable': False,
            'decimation_filter.enable': False,
        }],
    )

    # visual_slam_node = ComposableNode(
    #     name='visual_slam_node',
    #     package='isaac_ros_visual_slam',
    #     plugin='nvidia::isaac_ros::visual_slam::VisualSlamNode',
    #     parameters=[{
    #         'enable_image_denoising': False,
    #         'rectified_images': True,
    #         'enable_imu_fusion': False,
    #         'gyro_noise_density': 0.000244,
    #         'gyro_random_walk': 0.000019393,
    #         'accel_noise_density': 0.001862,
    #         'accel_random_walk': 0.003,
    #         'calibration_frequency': 200.0,
    #         #'image_jitter_threshold_ms': 22.00,        # OG
    #         'image_jitter_threshold_ms': 34.00,        # add by david to stop console warning
    #         'base_frame': 'camera_link',
    #         'imu_frame': 'camera_gyro_optical_frame',
    #         'enable_slam_visualization': True,
    #         'enable_landmarks_view': True,
    #         'enable_observations_view': True,
    #         'camera_optical_frames': [
    #             'camera_infra1_optical_frame',
    #             'camera_infra2_optical_frame',
    #         ],
    #     }],
    #     remappings=[
    #         # ('visual_slam/image_0', 'camera/infra1/image_rect_raw'),
    #         # ('visual_slam/camera_info_0', 'camera/infra1/camera_info'),
    #         # ('visual_slam/image_1', 'camera/infra2/image_rect_raw'),
    #         # ('visual_slam/camera_info_1', 'camera/infra2/camera_info'),
    #         # ('visual_slam/imu', 'camera/imu'),
    #         # added by david for d405 with demo
    #         # ('visual_slam/image_0', 'camera0/infra1/image_rect_raw'),
    #         # ('visual_slam/camera_info_0', 'camera0/infra1/camera_info'),
    #         # ('visual_slam/image_1', 'camera0/infra2/image_rect_raw'),
    #         # ('visual_slam/camera_info_1', 'camera0/infra2/camera_info'),
    #         # ('visual_slam/imu', 'camera0/imu'),

    #         # added by david for d405 for docker lib
    #         ('visual_slam/image_0', 'camera/camera/infra1/image_rect_raw'),
    #         ('visual_slam/camera_info_0', 'camera/camera/infra1/camera_info'),
    #         ('visual_slam/image_1', 'camera/camera/infra2/image_rect_raw'),
    #         ('visual_slam/camera_info_1', 'camera/camera/infra2/camera_info'),
    #         ('visual_slam/imu', 'camera/camera/imu'),
    #     ],
    # )

    # visual_slam_launch_container = ComposableNodeContainer(
    #     name='visual_slam_launch_container',
    #     namespace='',
    #     package='rclcpp_components',
    #     executable='component_container',
    #     composable_node_descriptions=[visual_slam_node],
    #     output='screen',
    # )

    #return launch.LaunchDescription([visual_slam_launch_container, realsense_camera_node])

    return launch.LaunchDescription([realsense_camera_node])
