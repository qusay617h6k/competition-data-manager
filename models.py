class Participant:
    def __init__(self,id : int, name: str):
        self.id = id
        self.name = name
        self.points = 0

class Team:
    def __init__(self, id: int, name: str):
        self.id = id
        self.name = name
        self.members = []
        self.points = 0
    
    def add_member(self,member_name):
        if len(self.members) >= 5:
            raise ValueError("لا يمكن إضافة أكثر من 5 أعضاء للفريق")
        self.members.append(member_name)

class Event:
    def __init__(self, id: int, name: str, event_type: str):
        self.id = id
        self.name = name
        self.event_type = event_type
        self.participants = []
        self.teams = []
        self.results = []
    
    def add_participant(self, participant):
        self.participants.append(participant)
    
    def add_team(self, team):
        self.teams.append(team)



class TournamentManager:
    def __init__(self):
        self.events = []
        self.participants = []
        self.teams = []
        
        self.next_participant_id = 1
        self.next_team_id = 1
        self.next_event_id = 1
        
    def add_participant(self, name):
        participant = Participant(self.next_participant_id, name)
        self.participants.append(participant)
        self.next_participant_id += 1
        return participant
    
    def add_team(self, name):
        team = Team(self.next_team_id, name)
        self.teams.append(team)
        self.next_team_id += 1
        return team
    
    def add_event(self, name, event_type):
        event = Event(self.next_event_id, name, event_type)
        self.events.append(event)
        self.next_event_id += 1
        return event
    
    
    
    
    
