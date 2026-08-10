import pickle
import csv


def save_data(manager, file_path):
    with open(file_path, "wb") as file:
        pickle.dump(manager, file)


def load_data(file_path):
    with open(file_path, "rb") as file:
        manager = pickle.load(file)
    return manager


def export_csv(manager, file_path):
    with open(file_path, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)

        writer.writerow(["نتائج الأفراد"])
        writer.writerow(["الترتيب", "ID", "الاسم", "النقاط"])

        sorted_participants = sorted(manager.participants, key=lambda p: p.points, reverse=True)
        for index, participant in enumerate(sorted_participants, start=1):
            writer.writerow([index, participant.id, participant.name, participant.points])

        writer.writerow([])

        writer.writerow(["نتائج الفرق"])
        writer.writerow(["الترتيب", "ID", "اسم الفريق", "الأعضاء", "النقاط"])

        sorted_teams = sorted(manager.teams, key=lambda t: t.points, reverse=True)
        for index, team in enumerate(sorted_teams, start=1):
            writer.writerow([index, team.id, team.name, ", ".join(team.members), team.points])

        writer.writerow([])

        writer.writerow(["الأحداث"])
        writer.writerow(["ID", "اسم الحدث", "النوع", "عدد المشاركين"])

        for event in manager.events:
            total_count = len(event.participants) + len(event.teams)
            writer.writerow([event.id, event.name, event.event_type, total_count])