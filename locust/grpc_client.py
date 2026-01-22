import grpc
import sys
import os
import random
import string
import time
from locust import User, task, between, events

sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'grpc'))
import glossary_pb2
import glossary_pb2_grpc


BLOCKCHAIN_TERMS = ['smart_contract', 'dapp', 'gas', 'wallet', 'liquidity_pool', 'amm', 'yield_farming', 'erc20', 'consensus', 'tvl']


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


def build_grpc_term(term_data):
    return glossary_pb2.Term(
        title=term_data["title"],
        definition=term_data["definition"],
        source_link=term_data["source_link"]
    )


class GlossaryGrpcUser(User):
    wait_time = between(1, 3)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.available_terms = BLOCKCHAIN_TERMS.copy()
        self.channel = grpc.insecure_channel('localhost:50051')
        self.stub = glossary_pb2_grpc.TermsServiceStub(self.channel)

    def _emit_request_metrics(self, endpoint_name, request_func, *args, **kwargs):
        start_time = time.time()
        try:
            request_func(*args, **kwargs)
            elapsed_ms = max(1, int((time.time() - start_time) * 1000))
            events.request.fire(
                request_type="grpc",
                name=endpoint_name,
                response_time=elapsed_ms,
                response_length=0,
                exception=None,
            )
        except Exception as error:
            elapsed_ms = max(1, int((time.time() - start_time) * 1000))
            events.request.fire(
                request_type="grpc",
                name=endpoint_name,
                response_time=elapsed_ms,
                response_length=0,
                exception=error,
            )
            raise

    @task(6)
    def fetch_all_terms(self):
        self._emit_request_metrics(
            "gRPC  All",
            self.stub.GetAllTerms,
            glossary_pb2.Empty()
        )

    @task(3)
    def add_new_term(self):
        term_payload = create_term_payload()
        grpc_term = build_grpc_term(term_payload)

        self._emit_request_metrics(
            "gRPC Term",
            self.stub.CreateTerm,
            glossary_pb2.CreateTermRequest(
                keyword=create_search_keyword(),
                term=grpc_term
            )
        )

    @task(1)
    def modify_existing_term(self):
        if not self.available_terms:
            return

        selected_term = random.choice(self.available_terms)
        term_updates = glossary_pb2.TermUpdate(
            definition=f"Updated definition for {selected_term}",
            source_link=f"https://updated.com/{selected_term}"
        )

        self._emit_request_metrics(
            "gRPC Update",
            self.stub.UpdateTerm,
            glossary_pb2.UpdateTermRequest(
                keyword=selected_term,
                term_update=term_updates
            )
        )