from scripts.race import Race

if __name__ == "__main__":
    race = Race(
        cars={
            "Илья": "🏎️",
            "Ярослав": "🚕",
            "Алексей": "🚗",
            "Максим": "🛴.",
            "Олег": "🚲",
        }
    )

    race.run(countdown_seconds=3)
