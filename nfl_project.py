"""
Name: Ryan Tang
Class: CSE 163
Assignment: Project Part 3 - Report and Code
Topic: How to choose the correct
players in your fantasy football league
based on the environmental factors of
an NFL game
Task: Stats analysis
GitHub: https://github.com/cheungfunfan/cse163project.git
"""
import pandas as pd


def valid_team(dataset: pd.DataFrame = None, team: str = None) -> bool:
    """
    Takes a dataset and team name and creates a set of all team
    names in the dataset. Checks if the inputted team name is
    in the set and returns false if not and true if so.
    """
    valid = sorted(set(dataset["home_team"]).union(dataset["away_team"]))
    if team not in valid:
        print("Invalid team name! Loading stats for the entire NFL...\n")
        return False
    return True


def roof_type_stats(dataset: pd.DataFrame = None, team: str = None) -> None:
    """
    Takes a dataset and filters between roof and
    outdoor games. Calculate the ratio between rush
    and pass plays and field goal percentage for both
    roof types.
    """
    print("-" * 60)
    if dataset is None:
        print("Please use the pbp-2025.csv file for this code!")
        return

    dome_games = dataset[(dataset["roof"] == "dome") |
                         (dataset["roof"] == "closed")]
    outdoor_games = dataset[dataset["roof"] == "outdoors"]

    if team is not None and valid_team(dataset, team) is True:
        dome_games = dome_games[dome_games["posteam"] == team]
        outdoor_games = outdoor_games[outdoor_games["posteam"] == team]
        print("Roof type statistics for " + team + ":\n")
    else:
        print("Roof type statistics:\n")

    print("Dome games: " + str(len(
        dome_games.drop_duplicates(subset="game_id"))))
    print("Outdoor games: " + str(len(
        outdoor_games.drop_duplicates(subset="game_id"))) + "\n")

    dome_rush_attempts = dome_games[dome_games["rush_attempt"] == 1]
    dome_pass_attempts = dome_games[dome_games["pass_attempt"] == 1]

    print("Dome rush attempts to pass attempts: " +
          str(round((len(dome_rush_attempts) /
                     len(dome_pass_attempts)), 2)))

    outdoor_rush_attempts = outdoor_games[outdoor_games["rush_attempt"] == 1]
    outdoor_pass_attempts = outdoor_games[outdoor_games["pass_attempt"] == 1]

    print("Outdoor rush attempts to pass attempts: " +
          str(round((len(outdoor_rush_attempts) /
                     len(outdoor_pass_attempts)), 2)) + "\n")

    dome_fg_attempts = dome_games[
        (dome_games["field_goal_attempt"] == 1)]
    dome_fg_made = dome_fg_attempts[
        dome_fg_attempts["field_goal_result"] == "made"]
    dome_fg_percent = len(dome_fg_made) / len(dome_fg_attempts)

    print("Dome field goal completion: " + str(
        round(dome_fg_percent * 100, 2)) + "%")

    outdoor_fg_attempts = outdoor_games[
        (outdoor_games["field_goal_attempt"] == 1)]
    outdoor_fg_made = outdoor_fg_attempts[
        outdoor_fg_attempts["field_goal_result"] == "made"]
    outdoor_fg_percent = len(outdoor_fg_made) / len(outdoor_fg_attempts)

    print("Outdoor field goal completion: " + str(
        round(outdoor_fg_percent * 100, 2)) + "%")
    print("-" * 60)


def wind_speed_stats(dataset: pd.DataFrame = None, team: str = None,
                     low: int = 10, high: int = 20) -> None:
    """
    Takes a dataset, 2 wind variables, and a team name and
    filters the data based on these parameters. If either wind
    variable isn't given, then choose 10 and 20 for low and
    high respectively. If no team name is given, derive stats
    from the entire NFL. Filter the dataset based on pass
    attempts, rush attempts, field goal attempts, and average
    field goal distance. Find the completion statistics and run
    to pass ratio for above the high wind variable and below the
    low wind variable. Games that were under a closed roof
    are excluded.
    """
    print("-" * 60)
    if dataset is None:
        print("Please use the pbp-2025.csv file for this code!")
        return

    pass_plays = dataset[dataset["pass_attempt"] == 1]
    rush_plays = dataset[dataset["rush_attempt"] == 1]
    fg_attempts = dataset[(dataset["field_goal_attempt"] == 1)]

    if team is not None and valid_team(dataset, team) is True:
        pass_plays = pass_plays[pass_plays["posteam"] == team]
        rush_plays = rush_plays[rush_plays["posteam"] == team]
        fg_attempts = fg_attempts[fg_attempts["posteam"] == team]
        print("Wind speed statistics for " + team + ":\n")
    else:
        print("Wind speed statistics:\n")

    rush_high_wind = rush_plays[rush_plays["wind"] >= high]
    rush_low_wind = rush_plays[rush_plays["wind"] <= low]

    high_wind = pass_plays[pass_plays["wind"] >= high]
    high_wind_complete = high_wind["complete_pass"].sum()

    low_wind = pass_plays[pass_plays["wind"] <= low]
    low_wind_complete = low_wind["complete_pass"].sum()

    fg_high_wind = fg_attempts[fg_attempts["wind"] >= high]
    fg_high_wind_distance = fg_high_wind["kick_distance"].mean()
    fg_high_wind_complete = len(fg_high_wind[fg_high_wind[
        "field_goal_result"] == "made"])

    fg_low_wind = fg_attempts[fg_attempts["wind"] <= low]
    fg_low_wind_distance = fg_low_wind["kick_distance"].mean()
    fg_low_wind_complete = len(fg_low_wind[fg_low_wind[
        "field_goal_result"] == "made"])

    if len(high_wind) == 0:
        print("No data for pass plays above " + str(high) + " MPH!\n")
    else:
        print("Pass completion (>= " + str(high) + " MPH): " +
              str(((high_wind_complete /
                    len(high_wind)) * 100).round(2)) + "%")
        print("Total pass attempts: " + str(len(high_wind)) + "\n" +
              "Completed: " + str(high_wind_complete))

    if len(rush_high_wind) == 0:
        print("No data for rush plays above " + str(high) + " MPH!\n")
    else:
        print("Total rush attempts: " + str(len(rush_high_wind)) + "\n" +
              "Rush attempts to pass attempts: " +
              str(round((len(rush_high_wind) / len(high_wind)), 2)) + "\n")

    if len(low_wind) == 0:
        print("No data for pass plays below " + str(low) + " MPH!\n")
    else:
        print("Pass completion (<= " + str(low) + " MPH): " +
              str(((low_wind_complete /
                    len(low_wind)) * 100).round(2)) + "%")
        print("Total pass attempts: " + str(len(low_wind)) + "\n" +
              "Completed: " + str(low_wind_complete))

    if len(rush_low_wind) == 0:
        print("No data for rush plays below " + str(low) + " MPH!\n")
    else:
        print("Total rush attempts: " + str(len(rush_low_wind)) + "\n" +
              "Rush attempts to pass attempts: " +
              str(round((len(rush_low_wind) / len(low_wind)), 2)) + "\n")

    if len(fg_high_wind) == 0:
        print("No data for field goals above " + str(high) + " MPH!\n")
    else:
        print("Field goal completion (>= " + str(high) + " MPH): " +
              str(round((fg_high_wind_complete /
                         len(fg_high_wind)) * 100, 2)) + "%")
        print("Average kick distance: " +
              str(fg_high_wind_distance.round(2)) + " yards")
        print("Total field goals: " + str(len(fg_high_wind)) + "\n" +
              "Completed: " + str(fg_high_wind_complete) + "\n")

    if len(fg_low_wind) == 0:
        print("No data for field goals below " + str(low) + " MPH!")
    else:
        print("Field goal completion (<= " + str(low) + " MPH): " +
              str(round((fg_low_wind_complete /
                         len(fg_low_wind)) * 100, 2)) + "%")
        print("Average kick distance: " +
              str(fg_low_wind_distance.round(2)) + " yards")
        print("Total field goals: " + str(len(fg_low_wind)) + "\n" +
              "Completed: " + str(fg_low_wind_complete))
    print("-" * 60)


def home_advantage(dataset: pd.DataFrame = None, team: str = None) -> None:
    """
    Takes a dataset and filters based on unique games
    tallies the number of games home teams and away
    teams have won. Then divide the home and away
    team number of games won by the total number
    of games to find the home field advantage
    percentage. Find the same statistics if there was
    an inputted team name.
    """
    print("-" * 60)
    if dataset is None:
        print("Please use the pbp-2025.csv file for this code!")
        return

    completed_games = dataset.drop_duplicates(subset="game_id")

    if team is not None and valid_team(dataset, team) is True:
        home_games = completed_games[completed_games["home_team"] == team]
        away_games = completed_games[completed_games["away_team"] == team]
        print("Home field advantage statistics for " + team + ":\n")
        home_wins = (home_games["home_score"] >
                     home_games["away_score"]).sum()
        away_wins = (away_games["home_score"] <
                     away_games["away_score"]).sum()
        ties = ((home_games["home_score"] ==
                 home_games["away_score"]) |
                (away_games["home_score"] ==
                 away_games["away_score"])).sum()

        home_win_percentage = home_wins / len(home_games)
        away_win_percentage = away_wins / len(away_games)

        print("Home: " + str(home_wins) + " wins, " +
              str(len(home_games) - home_wins) + " losses")
        print("Away: " + str(away_wins) + " wins, " +
              str(len(away_games) - away_wins) + " losses")
    else:
        print("Home field advantage statistics:\n")
        home_wins = (completed_games["home_score"] >
                     completed_games["away_score"]).sum()
        away_wins = (completed_games["home_score"] <
                     completed_games["away_score"]).sum()
        ties = (completed_games["home_score"] ==
                completed_games["away_score"]).sum()

        home_win_percentage = home_wins / (home_wins + away_wins)
        away_win_percentage = away_wins / (home_wins + away_wins)

        print("Home wins: " + str(home_wins))
        print("Away wins: " + str(away_wins))

    print("Ties: " + str(ties))
    print("Home win percentage: " + str(
        (home_win_percentage * 100).round(2)) + "%")
    print("Away win percentage: " + str(
        (away_win_percentage * 100).round(2)) + "%")
    print("-" * 60)


def temperature_points(dataset: pd.DataFrame = None,
                       low: int = 40, high: int = 75) -> None:
    """
    Takes a dataset and filters based on the inputted high
    and low temperatures. Data will be divided between games
    below x temperature (low parameter) and above x temperature
    (high parameter). If no temperature is given for either,
    the default values of 75 for high and 40 for low will be
    automatically chosen. Games that were under a closed roof
    are excluded.
    """
    print("-" * 60)
    if dataset is None:
        print("Please use the pbp-2025.csv file for this code!")
        return

    dataset = dataset.drop_duplicates(subset="game_id")

    high_temp = dataset[dataset["temp"] >= high]
    low_temp = dataset[dataset["temp"] <= low]

    print("Total points based on temperature:\n")

    if len(high_temp) != 0:
        high_temp_mean = high_temp["total"].mean()
        print("Average total points scored (>= " +
              str(high) + " F): " + str((high_temp_mean).round(2)) + " points")
        print("Number of games: " + str(len(high_temp)) + "\n")
    else:
        print("No data for games above " + str(high) + " F!\n")

    if len(low_temp) != 0:
        low_temp_mean = low_temp["total"].mean()
        print("Average total points scored (<= " +
              str(low) + " F): " + str((low_temp_mean).round(2)) + " points")
        print("Number of games: " + str(len(low_temp)))
    else:
        print("No data for games below " + str(low) + " F!")
    print("-" * 60)


def main():
    pass


if __name__ == "__main__":
    main()
