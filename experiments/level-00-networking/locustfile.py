from locust import HttpUser,task,constant

class ApiUser(HttpUser):
    wait_time = constant(0.1)

    @task
    def work(self):
        self.client.get("/work",timeout = 2)