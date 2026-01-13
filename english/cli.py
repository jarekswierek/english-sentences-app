import random
import os
from pathlib import Path

import pandas as pd
import typer
from typing_extensions import Annotated

app = typer.Typer()

def get_data_path() -> Path:
    """Get the path to the data directory."""
    # Get the directory of the current file
    current_dir = Path(__file__).parent.parent
    return current_dir / "data" / "sentences.csv"

def load_sentences() -> pd.DataFrame:
    """Load sentences from the CSV file."""
    data_path = get_data_path()
    if not data_path.exists():
        typer.echo(f"Error: Data file not found at {data_path}")
        raise typer.Exit(1)
    
    return pd.read_csv(data_path)

@app.command()
def translate(
    show: Annotated[bool, typer.Option("--show/--no-show", "-s/-n", help="Show translation immediately")] = False
):
    """Display sentences one after another until Ctrl+C is pressed."""
    try:
        # Load sentences
        sentences = load_sentences()
        
        if len(sentences) == 0:
            typer.echo("Error: No sentences found in the data file.")
            raise typer.Exit(1)
            
        typer.echo("Displaying sentences one by one. Press Enter to show English, then Enter again for next sentence.")
        typer.echo("Press Ctrl+C at any time to exit.")
        
        # Track which sentences have been used
        used_indices = set()
        total_sentences = len(sentences)
        
        # Continue displaying sentences until interrupted or all sentences used
        while len(used_indices) < total_sentences:
            # Pick a random sentence that hasn't been used yet
            available_indices = list(set(range(total_sentences)) - used_indices)
            
            if not available_indices:
                typer.echo("\nYou've gone through all available sentences!")
                break
                
            random_index = random.choice(available_indices)
            sentence = sentences.iloc[random_index]
            
            # Mark this sentence as used
            used_indices.add(random_index)
            
            # Display Polish sentence and remaining count
            remaining = total_sentences - len(used_indices)
            typer.echo(f"\nPolish: {sentence['polish']}")
            typer.echo(f"({remaining} sentences remaining)")
            
            # Show translation immediately if --show flag is used
            if show:
                typer.echo(f"\nEnglish: {sentence['english']}")
                
                # Wait for user to press Enter to continue to next sentence
                input("\nPress Enter for next sentence...")
                
                # Clear the screen for the next sentence
                os.system('clear' if os.name == 'posix' else 'cls')
            else:
                # Wait for user to press Enter to see translation
                input("\nPress Enter to see English translation...")
                
                # Show the English translation
                typer.echo(f"\nEnglish: {sentence['english']}")
                
                # Wait for another Enter press to move to next sentence
                input("\nPress Enter for next sentence...")
                
                # Clear the screen for the next sentence
                os.system('clear' if os.name == 'posix' else 'cls')
                
        # If we've used all sentences, let the user know
        if len(used_indices) >= total_sentences:
            typer.echo("You've gone through all available sentences!")
            typer.echo("Press Ctrl+C to exit or run the program again to start over.")
            
            # Wait indefinitely until Ctrl+C is pressed
            while True:
                input()
            
    except KeyboardInterrupt:
        typer.echo("\nExiting application. Goodbye!")
        raise typer.Exit(0)
    except Exception as e:
        typer.echo(f"An error occurred: {e}")
        raise typer.Exit(1)

if __name__ == "__main__":
    app()
