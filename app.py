from src.graph import app_graph


def main():
    job_input = input("Paste a job URL or job description:\n> ").strip()
    if not job_input:
        print("No input provided. Exiting.")
        return

    print("\nRunning OutreachPilot...\n")
    result = app_graph.invoke({"job_input": job_input})

    job = result.get("job_summary", {})
    print(f"Company: {job.get('company_name', 'Unknown')}")
    print(f"Role: {job.get('role_title', 'Unknown')}")
    print(f"Matched Projects: {[p['project_name'] for p in result.get('matched_projects', [])]}")
    print(f"Critique Score: {result.get('critique_score')}/10")
    print(f"Revisions: {result.get('revision_count')}")
    print(f"Feedback: {result.get('critique_feedback')}\n")
    print("--- Final Outreach Email ---")
    print(result.get("draft_email", ""))


if __name__ == "__main__":
    main()