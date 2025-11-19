from locust import HttpUser, task, between


class N11SearchUser(HttpUser):
    wait_time = between(1, 3)

    @task(3)
    def search_phone(self):
        response = self.client.get("/arama?q=telefon")
        assert response.status_code == 200

    @task(1)
    def search_empty(self):
        response = self.client.get("/arama?q=")
        assert response.status_code == 200
