
# --- MOCKS POUR SIMULATION ---
class MockVisualWarning:
    def display_red_alert(self, msg):
        print(f"[VISUAL] ROUGE: {msg}")
    def display_yellow_alert(self, msg):
        print(f"[VISUAL] JAUNE: {msg}")
    def display_info_alert(self, msg):
        print(f"[VISUAL] INFO: {msg}")

class MockAudioSystem:
    def play_urgent_alert_sound(self):
        print("[AUDIO] URGENT: Bip bip bip!")
    def play_advisory_sound(self):
        print("[AUDIO] CONSEIL: Ding!")

class MockHapticSystem:
    def activate_seat_vibration(self):
        print("[HAPTIC] Vibration du siège activée!")

class MockVehicleControl:
    def precharge_brakes(self):
        print("[VEHICLE] Précharge des freins.")
    def tighten_seatbelts(self):
        print("[VEHICLE] Ceintures serrées.")

# --- ADAPTATION POUR LA SIMULATION ---
class DriverWarningSystem:
    def __init__(self):
        self.visual_warning = MockVisualWarning()
        self.audio_system = MockAudioSystem()
        self.haptic_system = MockHapticSystem()
        self.vehicle_control = MockVehicleControl()

    def activate_driver_warning_system(self, emergency_data, risk_level):
        warning_strategy = self.determine_warning_strategy(risk_level)
        if risk_level >= 80:
            self.visual_warning.display_red_alert("EMERGENCY BRAKING AHEAD")
            self.audio_system.play_urgent_alert_sound()
            self.haptic_system.activate_seat_vibration()
            self.vehicle_control.precharge_brakes()
            self.vehicle_control.tighten_seatbelts()
        elif risk_level >= 50:
            self.visual_warning.display_yellow_alert("Vehicle Braking Ahead")
            self.audio_system.play_advisory_sound()
        elif risk_level >= 30:
            self.visual_warning.display_info_alert("Traffic Slowing Ahead")

    def determine_warning_strategy(self, risk_level):
        return {
            "visual": True,
            "auditory": risk_level > 50,
            "haptic": risk_level > 80,
            "intrusiveness": min(risk_level / 100, 1.0)
        }