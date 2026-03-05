import journal
from datetime import datetime

now = datetime.now()
formatted_date = now.strftime("%B %d, %y")
journal_name = "default"

def main(): 
    print_header()
    print_event_loop()

def print_header():
    print('-----------------------')
    print('Welcome to your Journal')
    print(f'Date: {formatted_date}')
    print('-----------------------')

def print_event_loop():
    print('What do you want to do?')
    
    cmd = 'EMPTY' 
    journal_entries = journal.load(journal_name)

    while cmd != 'x' and cmd:
        cmd = input('[L]ist entries, [A]dd entry, E[x]it:')
        cmd = cmd.lower().strip()

        if cmd == 'l': 
            list_entries(journal_entries)
        elif cmd == 'a':
            add_entries(journal_entries)
        elif cmd != 'x' and cmd:
            print('Sorry, invalid input. Please try again.')
     
    journal.save(journal_name, journal_entries)
    print('Thank you!')

def list_entries(data):
    print('Your journal entries:')
    entries = reversed(data)
    for idx, entry in enumerate(entries):
        print('[{0}] [{1}]'.format(idx+1, entry))

def add_entries(journal_entries):
    entry = input(f'{formatted_date}: ')
    journal.add_entry(entry, journal_entries)
    
print(__name__)
if __name__ == "__main__":
    main()