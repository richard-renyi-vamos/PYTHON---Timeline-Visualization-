import matplotlib.pyplot as plt

def plot_timeline(events):
    """
    Creates a horizontal timeline visualization from a dictionary of events.
    
    Parameters:
    events (dict): Keys are years (int), values are event descriptions (str).
    """
    years = list(events.keys())
    descriptions = list(events.values())
    
    # Create figure
    fig, ax = plt.subplots(figsize=(10, 4))
    
    # Plot timeline as a horizontal line
    ax.hlines(y=0, xmin=min(years)-1, xmax=max(years)+1, color='black', linewidth=1)
    
    # Add markers for each year
    ax.scatter(years, [0]*len(years), color="blue", s=100, zorder=2)
    
    # Annotate each event
    for i, (year, desc) in enumerate(events.items()):
        ax.text(year, 0.3 if i % 2 == 0 else -0.3, f"{year}\n{desc}", 
                ha="center", va="center", fontsize=9,
                bbox=dict(boxstyle="round,pad=0.3", facecolor="lightyellow", alpha=0.7))
    
    # Clean up plot
    ax.set_ylim(-1, 1)
    ax.axis("off")
    plt.title("Timeline Visualization", fontsize=14, fontweight="bold")
    plt.show()


# Example usage
events = {
    2005: "Started High School",
    2010: "Graduated & First Job",
    2015: "Moved Abroad",
    2020: "Career Promotion",
    2025: "Big Life Event"
}

plot_timeline(events)
