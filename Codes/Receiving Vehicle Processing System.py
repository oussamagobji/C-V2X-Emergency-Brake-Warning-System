
# --- MOCKS POUR SIMULATION ---
class MockSensors:
    def get_gps_position(self):
        return (120.0, 50.0)  # Véhicule suiveur
    def read_speed(self):
        return 25.0
    def read_deceleration(self):
        return 0.0

class MockSecurityManager:
    def verify_signature(self, msg):
        return msg.get('signed', False)

# --- ADAPTATION POUR LA SIMULATION ---
class MessageReceiver:
    def __init__(self):
        self.sensors = MockSensors()
        self.security_manager = MockSecurityManager()
        self.warning_threshold = 30

    def calculate_distance(self, pos1, pos2):
        # Simple 1D distance for demo
        return abs(pos1[0] - pos2[0])

    def calculate_collision_risk(self, emergency_message):
        sender_position = emergency_message['position']
        sender_speed = emergency_message['speed']
        sender_deceleration = emergency_message['deceleration']
        ego_position = self.sensors.get_gps_position()
        ego_speed = self.sensors.read_speed()
        ego_deceleration = self.sensors.read_deceleration()
        distance = self.calculate_distance(sender_position, ego_position)
        relative_speed = ego_speed - sender_speed
        time_to_collision = distance / relative_speed if relative_speed > 0 else float('inf')
        risk_score = 0
        if time_to_collision < 3.0:
            risk_score += 70
        if sender_deceleration < -5.0:
            risk_score += 20
        if distance < 50:
            risk_score += 10
        return min(risk_score, 100)