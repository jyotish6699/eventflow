def parse_event(raw_data):

    if ":" not in raw_data:
        print("[INVALID EVENT FORMAT]")
        return
    
    source, event = raw_data.split(":", 1)

    source = source.strip()
    event = event.strip()

    print("\n[EVENT RECEIVED]")
    print(f"Source: {source}")
    print(f"Event: {event}")
    print()