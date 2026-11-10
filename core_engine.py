# -*- coding: utf-8 -*-
"""Audio3D Spatializer Core Engine - HRTF & 3D Vectoring"""
import math

def calculate_spatial_audio(source_pos, listener_pos=(0, 0, 0)):
    dx = source_pos[0] - listener_pos[0]
    dy = source_pos[1] - listener_pos[1]
    dz = source_pos[2] - listener_pos[2]
    dist = math.sqrt(dx**2 + dy**2 + dz**2)
    dist = max(0.1, dist)
    
    # Atténuation en loi du carré inverse
    gain = min(1.0, 1.0 / (dist ** 1.2))
    
    # Angle d'azimut pour pan stéréo
    azimuth = math.degrees(math.atan2(dx, dy))
    pan = max(-1.0, min(1.0, dx / dist))
    
    # ITD (Interaural Time Difference en millisecondes, tête ~ 18cm)
    head_radius = 0.0875
    speed_of_sound = 343.0
    itd_ms = (head_radius / speed_of_sound) * (math.sin(math.radians(azimuth)) + math.radians(azimuth)) * 1000.0
    
    return {
        "distance": round(dist, 2),
        "gain": round(gain, 4),
        "pan": round(pan, 3),
        "azimuth_deg": round(azimuth, 1),
        "itd_ms": round(itd_ms, 3)
    }
