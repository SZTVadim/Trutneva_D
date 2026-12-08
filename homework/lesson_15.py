def find_log_entries(log_type):
    with open("../data_test/application.log", "r") as log_file:
        for line in log_file:
            if log_type in line:
                print(line.strip())


print("Поиск ERROR")
find_log_entries("ERROR")


def service_tickets(total):
    for i in range(1, total + 1):
        yield f"Талон №{i}"


print("Выдача талонов")
tickets_gen = service_tickets(3)

print(next(tickets_gen))

for ticket in tickets_gen:
    print(ticket)
