def fdt_agent(command):
    command = command.lower()

    if "анафилаксия" in command:
        return "Адреналин 0.5 мг в/м, кислород, инфузия"

    if "остановка сердца" in command:
        return "СЛР 30:2, дефибрилляция, адреналин каждые 3-5 мин"

    return "Команда не распознана"
