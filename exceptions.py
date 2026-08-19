# Custom exceptions.
class BatteryTooLowError(Exception):
    """
    raises when battery is too low to complete mission
    """

    pass


class QuadNotAvailableInCityError(Exception):
    """
    raises when person tries to call quad from a place where
    it is not yet available.
    """

    pass


class PayloadTooHeavyError(Exception):
    """
    raises when intended payload exceeds max payload
    """

    pass


class OutOfRangeError(Exception):
    """
    raises when distance to destination exceeds remaining
    range
    """

    pass


class NoDroneAvailableError(Exception):
    """
    raises when no drone is available to execute mission
    """

    pass