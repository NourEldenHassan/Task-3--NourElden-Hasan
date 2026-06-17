from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt

console = Console()

job_database = {
    "Data Scientist": ["python", "sql", "machine learning", "statistics", "pandas"],
    "Web Developer": ["html", "css", "javascript", "react", "nodejs"],
    "DevOps Engineer": ["docker", "linux", "aws", "kubernetes", "git"],
    "Mobile Developer": ["flutter", "dart", "kotlin", "swift", "firebase"],
    "AI Engineer": ["python", "tensorflow", "deep learning", "nlp", "pytorch"],
    "Backend Developer": ["python", "java", "sql", "apis", "docker"],
    "Cybersecurity Analyst": ["linux", "networking", "python", "hacking", "security"],
}


def calculate_match(user_skills, job_skills):
    matched = sum(1 for skill in user_skills if skill in job_skills)
    percentage = (matched / len(job_skills)) * 100
    return percentage, matched


def collect_skills():
    console.print(Panel.fit(
        "[bold cyan]TECH CAREER RECOMMENDER[/bold cyan]\n[dim]DecodeLabs - Project 3[/dim]",
        border_style="cyan"
    ))

    console.print("\n[white]Enter your skills one by one. Type [bold]done[/bold] when finished (min 3 skills).[/white]\n")

    user_skills = []

    while True:
        skill = Prompt.ask(f"  [{len(user_skills)+1}] Enter skill").strip().lower()

        if skill == "done":
            if len(user_skills) < 3:
                console.print("  [red]Please enter at least 3 skills.[/red]")
                continue
            break

        if skill == "":
            continue

        if skill in user_skills:
            console.print(f"  [yellow]'{skill}' already added.[/yellow]")
            continue

        user_skills.append(skill)
        console.print(f"  [green]Added: {skill}[/green]")

    return user_skills


def show_results(results):
    console.print()
    table = Table(
        title="TOP CAREER RECOMMENDATIONS",
        title_style="bold magenta",
        border_style="magenta",
        show_lines=True,
    )

    table.add_column("Rank", justify="center", style="bold yellow")
    table.add_column("Job Role", style="bold cyan")
    table.add_column("Match", justify="left")
    table.add_column("Score", justify="right", style="bold")

    ranks = ["1st", "2nd", "3rd"]

    for i, (job, score, matched) in enumerate(results):
        rank = ranks[i] if i < 3 else str(i + 1)
        filled = int(score / 100 * 20)

        if score >= 60:
            bar_color = "green"
        elif score >= 30:
            bar_color = "yellow"
        else:
            bar_color = "red"

        bar = f"[{bar_color}]" + "#" * filled + "[/]" + "-" * (20 - filled)

        table.add_row(rank, job, bar, f"{score:.1f}%")

    console.print(table)


def main():
    user_skills = collect_skills()

    console.print(f"\n[bold]Your skills:[/bold] {', '.join(user_skills)}")

    with console.status("[bold green]Searching for best matches...[/bold green]", spinner="dots"):
        results = []
        for job_name, job_skills in job_database.items():
            score, matched = calculate_match(user_skills, job_skills)
            results.append((job_name, score, matched))

        results.sort(key=lambda x: x[1], reverse=True)

    show_results(results[:3])


if __name__ == "__main__":
    main()