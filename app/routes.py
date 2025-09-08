from datetime import datetime
from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required
from .models import db, Doctor, Patient, Appointment


main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    return redirect(url_for("main.dashboard"))


@main_bp.route("/dashboard")
@login_required
def dashboard():
    doctor_count = Doctor.query.count()
    patient_count = Patient.query.count()
    upcoming_count = (
        Appointment.query.filter(Appointment.scheduled_time >= datetime.utcnow()).count()
    )
    return render_template(
        "dashboard.html",
        doctor_count=doctor_count,
        patient_count=patient_count,
        upcoming_count=upcoming_count,
    )


# Doctors CRUD
@main_bp.route("/doctors")
@login_required
def doctors_list():
    doctors = Doctor.query.order_by(Doctor.full_name).all()
    return render_template("doctors/list.html", doctors=doctors)


@main_bp.route("/doctors/create", methods=["GET", "POST"])
@login_required
def doctors_create():
    if request.method == "POST":
        doctor = Doctor(
            full_name=request.form.get("full_name", "").strip(),
            specialty=request.form.get("specialty", "").strip(),
            phone=request.form.get("phone"),
            email=request.form.get("email"),
        )
        db.session.add(doctor)
        db.session.commit()
        flash("Doctor created", "success")
        return redirect(url_for("main.doctors_list"))
    return render_template("doctors/form.html")


@main_bp.route("/doctors/<int:doctor_id>/edit", methods=["GET", "POST"])
@login_required
def doctors_edit(doctor_id: int):
    doctor = db.session.get(Doctor, doctor_id)
    if not doctor:
        flash("Doctor not found", "danger")
        return redirect(url_for("main.doctors_list"))
    if request.method == "POST":
        doctor.full_name = request.form.get("full_name", "").strip()
        doctor.specialty = request.form.get("specialty", "").strip()
        doctor.phone = request.form.get("phone")
        doctor.email = request.form.get("email")
        db.session.commit()
        flash("Doctor updated", "success")
        return redirect(url_for("main.doctors_list"))
    return render_template("doctors/form.html", doctor=doctor)


@main_bp.route("/doctors/<int:doctor_id>/delete", methods=["POST"])
@login_required
def doctors_delete(doctor_id: int):
    doctor = db.session.get(Doctor, doctor_id)
    if doctor:
        db.session.delete(doctor)
        db.session.commit()
        flash("Doctor deleted", "success")
    return redirect(url_for("main.doctors_list"))


# Patients CRUD
@main_bp.route("/patients")
@login_required
def patients_list():
    patients = Patient.query.order_by(Patient.full_name).all()
    return render_template("patients/list.html", patients=patients)


@main_bp.route("/patients/create", methods=["GET", "POST"])
@login_required
def patients_create():
    if request.method == "POST":
        patient = Patient(
            full_name=request.form.get("full_name", "").strip(),
            date_of_birth=datetime.strptime(request.form.get("date_of_birth"), "%Y-%m-%d").date(),
            gender=request.form.get("gender"),
            phone=request.form.get("phone"),
            email=request.form.get("email"),
            address=request.form.get("address"),
        )
        db.session.add(patient)
        db.session.commit()
        flash("Patient created", "success")
        return redirect(url_for("main.patients_list"))
    return render_template("patients/form.html")


@main_bp.route("/patients/<int:patient_id>/edit", methods=["GET", "POST"])
@login_required
def patients_edit(patient_id: int):
    patient = db.session.get(Patient, patient_id)
    if not patient:
        flash("Patient not found", "danger")
        return redirect(url_for("main.patients_list"))
    if request.method == "POST":
        patient.full_name = request.form.get("full_name", "").strip()
        patient.date_of_birth = datetime.strptime(request.form.get("date_of_birth"), "%Y-%m-%d").date()
        patient.gender = request.form.get("gender")
        patient.phone = request.form.get("phone")
        patient.email = request.form.get("email")
        patient.address = request.form.get("address")
        db.session.commit()
        flash("Patient updated", "success")
        return redirect(url_for("main.patients_list"))
    return render_template("patients/form.html", patient=patient)


@main_bp.route("/patients/<int:patient_id>/delete", methods=["POST"])
@login_required
def patients_delete(patient_id: int):
    patient = db.session.get(Patient, patient_id)
    if patient:
        db.session.delete(patient)
        db.session.commit()
        flash("Patient deleted", "success")
    return redirect(url_for("main.patients_list"))


# Appointments CRUD
@main_bp.route("/appointments")
@login_required
def appointments_list():
    appointments = (
        Appointment.query.order_by(Appointment.scheduled_time.desc())
        .all()
    )
    doctors = Doctor.query.order_by(Doctor.full_name).all()
    patients = Patient.query.order_by(Patient.full_name).all()
    return render_template("appointments/list.html", appointments=appointments, doctors=doctors, patients=patients)


@main_bp.route("/appointments/create", methods=["POST"])
@login_required
def appointments_create():
    appointment = Appointment(
        scheduled_time=datetime.strptime(request.form.get("scheduled_time"), "%Y-%m-%dT%H:%M"),
        reason=request.form.get("reason"),
        doctor_id=int(request.form.get("doctor_id")),
        patient_id=int(request.form.get("patient_id")),
    )
    db.session.add(appointment)
    db.session.commit()
    flash("Appointment created", "success")
    return redirect(url_for("main.appointments_list"))


@main_bp.route("/appointments/<int:appointment_id>/update", methods=["POST"])
@login_required
def appointments_update(appointment_id: int):
    appointment = db.session.get(Appointment, appointment_id)
    if appointment:
        appointment.scheduled_time = datetime.strptime(request.form.get("scheduled_time"), "%Y-%m-%dT%H:%M")
        appointment.reason = request.form.get("reason")
        appointment.doctor_id = int(request.form.get("doctor_id"))
        appointment.patient_id = int(request.form.get("patient_id"))
        appointment.status = request.form.get("status", appointment.status)
        db.session.commit()
        flash("Appointment updated", "success")
    return redirect(url_for("main.appointments_list"))


@main_bp.route("/appointments/<int:appointment_id>/delete", methods=["POST"])
@login_required
def appointments_delete(appointment_id: int):
    appointment = db.session.get(Appointment, appointment_id)
    if appointment:
        db.session.delete(appointment)
        db.session.commit()
        flash("Appointment deleted", "success")
    return redirect(url_for("main.appointments_list"))
