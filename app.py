from flask import Flask, render_template, request, redirect, url_for, flash
from dal import SecurityDeviceRepository
from bll import SecurityDeviceService, ConsoleLogger, ConsoleOutputStrategy, KafkaOutputStrategy
import config

app = Flask(__name__)
app.secret_key = "replace-this-with-a-secure-key"

repository = SecurityDeviceRepository()
repository.create_tables()

# Initialize logger
logger = ConsoleLogger() if config.LOGGING_BACKEND == "console" else ConsoleLogger()

# Initialize output strategy based on configuration
output_strategy = ConsoleOutputStrategy() if config.OUTPUT_MODE == "console" else KafkaOutputStrategy()

# Initialize service with dependency injection
service = SecurityDeviceService(repository, logger=logger, output_strategy=output_strategy)

TYPE_OPTIONS = ["Contact Sensor", "Motion Sensor", "Glass Break Sensor", "Smoke Detector", "Hub"]
STATUS_OPTIONS = ["Active", "Inactive", "Fault", "Battery Low"]


@app.route("/")
def index():
    devices = service.list_devices()
    return render_template("index.html", devices=devices)


@app.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        type = request.form.get("type", "").strip()
        status = request.form.get("status", "").strip()
        battery = request.form.get("battery", "0").strip()

        if not name or not type or not status:
            flash("Please fill in all required fields.", "warning")
        else:
            try:
                battery_value = int(battery)
            except ValueError:
                battery_value = 0

            service.create_device(name, type, status, battery_value)
            flash("Security device created successfully.", "success")
            return redirect(url_for("index"))

    return render_template("create.html", type_options=TYPE_OPTIONS, status_options=STATUS_OPTIONS)


@app.route("/edit/<int:device_id>", methods=["GET", "POST"])
def edit(device_id):
    device = service.get_device(device_id)
    if not device:
        flash("Device not found.", "danger")
        return redirect(url_for("index"))

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        type = request.form.get("type", "").strip()
        status = request.form.get("status", "").strip()
        battery = request.form.get("battery", "0").strip()

        if not name or not type or not status:
            flash("Please fill in all required fields.", "warning")
        else:
            try:
                battery_value = int(battery)
            except ValueError:
                battery_value = 0

            service.update_device(device_id, name, type, status, battery_value)
            flash("Security device updated successfully.", "success")
            return redirect(url_for("index"))

    return render_template(
        "edit.html",
        device=device,
        type_options=TYPE_OPTIONS,
        status_options=STATUS_OPTIONS,
    )


@app.route("/delete/<int:device_id>", methods=["POST"])
def delete(device_id):
    removed = service.delete_device(device_id)
    if removed:
        flash("Security device removed.", "success")
    else:
        flash("Unable to remove device.", "danger")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
