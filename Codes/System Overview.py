class C_V2X_Emergency_Brake_System:
    """
    High-level implementation of C-V2X based Emergency Electronic Brake Light (EEBL) system
    This system warns following vehicles when a vehicle performs emergency braking
    """
    
    def __init__(self):
        self.vehicle_id = "VHC_001"
        self.communication_mode = "Mode_4"  # Autonomous direct communication
        self.security_manager = SecurityManager()
        self.message_handler = MessageHandler()
        self.emergency_detected = False