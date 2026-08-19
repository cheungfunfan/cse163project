"""
Name: Ryan Tang
Class: CSE 163
Assignment: Project Part 3 - Report and Code
Topic: How to choose the correct
players in your fantasy football league
based on the environmental factors of
an NFL game
Task: Test and visual stats file
GitHub: https://github.com/cheungfunfan/cse163project.git
"""
import os
import nfl_project
import challenge_goal
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


nfl_dataset = pd.read_csv("pbp-2025.csv")


def visual_stats(dataset):
    """
    Creates lineplots based on the given NFL dataset on
    points per week for home and away games for comparison.
    """
    current_folder = os.path.dirname(os.path.abspath(__file__))
    x_weeks = range(0, 22, 1)

    filtered_data = dataset[
        (dataset["play_type_nfl"] == "END_GAME") &
        (dataset["location"] == "Home")]
    new_data = filtered_data[["week", "total_home_score", "total_away_score"]]

    sns.relplot(data=new_data, x=new_data["week"],
                y=new_data["total_home_score"].astype(float), kind="line")
    plt.xticks(x_weeks)
    plt.xticks(rotation=-45)

    image_path = os.path.join(current_folder, "home_score.png")
    plt.savefig(image_path)
    plt.close()

    sns.relplot(data=new_data, x=new_data["week"],
                y=new_data["total_away_score"], kind="line")
    plt.xticks(x_weeks)
    plt.xticks(rotation=-45)

    image_path = os.path.join(current_folder, "away_score.png")
    plt.savefig(image_path)


def main():
    nfl_project.roof_type_stats(nfl_dataset)
    nfl_project.wind_speed_stats(nfl_dataset)
    nfl_project.home_advantage(nfl_dataset)
    nfl_project.temperature_points(nfl_dataset)
    challenge_goal.roof_type_question(nfl_dataset)
    challenge_goal.wind_speed_question(nfl_dataset)
    challenge_goal.home_advantage_question(nfl_dataset)
    challenge_goal.temperature_points_question(nfl_dataset)
    # visual_stats(nfl_dataset)


if __name__ == "__main__":
    main()
