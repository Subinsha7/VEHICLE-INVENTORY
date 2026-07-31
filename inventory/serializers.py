from datetime import date
from rest_framework import serializers
from .models import Booking, Vehicle


class VehicleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehicle
        fields = "__all__"


class BookingSerializer(serializers.ModelSerializer):
    vehicle = serializers.StringRelatedField(read_only=True)
    vehicle_id = serializers.PrimaryKeyRelatedField(
        queryset=Vehicle.objects.all(),
        source="vehicle",
        write_only=True
    )

    class Meta:
        model = Booking
        fields = [
            "id",
            "customer_name",
            "customer_phone",
            "start_date",
            "end_date",
            "total_amount",
            "vehicle",
            "vehicle_id",
        ]
        read_only_fields = ["total_amount"]

    def validate_customer_phone(self, value):
        if not value.isdigit():
            raise serializers.ValidationError(
                "Phone number should contain only digits."
            )
        if len(value) != 10:
            raise serializers.ValidationError(
                "Phone number must be exactly 10 digits."
            )

        return value

    def validate(self, data):
        vehicle = data["vehicle"]
        active_booking = Booking.objects.filter(
            vehicle=vehicle,
            end_date__gte=date.today()
        ).exists()
        vehicle.is_available = not active_booking
        vehicle.save(update_fields=["is_available"])
        if not vehicle.is_available:
            raise serializers.ValidationError({
                "vehicle": "This vehicle is currently unavailable."
            })

        if data["start_date"] < date.today():
            raise serializers.ValidationError({
                "start_date": "Start date cannot be in the past."
            })

        if data["end_date"] <= data["start_date"]:
            raise serializers.ValidationError({
                "end_date": "End date must be after start date."
            })

        overlap = Booking.objects.filter(
            vehicle=vehicle,
            start_date__lt=data["end_date"],
            end_date__gt=data["start_date"]
        )
        if self.instance:
            overlap = overlap.exclude(pk=self.instance.pk)

        if overlap.exists():
            raise serializers.ValidationError({
                "vehicle": "Vehicle is already booked for these dates."
            })

        return data

    def create(self, validated_data):
        vehicle = validated_data["vehicle"]
        days = (
            validated_data["end_date"] -
            validated_data["start_date"]
        ).days

        validated_data["total_amount"] = (
            days * vehicle.price_per_day
        )

        booking = Booking.objects.create(**validated_data)
        vehicle.is_available = False
        vehicle.save(update_fields=["is_available"])

        return booking