from locust import HttpUser, constant_throughput, task
import pytest

base_url = "https://cnt-integration-tests-server.azurewebsites.net/hostingstart.html"


class WebsiteUser(HttpUser):
    host = base_url
    wait_time = constant_throughput(1)

    @task
    def mainPage(self):
        self.client.get("/", name="Homepage")