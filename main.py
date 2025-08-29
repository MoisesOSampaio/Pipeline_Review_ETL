from src.Controller.Controller import Controller
from src.Services import ReviewService
from src.Drivers.Extract import ExtractDriver
controller = Controller(ReviewService, ExtractDriver)
controller.etl()