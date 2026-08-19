"""
Name: Ryan Tang
Class: CSE 163
Assignment: Project Part 3 - Report and Code
Topic: How to choose the correct
players in your fantasy football league
based on the environmental factors of
an NFL game
Task: Hypothesis testing and ANOVA
GitHub: https://github.com/cheungfunfan/cse163project.git
"""
import pandas as pd
import pingouin as pg
from scipy.stats import binomtest


nfl_dataset = pd.read_csv("pbp-2025.csv")


def roof_type_question(dataset: pd.DataFrame = None) -> None:
    """
    Takes a dataset and creates a new dataset using rush
    and pass attempts as filters. Then create a new column
    with rows of either 'run' or 'pass' depending if there
    was a rush attempt. Run a chi-squared indpendence analysis
    and print it.
    """
    print("-" * 60)
    print("Roof type hypothesis test:\n")
    plays = dataset[(dataset["rush_attempt"] == 1) |
                    (dataset["pass_attempt"] == 1)].copy()
    plays["play_type"] = plays["rush_attempt"].map({1: "run", 0: "pass"})
    plays["roof_type"] = plays["roof"].map(
        {"dome": "indoors", "closed": "indoors", "outdoors": "outdoors"})

    expected, observed, stats = pg.chi2_independence(
        data=plays, x="roof_type", y="play_type")

    print(observed)
    print()
    print(stats)
    print("-" * 60)


def wind_speed_question(dataset: pd.DataFrame = None) -> None:
    """
    Takes a dataset and creates a new dataset with all
    pass plays with wind and complete pass data. Create buckets
    based on 'low' and 'high' wind and create a new column
    depicting whether a pass was complete or incomplete.
    Run a chi-squared independence analysis and print it.
    Then run the Pingouin correlation function to test
    the entire dataset with no buckets and print the results.
    """
    print("-" * 60)
    print("Wind speed hypothesis test:\n")
    pass_plays = dataset[dataset["pass_attempt"] == 1].dropna(
        subset=["wind", "complete_pass"]).copy()

    pass_plays["wind_bucket"] = "low"
    pass_plays.loc[pass_plays["wind"] >= 10, "wind_bucket"] = "high"

    pass_plays["result"] = pass_plays["complete_pass"].map(
        {1: "complete", 0: "incomplete"})

    expected, observed, stats = pg.chi2_independence(
        data=pass_plays, x="wind_bucket", y="result")

    print(observed)
    print()
    print(stats)
    print()
    result = pg.corr(pass_plays["wind"], pass_plays["complete_pass"])
    print(result)
    print("-" * 60)


def home_advantage_question(dataset: pd.DataFrame = None) -> None:
    """
    Takes a dataset and filters based on unique games. Run a
    binomial distribution test to determine if the home
    advantage statistic is valid and print the result.
    """
    print("-" * 60)
    print("Home advantage hypothesis test:\n")
    completed_games = dataset.drop_duplicates(subset="game_id")

    home_wins = (completed_games["home_score"] >
                 completed_games["away_score"]).sum()
    away_wins = (completed_games["home_score"] <
                 completed_games["away_score"]).sum()

    result = binomtest(
        k=home_wins, n=home_wins + away_wins)
    print(result)
    print("-" * 60)


def temperature_points_question(dataset: pd.DataFrame = None) -> None:
    """
    Takes a dataset and filters based on unique games and
    checks if the rows have a temperature recording. Then
    run a correlation function to see if temperature
    affects the number of points in a game and print
    the result.
    """
    print("-" * 60)
    print("Temperature total points hypothesis test:\n")
    completed_games = dataset.drop_duplicates(
        subset="game_id").dropna(subset=["temp"])

    completed_games["total_points"] = completed_games["home_score"]
    + completed_games["away_score"]

    result = pg.corr(completed_games["temp"], completed_games["total_points"])
    print(result)
    print("-" * 60)


def main():
    pass


if __name__ == "__main__":
    main()
