from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///ajax_systems.db"
engine = create_engine(DATABASE_URL, echo=False, future=True)
SessionLocal = sessionmaker(bind=engine, expire_on_commit=False, future=True)
Base = declarative_base()


class SecurityDevice(Base):
    __tablename__ = "security_devices"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(120), nullable=False)
    type = Column(String(50), nullable=False)
    status = Column(String(50), nullable=False)
    battery = Column(Integer, nullable=False)

    def __repr__(self):
        return f"<SecurityDevice(id={self.id}, name={self.name}, type={self.type}, status={self.status}, battery={self.battery})>"


class SecurityDeviceRepository:
    def __init__(self, session_factory=SessionLocal):
        self.session_factory = session_factory

    def create_tables(self):
        Base.metadata.create_all(engine)

    def get_all(self):
        with self.session_factory() as session:
            return session.query(SecurityDevice).order_by(SecurityDevice.id).all()

    def get_by_id(self, device_id):
        with self.session_factory() as session:
            return session.get(SecurityDevice, device_id)

    def add(self, device):
        with self.session_factory() as session:
            session.add(device)
            session.commit()
            session.refresh(device)
            return device

    def update(self, device):
        with self.session_factory() as session:
            existing = session.get(SecurityDevice, device.id)
            if not existing:
                return None
            existing.name = device.name
            existing.type = device.type
            existing.status = device.status
            existing.battery = device.battery
            session.commit()
            session.refresh(existing)
            return existing

    def delete(self, device_id):
        with self.session_factory() as session:
            device = session.get(SecurityDevice, device_id)
            if not device:
                return False
            session.delete(device)
            session.commit()
            return True
