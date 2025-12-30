import matplotlib.pyplot as plt
# Simulation principale intégrant les modules spécialisés du dossier Codes
import importlib.util
import sys
import os

def import_module_from_path(module_name, file_path):
    spec = importlib.util.spec_from_file_location(module_name, file_path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    return module

BASE = os.path.join(os.path.dirname(__file__), 'Codes')
EBD_mod = import_module_from_path('EBD_mod', os.path.join(BASE, 'Real-time Emergency Detection and Message Generation.py'))
CV2X_mod = import_module_from_path('CV2X_mod', os.path.join(BASE, 'C-V2X Communication Protocol Implementation.py'))
Receiver_mod = import_module_from_path('Receiver_mod', os.path.join(BASE, 'Receiving Vehicle Processing System.py'))
DriverWarning_mod = import_module_from_path('DriverWarning_mod', os.path.join(BASE, 'Driver Warning and Vehicle Control System.py'))

# EmergencyBrakeDetector est imbriqué dans le fichier, il faut utiliser EBD_outer.EmergencyBrakeDetector

class ModularCV2XSimulator:
    def __init__(self):
        self.detector = EBD_mod.EmergencyBrakeDetector()
        self.comm_manager = CV2X_mod.C_V2X_Communication_Manager()
        self.receiver = Receiver_mod.MessageReceiver()
        self.driver_warning = DriverWarning_mod.DriverWarningSystem()
        # ...initialisation simplifiée pour la démo...

    def run(self):
        scenarios = [
            {"desc": "Cas 1: Risque faible (distance élevée)", "sender_pos": (100.0, 50.0), "ego_pos": (300.0, 50.0), "ego_speed": 25.0, "sender_speed": 25.0, "sender_decel": -8.0},
            {"desc": "Cas 2: Risque moyen (distance modérée, vitesse similaire)", "sender_pos": (100.0, 50.0), "ego_pos": (140.0, 50.0), "ego_speed": 25.0, "sender_speed": 20.0, "sender_decel": -8.0},
            {"desc": "Cas 3: Risque élevé (distance faible, vitesse supérieure)", "sender_pos": (100.0, 50.0), "ego_pos": (110.0, 50.0), "ego_speed": 30.0, "sender_speed": 20.0, "sender_decel": -10.0},
        ]
        results = []
        for sc in scenarios:
            print("\n==============================")
            print(f"[SCÉNARIO] {sc['desc']}")
            # Patch les mocks pour ce scénario
            self.detector.sensors.get_gps_position = lambda: sc["sender_pos"]
            self.detector.sensors.read_speed = lambda: sc["sender_speed"]
            self.detector.sensors.read_deceleration = lambda: sc["sender_decel"]
            self.receiver.sensors.get_gps_position = lambda: sc["ego_pos"]
            self.receiver.sensors.read_speed = lambda: sc["ego_speed"]
            self.receiver.sensors.read_deceleration = lambda: 0.0
            print("[SIMULATION] Détection d'urgence...")
            emergency_message = self.detector.trigger_emergency_brake_warning()
            print("[SIMULATION] Transmission du message...")
            self.comm_manager.broadcast_emergency_message(emergency_message)
            print("[SIMULATION] Réception et analyse du risque...")
            risk_level = self.receiver.calculate_collision_risk(emergency_message)
            print(f"[SIMULATION] Score de risque calculé: {risk_level}")
            print("[SIMULATION] Déclenchement des alertes conducteur:")
            self.driver_warning.activate_driver_warning_system(emergency_message, risk_level)
            # Collecte des données pour visualisation
            distance = abs(sc["ego_pos"][0] - sc["sender_pos"][0])
            results.append({
                "desc": sc["desc"],
                "distance": distance,
                "ego_speed": sc["ego_speed"],
                "sender_speed": sc["sender_speed"],
                "risk": risk_level,
                "alerte": ("Aucune" if risk_level < 30 else ("Info" if risk_level < 50 else ("Jaune" if risk_level < 80 else "Rouge")))
            })
        # Visualisation matplotlib
        labels = [r["desc"] for r in results]
        risks = [r["risk"] for r in results]
        distances = [r["distance"] for r in results]
        ego_speeds = [r["ego_speed"] for r in results]
        sender_speeds = [r["sender_speed"] for r in results]
        alertes = [r["alerte"] for r in results]

        fig, ax1 = plt.subplots(figsize=(10,6))
        bar = ax1.bar(labels, risks, color=["green" if a=="Aucune" else "yellow" if a=="Info" or a=="Jaune" else "red" for a in alertes], alpha=0.7)
        ax1.set_ylabel("Score de risque")
        ax1.set_ylim(0, 110)
        ax1.set_title("Visualisation des scénarios C-V2X Emergency Brake Warning System")
        for i, v in enumerate(risks):
            ax1.text(i, v+2, f"{v}", ha='center', fontweight='bold')

        ax2 = ax1.twinx()
        ax2.plot(labels, distances, 'bo--', label='Distance (m)')
        ax2.plot(labels, ego_speeds, 'gs--', label='Vitesse suiveur (m/s)')
        ax2.plot(labels, sender_speeds, 'rs--', label='Vitesse leader (m/s)')
        ax2.set_ylabel("Distance / Vitesse")
        ax2.legend(loc='upper left')

        for i, a in enumerate(alertes):
            ax1.text(i, 5, a, ha='center', color='black', bbox=dict(facecolor='white', alpha=0.6, boxstyle='round,pad=0.2'))

        plt.tight_layout()
        plt.show()

if __name__ == "__main__":
    sim = ModularCV2XSimulator()
    sim.run()
