hospital_records = ['Amos', 'Betty', 'Charles']
field_notes = hospital_records[:]

# Add a new admission to the hospital's official log
hospital_records.append('Diana')

# Add a follow-up case to the doctor's own field notes
field_notes.append('Edward')

print("The hospital's updated log (includes Diana):")
print(hospital_records)

print("\nThe doctor's updated field notes (includes Edward):")
print(field_notes)