from fast_flights import get_flights, FlightQuery, Passengers, create_query

def verify_multi_airport():
    # Search from London (LHR, LGW) to New York (JFK, EWR)
    # Using a date far in the future to ensure availability
    fq = FlightQuery(
        date="2025-12-25",
        from_airport=["LHR", "LGW"],
        to_airport=["JFK", "EWR"],
        max_stops=0
    )
    
    q = create_query(
        flights=[fq],
        trip="one-way",
        passengers=Passengers(adults=1),
        seat="economy"
    )
    
    print(f"Querying: {fq}")
    
    try:
        result = get_flights(q)
        
        print(f"Found {len(result)} flights.")
        
        for i, flight in enumerate(result[:3]):
            first_leg = flight.flights[0]
            last_leg = flight.flights[-1]
            print(f"Flight {i+1}: {first_leg.from_airport.code} -> {last_leg.to_airport.code} | Price: {flight.price}")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    verify_multi_airport()
