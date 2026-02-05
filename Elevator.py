

current_floor=0
pending_requests=[]
while(True):
    request={
        "person_name":input("What's your name?"),
        "floor":int(input("what floor are you in it")),
        "Destination":int(input("where Destination floor?"))}
    pending_requests.append(request.copy())
    more = input("Add another request? (yes/no) ").lower()
    if more != "yes":          
         break
    
def near(requests, current_floor):
    nearest=requests[0]
    min_distance = abs(nearest["floor"] - current_floor)
    for l in requests:
        get_near=abs(l["floor"]-current_floor)
        if get_near<min_distance:
             nearest=l
             min_distance=get_near
    return nearest
while pending_requests:
    nearest_request = near(pending_requests, current_floor)
    direction = 1 if nearest_request["floor"] > current_floor else -1
    passengers = []
    for req in pending_requests:
        if direction == 1 and req["floor"] >= current_floor:
            passengers.append(req)
        elif direction == -1 and req["floor"] <= current_floor:
            passengers.append(req)
    passengers.sort(key=lambda x: x["floor"], reverse=(direction==-1))
    for p in passengers:
        if current_floor != p["floor"]:
            print(f"Elevator moving to floor {p['floor']}")
            current_floor = p["floor"]
        print(f"{p['person_name']} entered the elevator")
    
    # المصعد يوصل الركاب لوجهاتهم
    # رتب حسب الوجهة في نفس اتجاه المصعد
    passengers.sort(key=lambda x: x["Destination"], reverse=(direction==-1))
    for p in passengers:
        if current_floor != p["Destination"]:
            print(f"Elevator moving to floor {p['Destination']}")
            current_floor = p["Destination"]
        print(f"{p['person_name']} left the elevator")
        pending_requests.remove(p)
print("All passengers have been served. Elevator is at floor", current_floor)
