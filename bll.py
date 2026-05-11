from dal import SecurityDevice, SecurityDeviceRepository
from abc import ABC, abstractmethod
import json


# Logger Strategy (existing pattern)
class LoggerStrategy:
    def log(self, message: str) -> None:
        raise NotImplementedError("LoggerStrategy subclasses must implement log().")


class ConsoleLogger(LoggerStrategy):
    def log(self, message: str) -> None:
        print(message)


# Output Strategy Pattern (new)
class OutputStrategy(ABC):
    """Abstract base class for output strategies."""
    @abstractmethod
    def send(self, data: any) -> None:
        """Send data using the selected output strategy."""
        raise NotImplementedError("OutputStrategy subclasses must implement send().")


class ConsoleOutputStrategy(OutputStrategy):
    """Concrete strategy for console output."""
    def send(self, data: any) -> None:
        """Print data to console."""
        if isinstance(data, list):
            # Handle list of devices
            print("=" * 50)
            print("CONSOLE OUTPUT: Device List")
            print("=" * 50)
            for item in data:
                print(item)
        else:
            # Handle single device or message
            print(f"CONSOLE OUTPUT: {data}")


class KafkaOutputStrategy(OutputStrategy):
    """Concrete strategy for Kafka output (simulated)."""
    def send(self, data: any) -> None:
        """Simulate sending data to Kafka."""
        if isinstance(data, list):
            # Handle list of devices
            print("=" * 50)
            print("Sending to Kafka: Device List")
            print("=" * 50)
            for item in data:
                print(f"Sending to Kafka: {item}")
        else:
            # Handle single device or message
            print(f"Sending to Kafka: {data}")


class SecurityDeviceService:
    def __init__(self, repository: SecurityDeviceRepository, logger: LoggerStrategy = None, output_strategy: OutputStrategy = None):
        self.repository = repository
        self.logger = logger or ConsoleLogger()
        self.output_strategy = output_strategy or ConsoleOutputStrategy()

    def log_action(self, message: str) -> None:
        """Log action using the logger strategy."""
        self.logger.log(message)

    def send_output(self, data: any) -> None:
        """Send data using the configured output strategy."""
        self.output_strategy.send(data)

    def list_devices(self):
        """Retrieve all devices and send to output strategy."""
        devices = self.repository.get_all()
        self.send_output(devices)
        return devices

    def get_device(self, device_id):
        return self.repository.get_by_id(device_id)

    def create_device(self, name, type, status, battery):
        device = SecurityDevice(name=name, type=type, status=status, battery=battery)
        created = self.repository.add(device)
        self.log_action(f"Created device: {created}")
        self.send_output(f"Device created: {created}")
        return created

    def update_device(self, device_id, name, type, status, battery):
        device = SecurityDevice(id=device_id, name=name, type=type, status=status, battery=battery)
        updated = self.repository.update(device)
        if updated:
            self.log_action(f"Updated device: {updated}")
            self.send_output(f"Device updated: {updated}")
        return updated

    def delete_device(self, device_id):
        removed = self.repository.delete(device_id)
        if removed:
            self.log_action(f"Deleted device id: {device_id}")
            self.send_output(f"Device deleted with id: {device_id}")
        return removed
