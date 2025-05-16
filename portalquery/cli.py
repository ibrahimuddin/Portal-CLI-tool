from typing import Optional
import typer
from query import ProjectDataAnalyser 

'''
Features that need to be added : 

1. Filter queries by project-type (HPC/ RDS)
2. Use PORTAL API instead of generated txt file
'''
app = typer.Typer()
analyser = ProjectDataAnalyser("data/202502-results.txt")

def display_field(df,field,valid_fields):
    if field not in valid_fields:
        typer.echo(f"❌ Invalid field: {field}. Must be one of {valid_fields}.")
        raise typer.Exit(code=1)
    
    print(analyser.get_array(df,field))
    

@app.command()
def empty_meta_data(field: str = typer.Option(
    "name",
    "--field",
    "-f",
    help="Column to display",
    case_sensitive=True,
    prompt=False
)):
    VALID_FIELDS=["id", "name", "metadata", "pi"]

    display_field(analyser.empty_meta_data,field,VALID_FIELDS)

@app.command()
def projects_without_pi(field: str = typer.Option(
    "name",
    "--field",
    "-f",
    help="Column to display",
    case_sensitive=True,
    prompt=False
)):
    VALID_FIELDS=["id", "name", "metadata", "pi"]

    display_field(analyser.projects_without_pi,field,VALID_FIELDS)

@app.command()
def contains_end_date(field: str = typer.Option(
    "name",
    "--field",
    "-f",
    help="Column to display",
    case_sensitive=True,
    prompt=False
)):
    VALID_FIELDS=["id", "name", "metadata", "pi", "end-date", "parsed-date"]
    
    display_field(analyser.contains_end_date,field, VALID_FIELDS)

@app.command()
def expired_projects(field: str = typer.Option(
    "name",
    "--field",
    "-f",
    help="Column to display",
    case_sensitive=True,
    prompt=False
)):
    VALID_FIELDS=["id", "name", "metadata", "pi", "end-date", "parsed-date"]

    display_field(analyser.expired_projects,field, VALID_FIELDS)

@app.command()
def invalid_or_no_end_date(field: str = typer.Option(
    "name",
    "--field",
    "-f",
    help="Column to display",
    case_sensitive=True,
    prompt=False
)):
    VALID_FIELDS=["id", "name", "metadata", "pi", "end-date", "parsed-date"]

    display_field(analyser.invalid_or_no_end_date, field, VALID_FIELDS)


if __name__ == "__main__":
    app()