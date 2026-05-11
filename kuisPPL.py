print("Tester: Nova Kurnia Putri - 235150207111027")

print("\nMAPPING:")
print("C1 = Mahasiswa Terdaftar")
print("C2 = Tidak Memiliki Pelanggaran")
print("C3 = Ruang Tersedia")

#DECISION TABLE TESTING
def booking(c1, c2, c3):
    #C1 = mahasiswa terdaftar
    #C2 = tidak memiliki pelanggaran
    #C3 = ruang tersedia

    if not c1:
        return "DITOLAK: TIDAK TERDAFTAR"
    if not c2:
        return "DITOLAK: MEMILIKI PELANGGARAN"
    if not c3:
        return "DITOLAK: RUANG TIDAK TERSEDIA"
    return "BOOKING BERHASIL"


print("\nDECISION TABLE TEST:")
test_case = [
    #VALID
    (True, True, True),

    #INVALID
    (False, True, True),
    (True, False, True),
    (True, True, False)
]

for tc in test_case:
    result = booking(*tc)
    print(f"{tc} => {result}")

#STATE TRANSITION TESTING
class System:

    def __init__(self):
        self.state = "AVAILABLE"

    def handle(self, event):

        #AVAILABLE -> BOOKED
        if self.state == "AVAILABLE":

            if event == "BOOK_ROOM":
                self.state = "BOOKED"

            else:
                raise Exception(
                    f"Event {event} tidak valid dari state AVAILABLE"
                )

        #BOOKED -> IN_USE
        elif self.state == "BOOKED":

            if event == "CHECK_IN":
                self.state = "IN_USE"

            else:
                raise Exception(
                    f"Event {event} tidak valid dari state BOOKED"
                )

        #IN_USE -> FINISHED
        elif self.state == "IN_USE":

            if event == "FINISH_USAGE":
                self.state = "FINISHED"

            else:
                raise Exception(
                    f"Event {event} tidak valid dari state IN_USE"
                )

        #FINISHED -> AVAILABLE
        elif self.state == "FINISHED":

            if event == "RESET_ROOM":
                self.state = "AVAILABLE"

            else:
                raise Exception(
                    f"Event {event} tidak valid dari state FINISHED"
                )


#VALID TRANSITION
print("\nVALID TRANSITION TEST")

nova = System()

print("Initial State =>", nova.state)

nova.handle("BOOK_ROOM")
print("BOOK_ROOM =>", nova.state)

nova.handle("CHECK_IN")
print("CHECK_IN =>", nova.state)

nova.handle("FINISH_USAGE")
print("FINISH_USAGE =>", nova.state)

nova.handle("RESET_ROOM")
print("RESET_ROOM =>", nova.state)


#INVALID TRANSITION
print("\nINVALID TRANSITION TEST")

nova2 = System()
print("Initial State =>", nova2.state)

try:
    # INVALID: AVAILABLE langsung CHECK_IN
    nova2.handle("CHECK_IN")

except Exception as e:
    print("ERROR =>", e)
    #memastikan state tetap konsisten
    print("State Setelah Error =>", nova2.state)


#TEST LONCAT STATE
print("\nTEST LONCAT STATE")
nova3 = System()
print("Initial State =>", nova3.state)

try:
    #VALID:AVAILABLE -> BOOKED
    nova3.handle("BOOK_ROOM")
    print("BOOK_ROOM =>", nova3.state)

    #INVALID: BOOKED langsung FINISH_USAGE
    nova3.handle("FINISH_USAGE")

except Exception as e:
    print("ERROR =>", e)
    #memastikan state tetap BOOKED karena transition ditolak
    print("State Setelah Error =>", nova3.state)