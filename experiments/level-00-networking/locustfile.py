
from locust import HttpUser, task, constant
from gevent.pool import Group
from locust.exception import StopUser
from requests.adapters import HTTPAdapter


class WebsiteUser(HttpUser):
    wait_time = constant(0)

    def on_start(self):
        adapter = HTTPAdapter(
            pool_connections=10,
            pool_maxsize=100
        )

        self.client.mount("http://", adapter)

    @task
    def send_burst(self):
        group = Group()

        for i in range(100):
            group.spawn(
                self.client.get,
                "/memory",
                name="/memory"
            )

        group.join()

        raise StopUser()
