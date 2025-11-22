"""
Example usage script for the Multi-Agent Tourism System.
Demonstrates how to use the TourismAgent programmatically.
"""

from agents.tourism_agent import TourismAgent


def main():
    """Example usage of the Tourism Agent."""
    
    # Initialize the agent
    print("Initializing Tourism Agent...")
    agent = TourismAgent()
    print("✓ Agent initialized\n")
    
    # Example 1: Places only
    print("=" * 60)
    print("Example 1: Planning a trip (places only)")
    print("=" * 60)
    query1 = "I'm going to go to Bangalore, let's plan my trip"
    print(f"Query: {query1}\n")
    
    result1 = agent.process_query(query1, "Bangalore")
    print(f"Response: {result1['response']}\n")
    
    # Example 2: Weather only
    print("=" * 60)
    print("Example 2: Weather information only")
    print("=" * 60)
    query2 = "I'm going to go to Bangalore, what is the temperature there"
    print(f"Query: {query2}\n")
    
    result2 = agent.process_query(query2, "Bangalore")
    print(f"Response: {result2['response']}\n")
    
    # Example 3: Both weather and places
    print("=" * 60)
    print("Example 3: Complete information (weather + places)")
    print("=" * 60)
    query3 = "I'm going to go to Bangalore, what is the temperature there? And what are the places I can visit?"
    print(f"Query: {query3}\n")
    
    result3 = agent.process_query(query3, "Bangalore")
    print(f"Response: {result3['response']}\n")
    
    # Example 4: Non-existent place
    print("=" * 60)
    print("Example 4: Non-existent place (error handling)")
    print("=" * 60)
    query4 = "I'm going to go to Xyzabc123, what is the temperature there"
    print(f"Query: {query4}\n")
    
    result4 = agent.process_query(query4, "Xyzabc123")
    print(f"Response: {result4['response']}\n")
    
    print("=" * 60)
    print("All examples completed!")
    print("=" * 60)


if __name__ == "__main__":
    main()

