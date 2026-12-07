from datetime import datetime


class AgentRegistry:

    def __init__(self):
        self.agents = {}

    def register_agent(
        self,
        name,
        agent,
        input_schema=None,
        output_schema=None,
        tools=None
    ):

        if not name or not isinstance(name, str):
            raise ValueError("Agent name must be a valid string")

        if name in self.agents:
            raise ValueError(f"{name} is already registered")

        if agent is None:
            raise ValueError("Agent instance cannot be empty")

        self.agents[name] = {
            "instance": agent,
            "input_schema": input_schema or {},
            "output_schema": output_schema or {},
            "tools": tools or [],
            "status": "idle",
            "error": None,
            "logs": [],
            "registered_at": datetime.now().astimezone().isoformat()
        }

        self._add_log(name, "registered")

    def get_agent(self, name):

        if name not in self.agents:
            raise ValueError(f"{name} is not registered")

        return self.agents[name]["instance"]

    def validate_input(self, name, input_data):

        if name not in self.agents:
            raise ValueError(f"{name} is not registered")

        if not isinstance(input_data, dict):
            raise ValueError("Agent input must be a dictionary")

        schema = self.agents[name]["input_schema"]

        type_mapping = {
            "string": str,
            "dict": dict,
            "list": list,
            "number": (int, float),
            "integer": int,
            "boolean": bool
        }

        errors = []

        for field, expected_type in schema.items():

            if field not in input_data:
                errors.append(f"Missing input field: {field}")
                continue

            if expected_type not in type_mapping:
                continue

            actual_type = type_mapping[expected_type]
            value = input_data[field]

            if not isinstance(value, actual_type):
                errors.append(
                    f"{field} must be of type {expected_type}"
                )

            elif expected_type == "number" and isinstance(value, bool):
                errors.append(f"{field} must be a number")

        if errors:
            raise ValueError("; ".join(errors))

        return True

    def _add_log(self, name, status, error=None):

        self.agents[name]["logs"].append({
            "status": status,
            "error": error,
            "timestamp": datetime.now().astimezone().isoformat()
        })

    def update_status(self, name, status, error=None):

        if name not in self.agents:
            raise ValueError(f"{name} is not registered")

        allowed_statuses = [
            "idle",
            "running",
            "completed",
            "failed"
        ]

        if status not in allowed_statuses:
            raise ValueError(f"Invalid agent status: {status}")

        self.agents[name]["status"] = status
        self.agents[name]["error"] = error

        self._add_log(name, status, error)

    def get_agent_details(self, name):

        if name not in self.agents:
            raise ValueError(f"{name} is not registered")

        details = self.agents[name]

        return {
            "input_schema": details["input_schema"],
            "output_schema": details["output_schema"],
            "tools": details["tools"],
            "status": details["status"],
            "error": details["error"],
            "logs": details["logs"],
            "registered_at": details["registered_at"]
        }

    def list_agents(self):

        return {
            name: self.get_agent_details(name)
            for name in self.agents
        }