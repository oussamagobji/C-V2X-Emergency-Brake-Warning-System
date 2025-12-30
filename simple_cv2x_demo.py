import numpy as np
import matplotlib.pyplot as plt
import time
import random
from dataclasses import dataclass
from typing import List, Dict

@dataclass
class Vehicle:
    id: str
    position: float  # meters along road
    speed: float     # m/s
    acceleration: float
    emergency_braking: bool = False

@dataclass
class V2XMessage:
    sender_id: str
    message_type: str  # "BSM" (Basic Safety Message) or "EEBL" (Emergency Electronic Brake Light)
    position: float
    speed: float
    acceleration: float
    timestamp: float
    emergency_status: bool = False

class SimpleCV2XSimulator:
    def __init__(self):
        self.vehicles = []
        self.messages_sent = []
        self.messages_received = []
        self.time_step = 0.1  # 100ms between updates
        self.current_time = 0.0
        
    def add_vehicle(self, vehicle_id, initial_position, initial_speed):
        vehicle = Vehicle(
            id=vehicle_id,
            position=initial_position,
            speed=initial_speed,
            acceleration=0.0
        )
        self.vehicles.append(vehicle)
        return vehicle
    
    def update_vehicle_physics(self):
        """Update vehicle positions based on physics"""
        for vehicle in self.vehicles:
            # Simple physics: position = old_position + speed * time + 0.5 * acceleration * time²
            vehicle.position += vehicle.speed * self.time_step + 0.5 * vehicle.acceleration * (self.time_step ** 2)
            vehicle.speed += vehicle.acceleration * self.time_step
            
            # Don't allow negative speed
            if vehicle.speed < 0:
                vehicle.speed = 0
    
    def simulate_emergency_brake(self, vehicle_id):
        """Simulate a vehicle performing emergency braking"""
        for vehicle in self.vehicles:
            if vehicle.id == vehicle_id:
                vehicle.acceleration = -8.0  # Hard braking: -8 m/s²
                vehicle.emergency_braking = True
                print(f"🚨 VEHICLE {vehicle_id} INITIATED EMERGENCY BRAKING!")
                return True
        return False
    
    def send_v2x_message(self, vehicle):
        """Simulate sending a C-V2X message"""
        message = V2XMessage(
            sender_id=vehicle.id,
            message_type="EEBL" if vehicle.emergency_braking else "BSM",
            position=vehicle.position,
            speed=vehicle.speed,
            acceleration=vehicle.acceleration,
            timestamp=self.current_time,
            emergency_status=vehicle.emergency_braking
        )
        self.messages_sent.append(message)
        return message
    
    def receive_messages(self, max_range=150):
        """Simulate receiving messages within communication range (portée réduite à 150m)"""
        received_messages = []
        for message in self.messages_sent:
            # Only consider recent messages (simulate real-time communication)
            if self.current_time - message.timestamp <= 0.2:  # 200ms freshness
                for receiver in self.vehicles:
                    if receiver.id != message.sender_id:
                        distance = abs(receiver.position - message.position)
                        if distance <= max_range:
                            # Simulate communication reliability (70% success rate)
                            if random.random() < 0.7:
                                received_messages.append((receiver.id, message))
        return received_messages
    
    def process_emergency_warning(self, receiver_id, emergency_message):
        """Process received emergency messages and generate warnings"""
        receiver = next(v for v in self.vehicles if v.id == receiver_id)
        
        distance = abs(receiver.position - emergency_message.position)
        time_to_collision = distance / receiver.speed if receiver.speed > 0 else float('inf')
        
        print(f"📡 VEHICLE {receiver_id} RECEIVED EMERGENCY WARNING:")
        print(f"   - From vehicle: {emergency_message.sender_id}")
        print(f"   - Distance: {distance:.1f} meters")
        print(f"   - Time to collision: {time_to_collision:.1f} seconds")
        
        if time_to_collision < 4.0:
            print(f"   🚨 IMMINENT COLLISION RISK! TAKE EVASIVE ACTION!")
            return "HIGH_RISK"
        elif time_to_collision < 8.0:
            print(f"   ⚠️  MEDIUM COLLISION RISK! PREPARE TO BRAKE!")
            return "MEDIUM_RISK"
        else:
            print(f"   ℹ️  ADVISORY: Vehicle braking ahead")
            return "LOW_RISK"
    
    def run_simulation(self, duration=30):
        """Run the main simulation loop"""
        print("Starting C-V2X Emergency Brake Warning Simulation...")
        print("=" * 50)
        # Pour visualisation
        time_history = []
        v1_pos, v2_pos, v1_speed, v2_speed, v1_emg, v2_emg = [], [], [], [], [], []
        
        # Create vehicles
        lead_vehicle = self.add_vehicle("V001", initial_position=100, initial_speed=25)  # 90 km/h
        following_vehicle = self.add_vehicle("V002", initial_position=50, initial_speed=25)  # 90 km/h
        third_vehicle = self.add_vehicle("V003", initial_position=0, initial_speed=25)  # 90 km/h
        fourth_vehicle = self.add_vehicle("V004", initial_position=-50, initial_speed=25)  # 90 km/h
        # Cas 3 : véhicule très proche
        close_vehicle = self.add_vehicle("V005", initial_position=105, initial_speed=25)  # Très proche du lead
        # Cas 4 : véhicule plus rapide
        fast_vehicle = self.add_vehicle("V006", initial_position=0, initial_speed=30)  # Plus rapide
        
        emergency_triggered = False
        
        for step in range(int(duration / self.time_step)):
            self.current_time = step * self.time_step
            # Pour visualisation
            time_history.append(self.current_time)
            v1 = self.vehicles[0]
            v2 = self.vehicles[1]
            v1_pos.append(v1.position)
            v2_pos.append(v2.position)
            v1_speed.append(v1.speed)
            v2_speed.append(v2.speed)
            v1_emg.append(1 if v1.emergency_braking else 0)
            v2_emg.append(1 if v2.emergency_braking else 0)

            # Trigger emergency braking at specific time
            if not emergency_triggered and self.current_time >= 5.0:
                self.simulate_emergency_brake("V001")
                emergency_triggered = True

            # Update vehicle positions
            self.update_vehicle_physics()

            # Vehicles send periodic V2X messages
            for vehicle in self.vehicles:
                message = self.send_v2x_message(vehicle)

            # Vehicles receive and process messages
            received_messages = self.receive_messages()

            for receiver_id, message in received_messages:
                if message.emergency_status:
                    risk_level = self.process_emergency_warning(receiver_id, message)

                    # If high risk, following vehicle should brake
                    if risk_level == "HIGH_RISK" and receiver_id == "V002":
                        following_vehicle.acceleration = -6.0  # Emergency braking

            # Print status every 2 seconds
            if step % 20 == 0:
                print(f"\n⏰ Time: {self.current_time:.1f}s")
                for vehicle in self.vehicles:
                    status = "EMERGENCY_BRAKING" if vehicle.emergency_braking else "NORMAL"
                    print(f"   {vehicle.id}: Pos={vehicle.position:.1f}m, Speed={vehicle.speed:.1f}m/s, Status={status}")

            time.sleep(0.05)  # Slow down simulation for readability

        self.print_simulation_summary()

        # Visualisation matplotlib
        import matplotlib.pyplot as plt
        plt.figure(figsize=(10,6))
        plt.subplot(2,1,1)
        plt.plot(time_history, v1_pos, label='V001 (Leader)')
        plt.plot(time_history, v2_pos, label='V002 (Suiveur)')
        plt.ylabel('Position (m)')
        plt.title('Positions des véhicules dans le temps')
        plt.legend()
        plt.subplot(2,1,2)
        plt.plot(time_history, v1_speed, label='V001 (Leader)')
        plt.plot(time_history, v2_speed, label='V002 (Suiveur)')
        plt.ylabel('Vitesse (m/s)')
        plt.xlabel('Temps (s)')
        plt.title('Vitesses des véhicules dans le temps')
        plt.legend()
        plt.tight_layout()
        plt.show()
    
    def print_simulation_summary(self):
        """Print simulation results"""
        print("\n" + "=" * 50)
        print("SIMULATION SUMMARY")
        print("=" * 50)
        
        emergency_messages = [m for m in self.messages_sent if m.emergency_status]
        normal_messages = [m for m in self.messages_sent if not m.emergency_status]
        
        print(f"Total messages sent: {len(self.messages_sent)}")
        print(f"Emergency messages: {len(emergency_messages)}")
        print(f"Normal BSM messages: {len(normal_messages)}")
        
        # Calculate final positions and distances
        positions = {v.id: v.position for v in self.vehicles}
        print(f"\nFinal positions:")
        for vid, pos in positions.items():
            print(f"   {vid}: {pos:.1f} meters")
        
        distance_v1_v2 = abs(positions["V001"] - positions["V002"])
        print(f"Distance between V001 and V002: {distance_v1_v2:.1f} meters")
        
        if distance_v1_v2 > 5:
            print("✅ COLLISION AVOIDED! C-V2X system worked effectively!")
        else:
            print("❌ COLLISION OCCURRED! System may need improvement.")

# Run the simulation
if __name__ == "__main__":
    simulator = SimpleCV2XSimulator()
    simulator.run_simulation(duration=20)
