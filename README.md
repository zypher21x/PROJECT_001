# Project 001 — Drone Mission Management System

A Python-based drone mission management and simulation system.

Project 001 is a self-contained Python drone mission management system. Given a mission request, it evaluates the request, assesses feasibility, selects a drone for the mission from the drone fleet, and executes the mission. This program is fully self-contained and requires no internet to use. Given latitude and longitude for source and destination, it can calculate distances over the globe locally using the Haversine formula. It relies on no external API. 

## Tech stack

- Python 3
- Object-Oriented Programming
- Dataclasses
- Pytest
- CSV/File IO
- Python 'math' module

## Features

- Quadrotor and fixed-wing drone models
- Fleet initialization and drone selection
- Mission feasibility analysis
- Geographic distance calculations
- Payload and range constraints
- Mission pricing
- Mission execution simulation
- Custom exception handling
- Automated tests with pytest

## Design Highlights

- Uses Haversine formula
- Has coherent inheritance
- Function for determining mission feasibility
- Logic separation
- Smart unit tests

## Project Structure

- `drone.py` — Base drone class
- `quad_drone.py` — Quadrotor drone implementation
- `fixed_wing_drone.py` — Fixed-wing drone implementation
- `mission.py` — Mission and mission-request models
- `fleet_manager.py` — Fleet initialization and drone selection
- `location.py` — Geographic distance calculations
- `pricing.py` — Mission pricing
- `execute_mission.py` — Mission execution
- `control.py` — User interaction and input control
- `exceptions.py` — Custom exceptions
- `airports.csv` — Airport/location data
- `test_*.py` — Automated test suite

## How it works

`drone.py` defines the parent class `Drone`. Both classes `QuadDrone` and `FixedWingDrone` inherit from `Drone`. `QuadDrone` has a maximum range of 150 km at a stretch and can carry a maximum payload of 25 kg. It can recharge itself automatically at the recharge station available in every city where it operates. `FixedWingDrone` has a maximum range of 15000 km and can carry payloads of up to 1000 kg. `Mission` class is a dataclass that has all attributes a mission request needs. `exceptions.py` defines all custom exceptions.

`location.py` is where all the geographic logic lives. And, this file is responsible for calculating the distance between any two coordinates. It has the main distance function that uses the Haversine formula to calculate the distance between any two points on the globe. It also contains helper functions to calculate distance between two airports, and from the quad drone to its nearest warehouse and charging station. pricing.py has exactly one responsibility, that is, given a `MissionRequest` object, calculate the price for completing the mission.

`fleet_manager.py` initializes the fleet of 40 quad drones and 15 fixed wing drones. It then initializes a `Mission` object with a unique `mission_id`. Based on the mission request, fleet manager first uses the functions from `location.py` to choose which class of drone to use and then chooses the drone itself best suited for the mission. 

The program has only one user interface, `control.py`. Through `control.py`, it takes input as `MissionRequest` object. The user is asked for payload weight, their latitude, longitude and the latitude and longitude of the destination. If it is a mission that requires fixed wing drone, it asks if user wants express service, followed by a confirmation request. It then uses the `execute_mission` function from the `execute_mission.py` file. 

The `execute_mission.py` first determines that the route is a valid one through the helper function `mission_feasible`. If so, it executes the mission, giving the user an account of each stage of the mission. 

The program also contains a test suite that uses pytest to conduct unit tests in the following modules: `execute_mission.py`, `fleet_manager.py`, `pricing.py`, and `location.py`.

## Testing

The project uses `pytest` for automated testing.

Run the test suite with: `pytest`

### Test results

25 tests passed successfully.


## How to run

`python3 control.py`


## What I learned

I learned basic Object-Oriented Programming through this project.
I learned how to write many individual files and connect them all
together. I broke one problem into many different modules and 
by working one piece at a time, brought it all together. I learned how to write custom exceptions and dataclasses.

## Known limitations

1. This program is time agnostic. It has no sense of time whatsoever.
2. Quad drone service is available to only 10 cities worldwide.
3. The estimate_range function is not very accurate and does     not take payload into account.
4. It cannot perform multiple missions independently. It can perform only one mission at once. 