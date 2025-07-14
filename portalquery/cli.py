from typing import Optional
import typer
from .query import ProjectDataAnalyser 

import argparse

app = typer.Typer()
analyser = ProjectDataAnalyser()

def display_field(df,field,valid_fields):
    if field not in valid_fields:
        typer.echo(f"❌ Invalid field: {field}. Must be one of {valid_fields}.")
        raise typer.Exit(code=1)
    
    print(analyser.get_array(df,field))

def create_parser(df,valid_fields, description):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument(
        "--field", "-f",
        default="name",
        help="Column to display"
    )
    args = parser.parse_args()
    display_field(df,args.field,valid_fields)

def empty_meta_data_main():
    VALID_FIELDS=["id", "name", "metadata", "pi_id"]

    create_parser(df=analyser.empty_meta_data,valid_fields=VALID_FIELDS,description="Query for projects with empty metadata")

def projects_without_pi_main():
    VALID_FIELDS=["id", "name", "metadata", "pi_id"]

    create_parser(df=analyser.projects_without_pi, valid_fields=VALID_FIELDS, description="Query for those projects without a PI listed")

def contains_end_date_main():
    VALID_FIELDS=["id", "name", "metadata", "pi_id", "end-date", "parsed-date"]

    create_parser(df=analyser.contains_end_date, valid_fields=VALID_FIELDS, description="Query for projects that contain an end date")

def expired_projects_main():
    VALID_FIELDS=["id", "name", "metadata", "pi_id", "end-date", "parsed-date"]

    create_parser(df=analyser.expired_projects, valid_fields=VALID_FIELDS, description="Query for projects that are expired")

def invalid_or_no_end_date_main():
    VALID_FIELDS=["id", "name", "metadata", "pi_id", "end-date", "parsed-date"]

    create_parser(df=analyser.invalid_or_no_end_date, valid_fields=VALID_FIELDS, description="Query for projects with an invalid, or no end date")
