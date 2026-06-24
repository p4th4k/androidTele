# Android Telemetry System

A lightweight Android telemetry system built on top of a custom application-layer protocol. The project collects device telemetry data from an Android phone using Termux and transmits it to a central server for monitoring and analysis.

## Table Of Contents
- [Features](#features)
- [Telemetry Data Collected](#telemetry-data-collected)
- [Architecture](#architecture)
- [Technologies Used](#technologies-used)
- [Example Output](#example-output)

## Features

- Collects telemetry data directly from an Android device using Termux
- Uses a custom application-layer protocol for communication
- Real-time telemetry transmission
- Client-server architecture
- Event-driven networking
- No external dependencies for protocol communication
- Extensible telemetry collection framework

## Telemetry Data Collected

### Battery Information
- Battery Percentage
- Battery Temperature
- Charging Status

### CPU Information
- CPU Usage
- System Load Average

### Memoery Information
- RAM Usage
- Available Memory
- Total Memory

### Storage Information
- Used Storage
- Free Storage
- Total Storage

### System Information
- Device Uptime

### Location Information
- Latitude
- Longitude
- Altitude
- Speed
- Bearing
- GPS Accuracy

### Wi-Fi Information
- Connected SSID
- Signal Strength

### Cellular Information
- Mobile Network Type
- Mobile Operator
- Cell Information

### Internet Information
- Public IP Address
- Download Speed
- Upload Speed

## Architecture

The project follows a multi-client server architecture.

The Android device acts as the telemetry client responsible for collecting system information and transmitting it to a central server.

The server receives telemetry packets, processes incoming data, and presents the information through a monitoring dashboard.

```
┌─────────────────┐        ┌─────────────────┐
│ Android Device 1│        | Android Device 2|
| ( Termux )      |        | ( Termux )      |
└────────┬────────┘        └────────┬────────┘
         |                          |
         |                          |
         |--------------------------|
                    |
                    |
                    V
            ┌─────────────────┐
            | Telemetry Server|
            └────────┬────────┘
                     |
                     |
                     |
            ┌─────────────────┐
            | CLI Dashboard   |
            └─────────────────┘
```

## Technologies Used
- Python
- TCP Sockets
- Custom Application Layer Protocol
- Python Selectors
- Termux
- Linux Networking Concepts

## Example Output

![Example Output](./img/output.png)