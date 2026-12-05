
import heapq

# ==========================================
# 1. BUILDING GRAPH
# ==========================================

building = {}


def connect(point1, point2, led=None, risk=1):
    building.setdefault(point1, []).append((point2, led, risk))
    building.setdefault(point2, []).append((point1, led, risk))


# ==========================================
# 2. ROOM CONNECTIONS
# ==========================================

# Room 1
connect("ROOM_1", "TOP_R1", "LED_ROOM1_NORTH")
connect("ROOM_1", "LEFT_R1", "LED_ROOM1_WEST")

# Room 2
connect("ROOM_2", "TOP_R2", "LED_ROOM2_NORTH")
connect("ROOM_2", "RIGHT_R2", "LED_ROOM2_EAST")

# Room 3
connect("ROOM_3", "BOTTOM_R3", "LED_ROOM3_SOUTH")
connect("ROOM_3", "LEFT_R3", "LED_ROOM3_WEST")

# Room 4
connect("ROOM_4", "BOTTOM_R4", "LED_ROOM4_SOUTH")
connect("ROOM_4", "RIGHT_R4", "LED_ROOM4_EAST")


# ==========================================
# 3. TOP CORRIDOR
# ==========================================

connect("TOP_R1", "TOP_LEFT", "LED_TOP_LEFT_A")
connect("TOP_R1", "CENTER_TOP", "LED_TOP_LEFT_B")

connect("CENTER_TOP", "TOP_R2", "LED_TOP_RIGHT_A")
connect("TOP_R2", "TOP_RIGHT", "LED_TOP_RIGHT_B")


# ==========================================
# 4. LEFT CORRIDOR
# ==========================================

connect("TOP_LEFT", "LEFT_R1", "LED_LEFT_TOP")

connect("LEFT_R1", "LEFT_MIDDLE", "LED_LEFT_MIDDLE_TOP")

connect("LEFT_MIDDLE", "LEFT_R3", "LED_LEFT_MIDDLE_BOTTOM")

connect("LEFT_R3", "BOTTOM_LEFT", "LED_LEFT_BOTTOM")


# ==========================================
# 5. RIGHT CORRIDOR
# ==========================================

connect("TOP_RIGHT", "RIGHT_R2", "LED_RIGHT_TOP")

connect("RIGHT_R2", "RIGHT_MIDDLE", "LED_RIGHT_MIDDLE_TOP")

connect("RIGHT_MIDDLE", "RIGHT_R4", "LED_RIGHT_MIDDLE_BOTTOM")

connect("RIGHT_R4", "BOTTOM_RIGHT", "LED_RIGHT_BOTTOM")


# ==========================================
# 6. BOTTOM CORRIDOR
# ==========================================

connect("BOTTOM_LEFT", "BOTTOM_R3", "LED_BOTTOM_LEFT_A")
connect("BOTTOM_R3", "BOTTOM_CENTER", "LED_BOTTOM_LEFT_B")

connect("BOTTOM_CENTER", "BOTTOM_R4", "LED_BOTTOM_RIGHT_A")
connect("BOTTOM_R4", "BOTTOM_RIGHT", "LED_BOTTOM_RIGHT_B")


# ==========================================
# 7. CENTRAL CROSS CORRIDORS
# ==========================================

connect("CENTER_TOP", "CENTER", "LED_CROSS_TOP")
connect("CENTER", "BOTTOM_CENTER", "LED_CROSS_BOTTOM")

connect("LEFT_MIDDLE", "CENTER", "LED_CROSS_LEFT")
connect("CENTER", "RIGHT_MIDDLE", "LED_CROSS_RIGHT")


# ==========================================
# 8. EXITS
# ==========================================

connect("TOP_LEFT", "EXIT_A")
connect("BOTTOM_RIGHT", "EXIT_B")


# ==========================================
# 9. RISK CALCULATION
# ==========================================

def get_edge_risk(led, dangerous_rooms):

    risky_sections = {

        "ROOM_1": [
            "LED_ROOM1_NORTH",
            "LED_ROOM1_WEST",
            "LED_TOP_LEFT_A",
            "LED_TOP_LEFT_B",
            "LED_LEFT_TOP",
            "LED_LEFT_MIDDLE_TOP"
        ],

        "ROOM_2": [
            "LED_ROOM2_NORTH",
            "LED_ROOM2_EAST",
            "LED_TOP_RIGHT_A",
            "LED_TOP_RIGHT_B",
            "LED_RIGHT_TOP",
            "LED_RIGHT_MIDDLE_TOP"
        ],

        "ROOM_3": [
            "LED_ROOM3_SOUTH",
            "LED_ROOM3_WEST",
            "LED_BOTTOM_LEFT_A",
            "LED_BOTTOM_LEFT_B",
            "LED_LEFT_MIDDLE_BOTTOM",
            "LED_LEFT_BOTTOM"
        ],

        "ROOM_4": [
            "LED_ROOM4_SOUTH",
            "LED_ROOM4_EAST",
            "LED_BOTTOM_RIGHT_A",
            "LED_BOTTOM_RIGHT_B",
            "LED_RIGHT_MIDDLE_BOTTOM",
            "LED_RIGHT_BOTTOM"
        ]

    }

    for room in dangerous_rooms:

        if led in risky_sections.get(room, []):
            return 100

    return 1


# ==========================================
# 10. FIND ONE EVACUATION ROUTE
# ==========================================

def find_safe_route(start_room, dangerous_rooms):

    valid_rooms = {
        "ROOM_1",
        "ROOM_2",
        "ROOM_3",
        "ROOM_4"
    }

    exits = {"EXIT_A", "EXIT_B"}

    if start_room not in valid_rooms:
        return None, []

    if start_room in dangerous_rooms:
        return None, []

    priority_queue = [
        (0, start_room, [start_room], [])
    ]

    best_risk = {start_room: 0}

    while priority_queue:

        current_risk, current, path, leds = heapq.heappop(
            priority_queue
        )

        if current_risk > best_risk.get(
            current, float("inf")
        ):
            continue

        if current in exits:
            return path, leds

        for neighbour, led, edge_risk in building[current]:

            if neighbour in dangerous_rooms:
                continue

            actual_risk = max(
                edge_risk,
                get_edge_risk(led, dangerous_rooms)
            )

            new_risk = current_risk + actual_risk

            if new_risk < best_risk.get(
                neighbour, float("inf")
            ):

                best_risk[neighbour] = new_risk

                new_path = path + [neighbour]

                new_leds = leds + (
                    [led] if led else []
                )

                heapq.heappush(
                    priority_queue,
                    (
                        new_risk,
                        neighbour,
                        new_path,
                        new_leds
                    )
                )

    return None, []


# ==========================================
# 11. ROUTES FOR ALL UNAFFECTED ROOMS
# ==========================================

def find_safe_routes(dangerous_rooms):

    all_routes = {}
    all_leds = set()

    rooms = [
        "ROOM_1",
        "ROOM_2",
        "ROOM_3",
        "ROOM_4"
    ]

    for room in rooms:

        if room not in dangerous_rooms:

            route, leds = find_safe_route(
                room,
                dangerous_rooms
            )

            if route is not None:

                all_routes[room] = route
                all_leds.update(leds)

    return all_routes, sorted(all_leds)
