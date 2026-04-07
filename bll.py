from dal import SecurityDevice, SecurityDeviceRepository


class LoggerStrategy:
    def log(self, message: str) -> None:
        raise NotImplementedError("LoggerStrategy subclasses must implement log().")


class ConsoleLogger(LoggerStrategy):
    def log(self, message: str) -> None:
        print(message)


class SecurityDeviceService:
    def __init__(self, repository: SecurityDeviceRepository, logger: LoggerStrategy = None):
        self.repository = repository
        self.logger = logger or ConsoleLogger()

    def log_action(self, message: str) -> None:
        """Placeholder logging method prepared for future Strategy Pattern extraction."""
        self.logger.log(message)

    def list_devices(self):
        return self.repository.get_all()

    def get_device(self, device_id):
        return self.repository.get_by_id(device_id)

    def create_device(self, name, type, status, battery):
        device = SecurityDevice(name=name, type=type, status=status, battery=battery)
        created = self.repository.add(device)
        self.log_action(f"Created device: {created}")
        return created

    def update_device(self, device_id, name, type, status, battery):
        device = SecurityDevice(id=device_id, name=name, type=type, status=status, battery=battery)
        updated = self.repository.update(device)
        if updated:
            self.log_action(f"Updated device: {updated}")
        return updated

    def delete_device(self, device_id):
        removed = self.repository.delete(device_id)
        if removed:
            self.log_action(f"Deleted device id: {device_id}")
        return removed
