class SystemPerformanceMonitor:
    def monitor_c_v2x_performance(self):
        performance_metrics = {
            "communication": {
                "packet_reception_ratio": self.calculate_prr(),
                "latency_95th_percentile": self.measure_latency(),
                "channel_busy_ratio": self.monitor_cbr(),
                "interference_level": self.measure_interference()
            },
            "safety": {
                "false_positive_rate": self.calculate_fpr(),
                "warning_effectiveness": self.measure_warning_success(),
                "system_availability": self.calculate_uptime()
            },
            "security": {
                "certificate_rotation_count": self.count_cert_rotations(),
                "message_verification_rate": self.measure_verification_success(),
                "security_incidents": self.log_security_events()
            }
        }
        
        return performance_metrics