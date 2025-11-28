"""
Stack Overflow Auto Search Tool
Main entry point for the application
"""

from gui import create_gui


def main():
    """
    Main function to start the application
    """
    print("Starting Stack Overflow Auto Search Tool...")
    print("Loading GUI...")
    
    try:
        create_gui()
    except KeyboardInterrupt:
        print("\nApplication closed by user")
    except Exception as e:
        print(f"Error starting application: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
