import random
import string

from locust import HttpUser, task, between


def create_term_payload():
    identifier = ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))
    return {
        "title": f"term_{identifier}",
        "definition": f"Test definition for term_{identifier}",
        "source_link": f"https://example.com/{identifier}"
    }


def create_search_keyword():
    suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))
    return f"test_{suffix}"


def get_task_distribution():
    return (6, 3, 1)


class GlossaryRestUser(HttpUser):
    wait_time = between(1, 3)

    GET_WEIGHT, CREATE_WEIGHT, UPDATE_WEIGHT = get_task_distribution()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.created_term_ids = []

    @task(GET_WEIGHT)
    def fetch_all_terms(self):
        with self.client.get("/", catch_response=True, name="REST Get All Terms") as resp:
            if resp.status_code == 200:
                resp.success()
            else:
                resp.failure("error")

    @task(CREATE_WEIGHT)
    def add_new_term(self):
        term_payload = create_term_payload()
        term_keyword = create_search_keyword()

        with self.client.post(f"/term/{term_keyword}", json=term_payload, catch_response=True, name="REST Create Term") as resp:
            if resp.status_code == 200:
                resp.success()
                self.created_term_ids.append(term_keyword)
            else:
                resp.failure("error")

    @task(UPDATE_WEIGHT)
    def modify_existing_term(self):
        if not self.created_term_ids:
            return

        selected_term = random.choice(self.created_term_ids)
        update_payload = {
            "definition": f"Updated definition for {selected_term}",
            "source_link": f"https://updated.com/{selected_term}"
        }

        with self.client.put(f"/term/{selected_term}", json=update_payload, catch_response=True, name="REST Update Term") as resp:
            if resp.status_code == 200:
                resp.success()
            elif resp.status_code == 404:
                resp.success()
                if selected_term in self.created_term_ids:
                    self.created_term_ids.remove(selected_term)
            else:
                resp.failure("error")