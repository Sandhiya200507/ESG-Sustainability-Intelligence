from datetime import datetime
import time


class OrchestratorAgent:

    def __init__(self, agent_registry):
        self.agent_registry = agent_registry
        self.execution_logs = []

    # Execute one agent
    def run_agent(self, agent_name, input_data):

        start_time = datetime.now()
        start_clock = time.perf_counter()

        agent = self.agent_registry.get_agent(agent_name)

        self.agent_registry.update_status(agent_name, "running")

        try:
            self.agent_registry.validate_input(agent_name, input_data)

            result = agent.run(input_data)

            execution_time = round(
                time.perf_counter() - start_clock, 3
            )

            self.agent_registry.update_status(
                agent_name, "completed"
            )

            self.execution_logs.append({
                "agent": agent_name,
                "status": "completed",
                "start_time": start_time.isoformat(),
                "end_time": datetime.now().isoformat(),
                "execution_time_seconds": execution_time,
                "error": None
            })

            return result

        except Exception as error:

            execution_time = round(
                time.perf_counter() - start_clock, 3
            )

            self.agent_registry.update_status(
                agent_name, "failed", str(error)
            )

            self.execution_logs.append({
                "agent": agent_name,
                "status": "failed",
                "start_time": start_time.isoformat(),
                "end_time": datetime.now().isoformat(),
                "execution_time_seconds": execution_time,
                "error": str(error)
            })

            raise

    # Execute multiple agents in sequence with automatic retry
    def run_workflow(self, workflow_steps):

        if not isinstance(workflow_steps, list) or not workflow_steps:
            raise ValueError("Workflow steps must be a non-empty list")

        workflow_results = []

        for step in workflow_steps:

            agent_name = step.get("agent_name")
            input_data = step.get("input_data", {})

            if not agent_name:
                raise ValueError("Agent name is required")

            max_retries = 2
            attempt = 0
            success = False

            while attempt <= max_retries:

                try:
                    attempt += 1

                    result = self.run_agent(agent_name, input_data)

                    workflow_results.append({
                        "agent_name": agent_name,
                        "status": "completed",
                        "attempts": attempt,
                        "result": result
                    })

                    success = True
                    break

                except Exception as error:

                    if attempt > max_retries:

                        workflow_results.append({
                            "agent_name": agent_name,
                            "status": "failed",
                            "attempts": attempt,
                            "error": str(error)
                        })

            if not success:
                return {
                    "workflow_status": "failed",
                    "completed_steps": sum(
                        item["status"] == "completed"
                        for item in workflow_results
                    ),
                    "total_steps": len(workflow_steps),
                    "results": workflow_results
                }

        return {
            "workflow_status": "completed",
            "completed_steps": len(workflow_results),
            "total_steps": len(workflow_steps),
            "results": workflow_results
        }

# Complete PDF ESG analysis workflow
    def run_pdf_analysis(self, uploaded_file, query, company_name=None):

        # Step 1: Extract PDF content
        extraction_result = self.run_agent(
            "document_extraction",
            {"uploaded_file": uploaded_file}
        )

        pages = extraction_result["pages"]

        # Step 2: Combine extracted text
        full_text = "\n".join(
            page["text"] for page in pages
        )

        # Step 3: Map ESG categories
        mapping_result = self.run_agent(
            "esg_mapping",
            {"text": full_text}
        )

        # Step 4: Prepare documents for RAG
        documents = [
            {
                "text": page["text"],
                "source": extraction_result["file_name"],
                "page_number": page["page_number"]
            }
            for page in pages
        ]

        # Step 5: Retrieve relevant evidence
        rag_result = self.run_agent(
            "rag",
            {
                "query": query,
                "documents": documents
            }
        )

        evidence = rag_result.get("evidence", [])

        # Step 6: Prepare answer using retrieved PDF evidence
        answer_text = "\n".join(
            item.get("text", "")
            for item in evidence
            if item.get("text", "").strip()
        )

        answers = [
            {
                "question": query,
                "answer": answer_text,
                "evidence": evidence
            }
        ]

        # Step 7: Verify supporting evidence
        verification_result = self.run_agent(
            "verification",
            {"answers": answers}
        )

        # Step 8: Check compliance completeness
        compliance_result = self.run_agent(
            "compliance",
            {"answers": answers}
        )

        # Step 9: Generate ESG report
        if not company_name:
            company_name = uploaded_file.name.rsplit(".", 1)[0]

        report_result = self.run_agent(
            "report_generation",
            {
                "company_name": company_name,
                "esg_results": mapping_result,
                "evidence": evidence,
                "verification": verification_result,
                "compliance": compliance_result
            }
        )

        # Step 10: Return complete workflow results
        return {
            "workflow_status": "completed",
            "extraction": extraction_result,
            "esg_mapping": mapping_result,
            "evidence": rag_result,
            "verification": verification_result,
            "compliance": compliance_result,
            "report": report_result
        }
    
# Get execution logs
    def get_execution_logs(self):
        return self.execution_logs

    # Get execution summary
    def get_execution_summary(self):

        total = len(self.execution_logs)

        completed = sum(
            log["status"] == "completed"
            for log in self.execution_logs
        )

        failed = sum(
            log["status"] == "failed"
            for log in self.execution_logs
        )

        return {
            "total_executions": total,
            "completed": completed,
            "failed": failed,
            "success_rate": round(
                (completed / total) * 100, 2
            ) if total else 0
        }
    
        