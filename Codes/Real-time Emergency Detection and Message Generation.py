
# --- MOCKS POUR SIMULATION ---
class MockSensors:
    def read_brake_pressure(self):
        return 100  # Always high for demo
    def read_deceleration(self):
        return -8.0  # Always emergency
    def read_speed(self):
        return 25.0
    def get_gps_position(self):
        return (100.0, 50.0)
    def get_heading(self):
        return 90.0

class MockCertificates:
    def get_current_pseudonym(self):
        return "PSEUD1234"

class MockSecurityManager:
    def sign_message(self, msg):
        msg['signed'] = True
        return msg

# --- ADAPTATION POUR LA SIMULATION ---
class EmergencyBrakeDetector:
    def __init__(self):
        self.vehicle_id = "V001"
        self.sensors = MockSensors()
        self.certificates = MockCertificates()
        self.security_manager = MockSecurityManager()
        self.message_counter = 1

    def get_precise_time(self):
        import time
        return time.time()

    def calculate_stopping_distance(self):
        speed = self.sensors.read_speed()
        decel = abs(self.sensors.read_deceleration())
        return (speed ** 2) / (2 * decel)

    def trigger_emergency_brake_warning(self):
        eebl_message = {
            "message_id": "EEBL",
            "vehicle_id": self.vehicle_id,
            "timestamp": self.get_precise_time(),
            "current_pseudonym": self.certificates.get_current_pseudonym(),
            "position": self.sensors.get_gps_position(),
            "speed": self.sensors.read_speed(),
            "deceleration": self.sensors.read_deceleration(),
            "heading": self.sensors.get_heading(),
            "emergency_type": "hard_braking",
            "severity_level": "high",
            "estimated_stopping_distance": self.calculate_stopping_distance(),
            "message_sequence": self.message_counter,
            "priority": 1,
            "validity_duration": 5.0
        }
        signed_message = self.security_manager.sign_message(eebl_message)
        return signed_message

    # --- MOCKS POUR SIMULATION ---
    class MockSensors:
        def read_brake_pressure(self):
            return 100  # Always high for demo
        def read_deceleration(self):
            return -8.0  # Always emergency
        def read_speed(self):
            return 25.0
        def get_gps_position(self):
            return (100.0, 50.0)
        def get_heading(self):
            return 90.0

    class MockCertificates:
        def get_current_pseudonym(self):
            return "PSEUD1234"

    class MockSecurityManager:
        def sign_message(self, msg):
            msg['signed'] = True
            return msg


        def get_precise_time(self):
            import time
            return time.time()

        def calculate_stopping_distance(self):
            speed = self.sensors.read_speed()
            decel = abs(self.sensors.read_deceleration())
            return (speed ** 2) / (2 * decel)
        
        # (Simulation) La diffusion réelle est gérée par le simulateur principal.