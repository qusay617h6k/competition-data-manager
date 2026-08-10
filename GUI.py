from models import Participant, Team, Event, TournamentManager
from storage import save_data, load_data, export_csv
import sys
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QLabel,
    QLineEdit,
    QComboBox,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox,
    QFileDialog,
    QStatusBar,
    QStackedWidget,
    QHeaderView,
    QFrame,
    QDialog,
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QAction, QIcon
from PySide6.QtWebEngineWidgets import QWebEngineView


class AnimatedHero(QFrame):
    def __init__(self):
        super().__init__()

        self.setObjectName("heroFrame")
        self.setMinimumHeight(160)
        self.setFrameShape(QFrame.Shape.StyledPanel)

        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        self.setLayout(layout)

        self.web_view = QWebEngineView()
        self.web_view.setObjectName("heroWebView")
        layout.addWidget(self.web_view)

        html = """
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                html, body {
                    margin: 0;
                    padding: 0;
                    width: 100%;
                    height: 100%;
                    overflow: hidden;
                    background: linear-gradient(135deg, #f0f4ff, #dbeafe);
                }

                iframe {
                    width: 100%;
                    height: 100%;
                    border: none;
                    border-radius: 20px;
                }
            </style>
        </head>
        <body>
            <iframe src="https://lottie.host/embed/01a21faf-8d54-4280-a034-2e6de1a650e9/tGTFGkIK1a.lottie"></iframe>
        </body>
        </html>
        """

        self.web_view.setHtml(html)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Tally")
        self.setWindowIcon(QIcon("src\icon.ico"))
        self.resize(900, 600)
        
        # للتعامل مع حميع المشاركين والربط بين الكلاس والواجهة
        self.manager = TournamentManager()
        self.setup_ui()
        self.apply_styles()

        # ربط اضافه الفرد مع الكلاس
        self.individual_button.clicked.connect(self.handel_add_individual)
        self.input_name_individual.returnPressed.connect(self.handel_add_individual)

        # ربط اضافه الفريق مع الكلاس
        self.team_button.clicked.connect(self.handel_add_team)
        self.input_name_team.returnPressed.connect(self.handel_add_team)

        # ربط اضافه عضو الفريق مع الكلاس
        self.team_button_item.clicked.connect(self.handel_add_team_item)
        self.input_item_team.returnPressed.connect(self.handel_add_team_item)

        # ربط اضافه الحدث مع الكلاس
        self.add_event_button.clicked.connect(self.handel_add_event)
        self.event_name_input.returnPressed.connect(self.handel_add_event)

        # ربط تسجيل الفرد في الحدث مع الكلاس
        self.register_individual_button.clicked.connect(self.handel_register_individual)

        # ربط تسجيل الفريق في الحدث مع الكلاس
        self.register_team_button.clicked.connect(self.handle_register_team)

        # ربط حساب النقاط مع الكلاس
        self.calculate_points_button.clicked.connect(self.open_points_dialog)
        
        # ربط حفظ البيانات مع الكلاس
        self.save_button.clicked.connect(self.save_app_data)
        self.load_button.clicked.connect(self.load_app_data)
        self.export_button.clicked.connect(self.export_app_csv)

    def apply_styles(self):
        self.setStyleSheet("""
            QWidget {
                background-color: #f5f7fb;
                color: #1f2937;
                font-size: 14px;
                font-family: "Segoe UI", "Cairo", Arial;
            }

            QMainWindow {
                background-color: #f5f7fb;
            }

            QFrame#sidebar {
                background-color: #111827;
                border-radius: 18px;
            }

            QLabel#appTitle {
                color: white;
                font-size: 22px;
                font-weight: 700;
                padding: 10px 0;
            }

            QPushButton {
                background-color: #2563eb;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 10px 14px;
                font-weight: 600;
                min-height: 18px;
            }

            QPushButton:hover {
                background-color: #1d4ed8;
            }

            QPushButton:pressed {
                background-color: #1e40af;
            }

            QFrame#sidebar QPushButton {
                background-color: transparent;
                color: #f9fafb;
                text-align: right;
                padding: 12px 14px;
                border-radius: 10px;
            }

            QFrame#sidebar QPushButton:hover {
                background-color: #1f2937;
            }

            QFrame#sidebar QPushButton:pressed {
                background-color: #374151;
            }

            QLineEdit, QComboBox {
                background-color: white;
                border: 1px solid #d1d5db;
                border-radius: 10px;
                padding: 8px 10px;
                min-height: 18px;
            }

            QLineEdit:focus, QComboBox:focus {
                border: 2px solid #2563eb;
            }

            QComboBox::drop-down {
                border: none;
                width: 24px;
            }

            QTableWidget {
                background-color: white;
                border: 1px solid #dbe2ea;
                border-radius: 12px;
                gridline-color: #edf2f7;
                selection-background-color: #dbeafe;
                selection-color: #111827;
            }

            QHeaderView::section {
                background-color: #eaf1ff;
                color: #111827;
                font-weight: 700;
                border: none;
                border-bottom: 1px solid #dbe2ea;
                padding: 10px;
            }

            QTableCornerButton::section {
                background-color: #eaf1ff;
                border: none;
                border-bottom: 1px solid #dbe2ea;
            }

            QDialog {
                background-color: #f8fafc;
            }

            QMessageBox {
                background-color: #f8fafc;
            }

            QLabel#pageTitle {
                font-size: 22px;
                font-weight: 700;
                color: #111827;
                padding-bottom: 4px;
            }

            QLabel#sectionTitle {
                font-size: 16px;
                font-weight: 700;
                color: #1f2937;
                padding-top: 6px;
                padding-bottom: 4px;
            }

            QFrame#statCard {
                background-color: white;
                border: 1px solid #dbeafe;
                border-radius: 16px;
            }

            QLabel#statTitle {
                color: #6b7280;
                font-size: 13px;
                font-weight: 600;
            }

            QLabel#statValue {
                color: #111827;
                font-size: 28px;
                font-weight: 700;
                padding-top: 6px;
            }

            QFrame#rankCard {
                background-color: white;
                border: 1px solid #dbeafe;
                border-radius: 16px;
            }

            QLabel#rankTitle {
                font-size: 16px;
                font-weight: 700;
                color: #111827;
            }

            QLabel#rankInfo {
                color: #374151;
                font-size: 14px;
            }

            QLabel#rankPoints {
                color: #1d4ed8;
                font-size: 13px;
                font-weight: 700;
            }

            QFrame#heroFrame {
                background-color: white;
                border: 1px solid #dbeafe;
                border-radius: 18px;
            }
        """)

    def handel_add_individual(self):
        name = self.input_name_individual.text().strip()

        if not name:
            QMessageBox.warning(self, "تنبيه", "الرجاء إدخال اسم الفرد")
            return

        participant = self.manager.add_participant(name)
        self.individual_combo.addItem(f"{participant.name} (ID: {participant.id})")
        self.refresh_main_cards()

        row = self.tab_view_individuals.rowCount()
        self.tab_view_individuals.insertRow(row)

        self.tab_view_individuals.setItem(row, 0, QTableWidgetItem(str(participant.id)))
        self.tab_view_individuals.setItem(row, 1, QTableWidgetItem(participant.name))
        self.tab_view_individuals.setItem(row, 2, QTableWidgetItem(str(participant.points)))

        self.input_name_individual.clear()

    def handel_add_team(self):
        name = self.input_name_team.text().strip()
        self.sugestion = "لا يوجد أعضاء بعد"

        if not name:
            QMessageBox.warning(self, "تنبيه", "الرجاء إدخال اسم الفريق")
            return

        team = self.manager.add_team(name)
        self.team_combo.addItem(f"{team.name} (ID: {team.id})")
        self.refresh_main_cards()

        row = self.tab_view_teams.rowCount()
        self.tab_view_teams.insertRow(row)

        self.tab_view_teams.setItem(row, 0, QTableWidgetItem(str(team.id)))
        self.tab_view_teams.setItem(row, 1, QTableWidgetItem(team.name))
        self.tab_view_teams.setItem(row, 2, QTableWidgetItem(", ".join(team.members)))
        self.tab_view_teams.setItem(row, 3, QTableWidgetItem(str(team.points)))
        self.tab_view_teams.setItem(row, 4, QTableWidgetItem(self.sugestion))

        data_combo = team.name + " (ID: " + str(team.id) + ")"
        self.compobox_team.addItem(data_combo)

        self.input_name_team.clear()

    def handel_add_team_item(self):
        member_name = self.input_item_team.text().strip()
        name_team_combo = self.compobox_team.currentText()

        if not name_team_combo:
            QMessageBox.warning(self, "تنبيه", "الرجاء اختيار الفريق")
            return

        if not member_name:
            QMessageBox.warning(self, "تنبيه", "الرجاء إدخال اسم عضو الفريق")
            return

        team = next((t for t in self.manager.teams if t.id == int(name_team_combo.split(" (ID: ")[1].rstrip(")"))), None)

        if team is None:
            QMessageBox.warning(self, "تنبيه", "الفريق غير موجود")
            return

        try:
            team.add_member(member_name)

            for row in range(self.tab_view_teams.rowCount()):
                if self.tab_view_teams.item(row, 0).text() == str(team.id):
                    self.tab_view_teams.setItem(row, 2, QTableWidgetItem(", ".join(team.members)))
                    break

            self.input_item_team.clear()

        except ValueError as e:
            QMessageBox.warning(self, "خطأ", str(e))

        if len(team.members) >= 5:
            for row in range(self.tab_view_teams.rowCount()):
                if self.tab_view_teams.item(row, 0).text() == str(team.id):
                    self.sugestion = "اكتمل عدد الأعضاء يمكنهم المشاركه الأن"
                    self.tab_view_teams.setItem(row, 4, QTableWidgetItem(self.sugestion))
                    break
        else:
            for row in range(self.tab_view_teams.rowCount()):
                if self.tab_view_teams.item(row, 0).text() == str(team.id):
                    self.sugestion = f"يمكنك إضافة {5 - len(team.members)} عضو آخر ليشارك"
                    self.tab_view_teams.setItem(row, 4, QTableWidgetItem(self.sugestion))
                    break

    def handel_add_event(self):
        name = self.event_name_input.text().strip()

        if not name:
            QMessageBox.warning(self, "تنبيه", "الرجاء إدخال اسم الحدث")
            return

        event_type = self.event_type_combo.currentText()
        event = self.manager.add_event(name, event_type)
        self.refresh_main_cards()

        row = self.events_table.rowCount()
        self.events_table.insertRow(row)
        self.events_table.setItem(row, 0, QTableWidgetItem(event.name))
        self.events_table.setItem(row, 1, QTableWidgetItem(event.event_type))
        self.events_table.setItem(row, 2, QTableWidgetItem(str(len(event.participants) + len(event.teams))))

        if event.event_type == "فردي":
            self.event_individual_combo.addItem(event.name)
        elif event.event_type == "جماعي":
            self.event_team_combo.addItem(event.name)

        self.event_name_input.clear()

    def handel_register_individual(self):
        event_text = self.event_individual_combo.currentText()
        individual_text = self.individual_combo.currentText()

        if not event_text:
            QMessageBox.warning(self, "تنبيه", "الرجاء اختيار حدث")
            return

        if not individual_text:
            QMessageBox.warning(self, "تنبيه", "الرجاء اختيار فرد")
            return

        event_name = event_text
        participant_id = int(individual_text.split(" (ID: ")[1].rstrip(")"))

        event = next((e for e in self.manager.events if e.name == event_name), None)
        participant = next((p for p in self.manager.participants if p.id == participant_id), None)

        if event is None:
            QMessageBox.warning(self, "تنبيه", "الحدث غير موجود")
            return

        if participant is None:
            QMessageBox.warning(self, "تنبيه", "الفرد غير موجود")
            return

        if event.event_type != "فردي":
            QMessageBox.warning(self, "تنبيه", "هذا الحدث ليس فرديًا")
            return

        if participant in event.participants:
            QMessageBox.warning(self, "تنبيه", "هذا الفرد مسجل بالفعل في هذا الحدث")
            return

        event.add_participant(participant)

        for row in range(self.events_table.rowCount()):
            if self.events_table.item(row, 0).text() == event.name:
                total_count = len(event.participants) + len(event.teams)
                self.events_table.setItem(row, 2, QTableWidgetItem(str(total_count)))
                break

        QMessageBox.information(self, "تم", "تم تسجيل الفرد في الحدث بنجاح")

    def handle_register_team(self):
        event_text = self.event_team_combo.currentText()
        team_text = self.team_combo.currentText()

        if not event_text:
            QMessageBox.warning(self, "تنبيه", "الرجاء اختيار حدث")
            return

        if not team_text:
            QMessageBox.warning(self, "تنبيه", "الرجاء اختيار فريق")
            return

        team_id = int(team_text.split(" (ID: ")[1].rstrip(")"))

        event = next((e for e in self.manager.events if e.name == event_text), None)
        team = next((t for t in self.manager.teams if t.id == team_id), None)

        if event is None:
            QMessageBox.warning(self, "تنبيه", "الحدث غير موجود")
            return

        if team is None:
            QMessageBox.warning(self, "تنبيه", "الفريق غير موجود")
            return

        if event.event_type != "جماعي":
            QMessageBox.warning(self, "تنبيه", "هذا الحدث ليس جماعيًا")
            return

        if len(team.members) < 5:
            QMessageBox.warning(self, "تنبيه", "لا يمكن تسجيل فريق عدد أعضائه أقل من 5")
            return

        if team in event.teams:
            QMessageBox.warning(self, "تنبيه", "هذا الفريق مسجل بالفعل في هذا الحدث")
            return

        event.add_team(team)

        for row in range(self.events_table.rowCount()):
            if self.events_table.item(row, 0).text() == event.name:
                total_count = len(event.participants) + len(event.teams)
                self.events_table.setItem(row, 2, QTableWidgetItem(str(total_count)))
                break

        QMessageBox.information(self, "تم", "تم تسجيل الفريق في الحدث بنجاح")

    def get_last_event_name_for_target(self, target_id, target_type):
        for event in reversed(self.manager.events):
            for result in reversed(event.results):
                if result["id"] == target_id and result["type"] == target_type:
                    return event.name
        return "—"

    def refresh_main_cards(self):
        self.individuals_card.value_label.setText(str(len(self.manager.participants)))
        self.teams_card.value_label.setText(str(len(self.manager.teams)))
        self.events_card.value_label.setText(str(len(self.manager.events)))

    def open_points_dialog(self):
        dialog = QDialog(self)
        dialog.setWindowTitle("حساب النقاط")
        dialog.resize(400, 220)

        dialog.setStyleSheet("""
            QDialog {
                background-color: #f8fafc;
            }
            QLabel {
                font-weight: 600;
                color: #1f2937;
            }
            QLineEdit, QComboBox {
                background-color: white;
                border: 1px solid #d1d5db;
                border-radius: 10px;
                padding: 8px 10px;
                min-height: 18px;
            }
            QLineEdit:focus, QComboBox:focus {
                border: 2px solid #2563eb;
            }
            QPushButton {
                background-color: #2563eb;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 10px 14px;
                font-weight: 700;
            }
            QPushButton:hover {
                background-color: #1d4ed8;
            }
        """)

        layout = QVBoxLayout(dialog)
        layout.setContentsMargins(18, 18, 18, 18)
        layout.setSpacing(12)

        event_label = QLabel("اختر الحدث:")
        target_label = QLabel("اختر المشارك / الفريق:")
        points_label = QLabel("أدخل النقاط:")

        event_combo = QComboBox()
        for event in self.manager.events:
            event_combo.addItem(f"{event.name} (ID: {event.id})")

        target_combo = QComboBox()

        points_input = QLineEdit()
        points_input.setPlaceholderText("مثال: 10")

        save_button = QPushButton("حفظ النتيجة")

        layout.addWidget(event_label)
        layout.addWidget(event_combo)
        layout.addWidget(target_label)
        layout.addWidget(target_combo)
        layout.addWidget(points_label)
        layout.addWidget(points_input)
        layout.addWidget(save_button)

        def refresh_targets():
            target_combo.clear()

            event_text = event_combo.currentText()
            if not event_text:
                return

            event_id = int(event_text.split(" (ID: ")[1].rstrip(")"))
            event = next((e for e in self.manager.events if e.id == event_id), None)

            if event is None:
                return

            if event.event_type == "فردي":
                for participant in event.participants:
                    target_combo.addItem(f"{participant.name} (ID: {participant.id})")
            else:
                for team in event.teams:
                    target_combo.addItem(f"{team.name} (ID: {team.id})")

        def save_result():
            event_text = event_combo.currentText()
            target_text = target_combo.currentText()
            points_text = points_input.text().strip()

            if not event_text:
                QMessageBox.warning(dialog, "تنبيه", "الرجاء اختيار الحدث")
                return

            if not target_text:
                QMessageBox.warning(dialog, "تنبيه", "الرجاء اختيار المشارك أو الفريق")
                return

            if not points_text:
                QMessageBox.warning(dialog, "تنبيه", "الرجاء إدخال النقاط")
                return

            if not points_text.isdigit():
                QMessageBox.warning(dialog, "تنبيه", "النقاط يجب أن تكون رقمًا صحيحًا")
                return

            points = int(points_text)
            event_id = int(event_text.split(" (ID: ")[1].rstrip(")"))
            target_id = int(target_text.split(" (ID: ")[1].rstrip(")"))

            event = next((e for e in self.manager.events if e.id == event_id), None)
            if event is None:
                QMessageBox.warning(dialog, "تنبيه", "الحدث غير موجود")
                return

            if event.event_type == "فردي":
                obj = next((p for p in self.manager.participants if p.id == target_id), None)
                obj_type = "individual"
            else:
                obj = next((t for t in self.manager.teams if t.id == target_id), None)
                obj_type = "team"

            if obj is None:
                QMessageBox.warning(dialog, "تنبيه", "العنصر غير موجود")
                return

            obj.points += points

            event.results.append({
                "id": obj.id,
                "name": obj.name,
                "points": points,
                "type": obj_type
            })

            self.refresh_results_page()
            self.refresh_main_cards()
            QMessageBox.information(dialog, "تم", "تم حفظ النتيجة بنجاح")
            dialog.accept()

        event_combo.currentIndexChanged.connect(refresh_targets)
        save_button.clicked.connect(save_result)

        refresh_targets()
        dialog.exec()
    def refresh_results_page(self):
        sorted_participants = sorted(self.manager.participants, key=lambda p: p.points, reverse=True)
        sorted_teams = sorted(self.manager.teams, key=lambda t: t.points, reverse=True)

        ranks_cards = [self.first_rank_card, self.second_rank_card, self.third_rank_card]

        for i, card in enumerate(ranks_cards):
            if i < len(sorted_participants):
                participant = sorted_participants[i]
                card["individual_label"].setText(f"الفرد: {participant.name}")
                card["individual_points_label"].setText(f"نقاط الفرد: {participant.points}")
            else:
                card["individual_label"].setText("الفرد: —")
                card["individual_points_label"].setText("نقاط الفرد: 0")

            if i < len(sorted_teams):
                team = sorted_teams[i]
                card["team_label"].setText(f"الفريق: {team.name}")
                card["team_points_label"].setText(f"نقاط الفريق: {team.points}")
            else:
                card["team_label"].setText("الفريق: —")
                card["team_points_label"].setText("نقاط الفريق: 0")

        self.individual_results_table.setRowCount(0)
        for index, participant in enumerate(sorted_participants, start=1):
            event_name = self.get_last_event_name_for_target(participant.id, "individual")

            row = self.individual_results_table.rowCount()
            self.individual_results_table.insertRow(row)
            self.individual_results_table.setItem(row, 0, QTableWidgetItem(str(index)))
            self.individual_results_table.setItem(row, 1, QTableWidgetItem(participant.name))
            self.individual_results_table.setItem(row, 2, QTableWidgetItem(event_name))
            self.individual_results_table.setItem(row, 3, QTableWidgetItem(str(participant.points)))

        self.team_results_table.setRowCount(0)
        for index, team in enumerate(sorted_teams, start=1):
            event_name = self.get_last_event_name_for_target(team.id, "team")

            row = self.team_results_table.rowCount()
            self.team_results_table.insertRow(row)
            self.team_results_table.setItem(row, 0, QTableWidgetItem(str(index)))
            self.team_results_table.setItem(row, 1, QTableWidgetItem(team.name))
            self.team_results_table.setItem(row, 2, QTableWidgetItem(event_name))
            self.team_results_table.setItem(row, 3, QTableWidgetItem(str(team.points)))

    def refresh_all_ui(self):
        self.refresh_main_cards()

        self.tab_view_individuals.setRowCount(0)
        self.tab_view_teams.setRowCount(0)
        self.events_table.setRowCount(0)
        self.individual_results_table.setRowCount(0)
        self.team_results_table.setRowCount(0)

        self.individual_combo.clear()
        self.team_combo.clear()
        self.compobox_team.clear()
        self.event_individual_combo.clear()
        self.event_team_combo.clear()

        for participant in self.manager.participants:
            row = self.tab_view_individuals.rowCount()
            self.tab_view_individuals.insertRow(row)
            self.tab_view_individuals.setItem(row, 0, QTableWidgetItem(str(participant.id)))
            self.tab_view_individuals.setItem(row, 1, QTableWidgetItem(participant.name))
            self.tab_view_individuals.setItem(row, 2, QTableWidgetItem(str(participant.points)))

            self.individual_combo.addItem(f"{participant.name} (ID: {participant.id})")

        for team in self.manager.teams:
            row = self.tab_view_teams.rowCount()
            self.tab_view_teams.insertRow(row)
            self.tab_view_teams.setItem(row, 0, QTableWidgetItem(str(team.id)))
            self.tab_view_teams.setItem(row, 1, QTableWidgetItem(team.name))
            self.tab_view_teams.setItem(row, 2, QTableWidgetItem(", ".join(team.members)))
            self.tab_view_teams.setItem(row, 3, QTableWidgetItem(str(team.points)))

            if len(team.members) >= 5:
                note = "اكتمل عدد الأعضاء يمكنهم المشاركه الأن"
            else:
                note = f"يمكنك إضافة {5 - len(team.members)} عضو آخر ليشارك"

            self.tab_view_teams.setItem(row, 4, QTableWidgetItem(note))

            self.team_combo.addItem(f"{team.name} (ID: {team.id})")
            self.compobox_team.addItem(f"{team.name} (ID: {team.id})")

        for event in self.manager.events:
            row = self.events_table.rowCount()
            self.events_table.insertRow(row)
            self.events_table.setItem(row, 0, QTableWidgetItem(event.name))
            self.events_table.setItem(row, 1, QTableWidgetItem(event.event_type))
            self.events_table.setItem(row, 2, QTableWidgetItem(str(len(event.participants) + len(event.teams))))

            if event.event_type == "فردي":
                self.event_individual_combo.addItem(event.name)
            else:
                self.event_team_combo.addItem(event.name)

        self.refresh_results_page()

    def save_app_data(self):
        file_path, _ = QFileDialog.getSaveFileName(self, "حفظ البيانات", "data.pkl", "Pickle Files (*.pkl)")
        if not file_path:
            return

        try:
            save_data(self.manager, file_path)
            QMessageBox.information(self, "تم", "تم حفظ البيانات بنجاح")
        except Exception as e:
            QMessageBox.critical(self, "خطأ", str(e))

    def load_app_data(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "تحميل البيانات", "", "Pickle Files (*.pkl)")
        if not file_path:
            return

        try:
            self.manager = load_data(file_path)
            self.refresh_all_ui()
            QMessageBox.information(self, "تم", "تم تحميل البيانات بنجاح")
        except Exception as e:
            QMessageBox.critical(self, "خطأ", str(e))


    def export_app_csv(self):
        file_path, _ = QFileDialog.getSaveFileName(self, "تصدير CSV", "report.csv", "CSV Files (*.csv)")
        if not file_path:
            return

        try:
            export_csv(self.manager, file_path)
            QMessageBox.information(self, "تم", "تم تصدير التقرير بنجاح")
        except Exception as e:
            QMessageBox.critical(self, "خطأ", str(e))
            
    def setup_ui(self):
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        self.main_layout = QHBoxLayout()
        self.main_layout.setContentsMargins(16, 16, 16, 16)
        self.main_layout.setSpacing(16)
        self.central_widget.setLayout(self.main_layout)

        self.create_pages()
        self.create_sidebar()

        self.main_layout.addWidget(self.stack)
        self.main_layout.addWidget(self.sidebar)

    def create_pages(self):
        self.stack = QStackedWidget()

        # Dashboard _________________________________________________________Page
        self.dashboard_page = QWidget()
        dashboard_layout = QVBoxLayout()
        dashboard_layout.setContentsMargins(12, 12, 12, 12)
        dashboard_layout.setSpacing(16)
        self.dashboard_page.setLayout(dashboard_layout)

        title_label = QLabel("الرئيسية")
        title_label.setObjectName("pageTitle")
        title_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        dashboard_layout.addWidget(title_label)

        hero_section = AnimatedHero()
        dashboard_layout.addWidget(hero_section)

        cards_layout = QHBoxLayout()
        cards_layout.setSpacing(14)

        def create_card(title, value):
            card = QFrame()
            card.setObjectName("statCard")
            card.setFrameShape(QFrame.Shape.StyledPanel)
            card.setFixedHeight(120)

            card_layout = QVBoxLayout()
            card_layout.setContentsMargins(18, 16, 18, 16)
            card_layout.setSpacing(6)
            card.setLayout(card_layout)

            title_label = QLabel(title)
            title_label.setObjectName("statTitle")
            title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

            value_label = QLabel(str(value))
            value_label.setObjectName("statValue")
            value_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

            card_layout.addWidget(title_label)
            card_layout.addWidget(value_label)

            card.value_label = value_label
            return card

        self.individuals_card = create_card("عدد الأفراد", len(self.manager.participants))
        self.teams_card = create_card("عدد الفرق", len(self.manager.teams))
        self.events_card = create_card("عدد الأحداث", len(self.manager.events))

        cards_layout.addWidget(self.individuals_card)
        cards_layout.addWidget(self.teams_card)
        cards_layout.addWidget(self.events_card)

        dashboard_layout.addLayout(cards_layout)

        # Add an Individual _________________________________________________________Page
        self.add_an_individual = QWidget()
        add_individual_layout = QVBoxLayout()
        add_individual_layout.setContentsMargins(12, 12, 12, 12)
        add_individual_layout.setSpacing(14)

        individuals_form_layout = QVBoxLayout()
        individuals_form_layout.setSpacing(10)
        individuals_form_name_layout = QHBoxLayout()
        individuals_form_name_layout.setSpacing(10)

        self.input_name_individual = QLineEdit()
        self.input_name_individual.setPlaceholderText("أدخل اسم الفرد")
        self.input_name_individual.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.input_name_individual.setFixedWidth(300)
        self.input_name_individual.setFixedHeight(36)

        page_label = QLabel("إضافة فرد")
        page_label.setObjectName("pageTitle")
        page_label.setAlignment(Qt.AlignmentFlag.AlignRight)

        individuals_form_name_layout.addWidget(self.input_name_individual)
        individuals_form_name_layout.addWidget(QLabel("الاسم:"))

        self.individual_button = QPushButton("إضافة فرد")

        individuals_form_layout.addLayout(individuals_form_name_layout)
        individuals_form_layout.addWidget(self.individual_button)

        self.tab_view_individuals = QTableWidget()
        self.tab_view_individuals.setColumnCount(3)
        self.tab_view_individuals.setHorizontalHeaderLabels(["ID", "الاسم", "النقاط"])
        self.tab_view_individuals.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.tab_view_individuals.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)

        add_individual_layout.addWidget(page_label)
        add_individual_layout.addLayout(individuals_form_layout)
        add_individual_layout.addWidget(self.tab_view_individuals)

        self.add_an_individual.setLayout(add_individual_layout)

        # Add a team _________________________________________________________Page
        self.add_an_team = QWidget()
        add_team_layout = QVBoxLayout()
        add_team_layout.setContentsMargins(12, 12, 12, 12)
        add_team_layout.setSpacing(14)

        teams_form_layout = QVBoxLayout()
        teams_form_layout.setSpacing(10)
        teams_form_name_layout = QHBoxLayout()
        teams_form_name_layout.setSpacing(10)
        teams_form_name_item_layout = QHBoxLayout()
        teams_form_name_item_layout.setSpacing(10)

        self.input_name_team = QLineEdit()
        self.input_name_team.setPlaceholderText("أدخل اسم الفريق")
        self.input_name_team.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.input_name_team.setFixedWidth(300)
        self.input_name_team.setFixedHeight(36)

        self.compobox_team = QComboBox()
        self.compobox_team.setFixedWidth(300)

        self.input_item_team = QLineEdit()
        self.input_item_team.setPlaceholderText("ادخل عضو الفريق رقم")
        self.input_item_team.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.input_item_team.setFixedWidth(300)
        self.input_item_team.setFixedHeight(36)

        teams_page_label = QLabel("إضافة فريق")
        teams_page_label.setObjectName("pageTitle")
        teams_page_label.setAlignment(Qt.AlignmentFlag.AlignRight)

        teams_manage_label = QLabel("إدارة الفرق")
        teams_manage_label.setObjectName("sectionTitle")
        teams_manage_label.setAlignment(Qt.AlignmentFlag.AlignRight)

        teams_form_name_layout.addWidget(self.input_name_team)
        teams_form_name_layout.addWidget(QLabel("الاسم:"))
        self.team_button = QPushButton("إضافة فريق")

        teams_form_name_item_layout.addWidget(self.input_item_team)
        teams_form_name_item_layout.addWidget(QLabel("الاسم:"))
        self.team_button_item = QPushButton("اضافه عضو الفريق")

        teams_form_layout.addLayout(teams_form_name_layout)
        teams_form_layout.addWidget(self.team_button)

        self.tab_view_teams = QTableWidget()
        self.tab_view_teams.setColumnCount(5)
        self.tab_view_teams.setHorizontalHeaderLabels(["ID", "الاسم", "الأعضاء", "النقاط", "ملاحظة"])
        self.tab_view_teams.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.tab_view_teams.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)

        add_team_layout.addWidget(teams_page_label)
        add_team_layout.addLayout(teams_form_layout)
        add_team_layout.addWidget(teams_manage_label)
        add_team_layout.addWidget(self.compobox_team)
        add_team_layout.addLayout(teams_form_name_item_layout)
        add_team_layout.addWidget(self.team_button_item)
        add_team_layout.addWidget(self.tab_view_teams)

        self.add_an_team.setLayout(add_team_layout)

        # Events Management _________________________________________________________Page
        self.events_management_page = QWidget()
        event_layout = QVBoxLayout()
        event_layout.setContentsMargins(12, 12, 12, 12)
        event_layout.setSpacing(14)
        self.events_management_page.setLayout(event_layout)

        events_title = QLabel("الأحداث والتسجيل")
        events_title.setObjectName("pageTitle")
        events_title.setAlignment(Qt.AlignmentFlag.AlignRight)
        event_layout.addWidget(events_title)

        # 1) إنشاء حدث
        create_event_layout = QVBoxLayout()
        create_event_layout.setSpacing(10)
        create_event_name_layout = QHBoxLayout()
        create_event_name_layout.setSpacing(10)
        create_event_type_layout = QHBoxLayout()
        create_event_type_layout.setSpacing(10)

        self.event_name_input = QLineEdit()
        self.event_name_input.setPlaceholderText("أدخل اسم الحدث")
        self.event_name_input.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.event_name_input.setFixedWidth(300)
        self.event_name_input.setFixedHeight(36)

        self.event_type_combo = QComboBox()
        self.event_type_combo.setFixedWidth(300)
        self.event_type_combo.addItems(["فردي", "جماعي"])

        create_event_name_layout.addWidget(self.event_name_input)
        create_event_name_layout.addWidget(QLabel("اسم الحدث:"))

        create_event_type_layout.addWidget(self.event_type_combo)
        create_event_type_layout.addWidget(QLabel("نوع الحدث:"))

        self.add_event_button = QPushButton("إضافة حدث")

        create_event_layout.addLayout(create_event_name_layout)
        create_event_layout.addLayout(create_event_type_layout)
        create_event_layout.addWidget(self.add_event_button)

        h_event_add_teamandindividual = QHBoxLayout()
        # 2) تسجيل فرد في حدث
        register_individual_layout = QVBoxLayout()
        register_individual_layout.setSpacing(10)
        register_individual_event_layout = QHBoxLayout()
        register_individual_event_layout.setSpacing(10)
        register_individual_name_layout = QHBoxLayout()
        register_individual_name_layout.setSpacing(10)

        individual_section_label = QLabel("تسجيل فرد في حدث")
        individual_section_label.setObjectName("sectionTitle")
        individual_section_label.setAlignment(Qt.AlignmentFlag.AlignRight)

        self.event_individual_combo = QComboBox()
        self.event_individual_combo.setFixedWidth(300)
        self.event_individual_combo.addItems([])

        self.individual_combo = QComboBox()
        self.individual_combo.setFixedWidth(300)

        register_individual_event_layout.addWidget(self.event_individual_combo)
        register_individual_event_layout.addWidget(QLabel("اختر الحدث:"))

        register_individual_name_layout.addWidget(self.individual_combo)
        register_individual_name_layout.addWidget(QLabel("اختر الفرد:"))

        self.register_individual_button = QPushButton("تسجيل فرد في الحدث")

        register_individual_layout.addWidget(individual_section_label)
        register_individual_layout.addLayout(register_individual_event_layout)
        register_individual_layout.addLayout(register_individual_name_layout)
        register_individual_layout.addWidget(self.register_individual_button)

        # 3) تسجيل فريق في حدث
        register_team_layout = QVBoxLayout()
        register_team_layout.setSpacing(10)
        register_team_event_layout = QHBoxLayout()
        register_team_event_layout.setSpacing(10)
        register_team_name_layout = QHBoxLayout()
        register_team_name_layout.setSpacing(10)

        team_section_label = QLabel("تسجيل فريق في حدث")
        team_section_label.setObjectName("sectionTitle")
        team_section_label.setAlignment(Qt.AlignmentFlag.AlignRight)

        self.event_team_combo = QComboBox()
        self.event_team_combo.setFixedWidth(300)
        self.event_team_combo.addItems([])

        self.team_combo = QComboBox()
        self.team_combo.setFixedWidth(300)

        register_team_event_layout.addWidget(self.event_team_combo)
        register_team_event_layout.addWidget(QLabel("اختر الحدث:"))

        register_team_name_layout.addWidget(self.team_combo)
        register_team_name_layout.addWidget(QLabel("اختر الفريق:"))

        self.register_team_button = QPushButton("تسجيل فريق في الحدث")

        register_team_layout.addWidget(team_section_label)
        register_team_layout.addLayout(register_team_event_layout)
        register_team_layout.addLayout(register_team_name_layout)
        register_team_layout.addWidget(self.register_team_button)

        self.events_table = QTableWidget()
        self.events_table.setColumnCount(3)
        self.events_table.setHorizontalHeaderLabels(["اسم الحدث", "النوع", "عدد المشاركين"])
        self.events_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)

        self.events_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tab_view_individuals.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tab_view_teams.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        self.calculate_points_button = QPushButton("حساب النقاط")

        h_event_add_teamandindividual.addLayout(register_individual_layout)
        h_event_add_teamandindividual.addLayout(register_team_layout)
        event_layout.addLayout(create_event_layout)
        event_layout.addSpacing(6)
        event_layout.addLayout(h_event_add_teamandindividual)
        event_layout.addSpacing(6)
        event_layout.addWidget(self.events_table)
        event_layout.addWidget(self.calculate_points_button)

        # Results _________________________________________________________Page
        self.results_page = QWidget()
        results_layout = QVBoxLayout()
        results_layout.setContentsMargins(12, 12, 12, 12)
        results_layout.setSpacing(14)
        self.results_page.setLayout(results_layout)

        results_title = QLabel("النتائج")
        results_title.setObjectName("pageTitle")
        results_title.setAlignment(Qt.AlignmentFlag.AlignRight)
        results_layout.addWidget(results_title)

        def create_rank_card(rank_title, height):
            card = QFrame()
            card.setObjectName("rankCard")
            card.setFrameShape(QFrame.Shape.StyledPanel)
            card.setFixedWidth(230)
            card.setFixedHeight(height)

            card_layout = QVBoxLayout()
            card_layout.setContentsMargins(14, 14, 14, 14)
            card_layout.setSpacing(8)
            card.setLayout(card_layout)

            title_label = QLabel(rank_title)
            title_label.setObjectName("rankTitle")

            individual_label = QLabel("الفرد: —")
            individual_label.setObjectName("rankInfo")

            team_label = QLabel("الفريق: —")
            team_label.setObjectName("rankInfo")

            individual_points_label = QLabel("نقاط الفرد: 0")
            individual_points_label.setObjectName("rankPoints")

            team_points_label = QLabel("نقاط الفريق: 0")
            team_points_label.setObjectName("rankPoints")

            title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            individual_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            team_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

            points_layout = QHBoxLayout()
            points_layout.setSpacing(8)
            points_layout.addWidget(individual_points_label)
            points_layout.addWidget(team_points_label)

            card_layout.addWidget(title_label)
            card_layout.addWidget(individual_label)
            card_layout.addWidget(team_label)
            card_layout.addLayout(points_layout)

            return {
                "card": card,
                "individual_label": individual_label,
                "team_label": team_label,
                "individual_points_label": individual_points_label,
                "team_points_label": team_points_label
            }

        winners_layout = QHBoxLayout()
        winners_layout.setSpacing(14)

        self.second_rank_card = create_rank_card(" المركز الثاني", 140)
        self.first_rank_card = create_rank_card(" المركز الأول", 180)
        self.third_rank_card = create_rank_card(" المركز الثالث", 110)

        winners_layout.addWidget(self.second_rank_card["card"], alignment=Qt.AlignmentFlag.AlignBottom)
        winners_layout.addWidget(self.first_rank_card["card"], alignment=Qt.AlignmentFlag.AlignTop)
        winners_layout.addWidget(self.third_rank_card["card"], alignment=Qt.AlignmentFlag.AlignBottom)

        results_layout.addLayout(winners_layout)
        results_layout.addSpacing(12)

        individuals_results_label = QLabel("نتائج الأفراد")
        individuals_results_label.setObjectName("sectionTitle")
        individuals_results_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        results_layout.addWidget(individuals_results_label)

        self.individual_results_table = QTableWidget()
        self.individual_results_table.setColumnCount(4)
        self.individual_results_table.setHorizontalHeaderLabels(["الترتيب", "الاسم", "الحدث", "النقاط"])
        self.individual_results_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        results_layout.addWidget(self.individual_results_table)

        results_layout.addSpacing(12)

        teams_results_label = QLabel("نتائج الفرق")
        teams_results_label.setObjectName("sectionTitle")
        teams_results_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        results_layout.addWidget(teams_results_label)

        self.team_results_table = QTableWidget()
        self.team_results_table.setColumnCount(4)
        self.team_results_table.setHorizontalHeaderLabels(["الترتيب", "اسم الفريق", "الحدث", "النقاط"])
        self.team_results_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        results_layout.addWidget(self.team_results_table)

        self.stack.addWidget(self.dashboard_page)
        self.stack.addWidget(self.add_an_individual)
        self.stack.addWidget(self.add_an_team)
        self.stack.addWidget(self.events_management_page)
        self.stack.addWidget(self.results_page)

    def create_sidebar(self):
        self.sidebar = QFrame()
        self.sidebar.setObjectName("sidebar")
        self.sidebar.setFixedWidth(220)

        self.sidebar_layout = QVBoxLayout()
        self.sidebar_layout.setContentsMargins(14, 18, 14, 18)
        self.sidebar_layout.setSpacing(10)
        self.sidebar.setLayout(self.sidebar_layout)

        app_title = QLabel("Tally")
        app_title.setStyleSheet("color: #2563eb;")  
        app_title.setObjectName("appTitle")
        app_title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.dashboard_button = QPushButton("الرئيسية")
        self.add_individual_button = QPushButton("إضافة فرد")
        self.add_team_button = QPushButton("إضافة فريق")
        self.event_button = QPushButton("الأحداث والتسجيل")
        self.results_button = QPushButton("النتائج")
        self.save_button = QPushButton("حفظ")
        self.load_button = QPushButton("تحميل")
        self.export_button = QPushButton("تقرير CSV")



        self.sidebar_layout.addWidget(app_title)
        self.sidebar_layout.addSpacing(10)
        self.sidebar_layout.addWidget(self.dashboard_button)
        self.sidebar_layout.addWidget(self.add_individual_button)
        self.sidebar_layout.addWidget(self.add_team_button)
        self.sidebar_layout.addWidget(self.event_button)
        self.sidebar_layout.addWidget(self.results_button)
        self.sidebar_layout.addStretch()
        self.sidebar_layout.addWidget(self.save_button)
        self.sidebar_layout.addWidget(self.load_button)
        self.sidebar_layout.addWidget(self.export_button)

        self.dashboard_button.clicked.connect(lambda: self.stack.setCurrentWidget(self.dashboard_page))
        self.add_individual_button.clicked.connect(lambda: self.stack.setCurrentWidget(self.add_an_individual))
        self.add_team_button.clicked.connect(lambda: self.stack.setCurrentWidget(self.add_an_team))
        self.event_button.clicked.connect(lambda: self.stack.setCurrentWidget(self.events_management_page))
        self.results_button.clicked.connect(lambda: self.stack.setCurrentWidget(self.results_page))


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())