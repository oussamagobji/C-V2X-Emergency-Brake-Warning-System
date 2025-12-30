
# --- ADAPTATION POUR LA SIMULATION ---
class C_V2X_Communication_Manager:
    def __init__(self):
        self.communication_mode = "Mode_4"
        self.resource_pool = ["RB1", "RB2", "RB3"]

    def broadcast_emergency_message(self, message):
        # Pour la simulation, on affiche simplement la transmission
        print("[C-V2X] Transmission du message d'urgence:")
        print(message)
        # On retourne le message pour la suite de la simulation
        return message