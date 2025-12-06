import re
import tkinter as tk
from tkinter import scrolledtext, messagebox
from html.parser import HTMLParser
import urllib.request
import ssl
import random
from collections import Counter

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

class ProspectParser(HTMLParser):
    '''HTMLParser to extract and count prospect name mentions'''
    
    def __init__(self, prospect_full_names):
        super().__init__()
        self.prospect_full_names = prospect_full_names  # Store full names
        self.name_parts_map = {}  # Map name parts back to full names
        self.mention_counter = Counter()  # Count mentions by full name
        self.total_words = 0
        
        # Build lookup map: each name part maps to its full name(s)
        for full_name in prospect_full_names:
            parts = full_name.split()
            for part in parts:
                if part not in self.name_parts_map:
                    self.name_parts_map[part] = []
                self.name_parts_map[part].append(full_name)
        
    def handle_data(self, data):
        """
        Process text data to find prospect name mentions.
        Consolidates partial name matches to full prospect names.
        """
        # Clean and split text into words
        words = re.findall(r'\b[A-Za-z]+\b', data)
        self.total_words += len(words)
        
        # Check each word against our name parts
        for word in words:
            if word in self.name_parts_map:
                # This word is part of one or more prospect names
                # If it maps to multiple prospects, count for all
                # (e.g., if two prospects share "Smith")
                for full_name in self.name_parts_map[word]:
                    self.mention_counter[full_name] += 1
    
    def get_results(self):
        '''Returns sorted results by mention count (descending)'''
        return self.mention_counter.most_common()

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

class Firework_bit:
    '''A single firework particle'''
    def __init__(self, canvas, x, y, color):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.color = color
        self.vx = random.uniform(-8, 8)
        self.vy = random.uniform(-10, 2)
        self.gravity = 0.3
        self.life = 40
        self.size = random.randint(3, 6)
        self.id = canvas.create_oval(
            x, y, x + self.size, y + self.size,
            fill=color, outline=''
        )
    
    def update(self):
        '''Update particle position and life'''
        self.vy += self.gravity
        self.x += self.vx
        self.y += self.vy
        self.life -= 1
        self.canvas.move(self.id, self.vx, self.vy)
        return self.life > 0
    
    def destroy(self):
        '''Remove particle from canvas'''
        self.canvas.delete(self.id)

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

def start_gui():
    """
    Initializes and runs the Prospect Monitor GUI application.
    """
    root = tk.Tk()
    root.title("Prospect Monitor - Sports Buzz Tracker")
    root.geometry("950x700")
    root.configure(bg="#000000")

    # Store article URLs
    article_urls = []

    # Firework setup
    particles = []
    fireworks_colors = ['#00ffff', '#00cccc', '#00e5e5', '#ffffff', 
                        '#66ffff', '#33cccc', '#80ffff']
    
    firework_canvas = tk.Canvas(
        root, 
        width=950, 
        height=700, 
        bg="#000000", 
        highlightthickness=0
    )
    firework_canvas.place(x=0, y=0)
    
    # Title label
    title_label = tk.Label(
        root,
        text="PROSPECT MONITOR",
        font=("Arial", 22, "bold"),
        bg="#000000",
        fg="#00ffff"
    )
    title_label.pack(pady=15)
    
    subtitle_label = tk.Label(
        root,
        text="~~Track Any sports Prospect Buzz Across Multiple Articles~~",
        font=("Arial", 10, "italic"),
        bg="#000000",
        fg="#00cccc"
    )
    subtitle_label.pack()
    
    # Prospects input section
    prospects_label = tk.Label(
        root,
        text="Enter Prospect Names (comma-separated):",
        font=("Arial", 11, "bold"),
        bg="#000000",
        fg="#00ffff"
    )
    prospects_label.pack(anchor="w", padx=20, pady=(15, 5))
    
    prospects_entry = tk.Entry(
        root,
        font=("Arial", 10),
        width=110,
        bg="#1a1a1a",
        fg="#00ffff",
        insertbackground="#00ffff"
    )
    prospects_entry.pack(padx=20, pady=5)
    prospects_entry.insert(0, "Konnor Griffin, Kevin McGonigle, Leo De Vries, Jesús Made, JJ Wetherholt, Sebastian Walcott, Samuel Basallo, Max Clark, Colt Emerson, Walker Jenkins")
    
    # URL input section
    url_label = tk.Label(
        root,
        text="Enter URL:",
        font=("Arial", 11, "bold"),
        bg="#000000",
        fg="#00ffff"
    )
    url_label.pack(anchor="w", padx=20, pady=(15, 5))
    
    url_frame = tk.Frame(root, bg="#000000")
    url_frame.pack(padx=20, pady=5, fill="x")
    
    url_entry = tk.Entry(
        url_frame,
        font=("Arial", 10),
        width=95,
        bg="#1a1a1a",
        fg="#00ffff",
        insertbackground="#00ffff"
    )
    url_entry.pack(side="left", padx=(0, 5))
    
    add_btn = tk.Button(
        url_frame,
        text="➕ ADD",
        font=("Arial", 9, "bold"),
        bg="#00cccc",
        fg="#000000",
        command=lambda: add_url(),
        cursor="hand2",
        width=8
    )
    add_btn.pack(side="left")
    
    # Main content area with two columns
    content_frame = tk.Frame(root, bg="#000000")
    content_frame.pack(padx=20, pady=15, fill="both", expand=True)
    
    # LEFT SIDE - Articles List
    left_frame = tk.Frame(content_frame, bg="#000000")
    left_frame.pack(side="left", fill="both", expand=True)
    
    articles_label = tk.Label(
        left_frame,
        text="Articles being Monitored:",
        font=("Arial", 11, "bold"),
        bg="#000000",
        fg="#00ffff"
    )
    articles_label.pack(anchor="w", pady=(0, 5))
    
    articles_display = scrolledtext.ScrolledText(
        left_frame,
        width=50,
        height=18,
        font=("Courier", 9),
        bg="#0d0d0d",
        fg="#00ffff",
        insertbackground="#00ffff",
        state=tk.DISABLED
    )
    articles_display.pack(fill="both", expand=True)
    
    # RIGHT SIDE - Rankings
    right_frame = tk.Frame(content_frame, bg="#000000")
    right_frame.pack(side="right", fill="both", expand=True, padx=(15, 0))
    
    result_label = tk.Label(
        right_frame,
        text="Buzz Rankings:",
        font=("Arial", 11, "bold"),
        bg="#000000",
        fg="#00ffff"
    )
    result_label.pack(anchor="w", pady=(0, 5))
    
    result_display = scrolledtext.ScrolledText(
        right_frame,
        width=50,
        height=18,
        font=("Courier", 10),
        bg="#0d0d0d",
        fg="#00ffff",
        insertbackground="#00ffff",
        state=tk.DISABLED
    )
    result_display.pack(fill="both", expand=True)

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    
    def create_firework(x, y):
        '''Create a burst of particles at position'''
        color = random.choice(fireworks_colors)
        for _ in range(25):
            particles.append(Firework_bit(firework_canvas, x, y, color))
    
    def launch_fireworks():
        '''Launch multiple fireworks at random positions'''
        for _ in range(5):
            x = random.randint(50, 900)
            y = random.randint(50, 150)
            create_firework(x, y)
    
    def animate_fireworks():
        '''Update all particles'''
        for p in particles[:]:
            if not p.update():
                p.destroy()
                particles.remove(p)
        if particles:
            root.after(30, animate_fireworks)

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    
    def add_url():
        '''Add URL to the articles list'''
        url = url_entry.get().strip()
        
        if not url:
            messagebox.showwarning("Input Error", "Please enter a URL.")
            return
        
        if url in article_urls:
            messagebox.showinfo("Duplicate", "This URL is already in the list.")
            return
        
        article_urls.append(url)
        update_articles_display()
        url_entry.delete(0, tk.END)
    
    def update_articles_display():
        '''Update the articles list display'''
        articles_display.config(state=tk.NORMAL)
        articles_display.delete('1.0', tk.END)
        
        if article_urls:
            for i, url in enumerate(article_urls, 1):
                # Truncate long URLs for display
                display_url = url if len(url) <= 55 else url[:52] + "..."
                articles_display.insert(tk.END, f"[{i}] {display_url}\n\n")
        else:
            articles_display.insert(tk.END, "No articles added yet.\n")
            articles_display.insert(tk.END, "Add URLs above to begin analysis.")
        
        articles_display.config(state=tk.DISABLED)
    
    def clear_articles():
        '''Clear all articles from the list'''
        article_urls.clear()
        update_articles_display()
        result_display.config(state=tk.NORMAL)
        result_display.delete('1.0', tk.END)
        result_display.config(state=tk.DISABLED)

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    
    def on_analyze():
        '''Triggered when the Analyze button is pressed'''
        
        prospects_input = prospects_entry.get()
        
        result_display.config(state=tk.NORMAL)
        result_display.delete('1.0', tk.END)
        
        if not article_urls:
            messagebox.showwarning("Input Error", "Please add at least one article URL.")
            result_display.config(state=tk.DISABLED)
            return
        
        if not prospects_input:
            messagebox.showwarning("Input Error", "Please enter prospect names.")
            result_display.config(state=tk.DISABLED)
            return
        
        # Parse prospect names - keep as full names for consolidation
        prospect_names = [name.strip() for name in prospects_input.split(',') if name.strip()]
        
        # Aggregate counter for all articles
        total_counter = Counter()
        total_words = 0
        successful_articles = 0
        
        result_display.insert(tk.END, f"Analyzing {len(article_urls)} article(s)...\n\n")
        root.update()
        
        context = ssl._create_unverified_context()
        
        for i, url in enumerate(article_urls, 1):
            try:
                req = urllib.request.Request(
                    url,
                    data=None,
                    headers={'User-Agent': 'Mozilla/5.0'}
                )
                
                with urllib.request.urlopen(req, context=context, timeout=10) as response:
                    html_content = response.read().decode('utf-8')
                
                parser = ProspectParser(prospect_names)
                parser.feed(html_content)
                
                # Aggregate results
                total_counter.update(parser.mention_counter)
                total_words += parser.total_words
                successful_articles += 1
                
            except Exception as e:
                result_display.insert(tk.END, f"Article {i} failed: {str(e)[:40]}...\n")
                root.update()
        
        # Display aggregated results
        results = total_counter.most_common()
        
        if results:
            result_display.delete('1.0', tk.END)
            result_display.insert(tk.END, "=" * 50 + "\n")
            result_display.insert(tk.END, "  PROSPECT BUZZ RANKINGS\n")
            result_display.insert(tk.END, "=" * 50 + "\n\n")
            
            total_mentions = sum(count for _, count in results)
            
            for rank, (name, count) in enumerate(results, 1):
                percentage = (count / total_mentions * 100) if total_mentions > 0 else 0
                bar = "█" * int(percentage / 5)
                
                result_display.insert(tk.END, f"#{rank}  {name}\n")
                result_display.insert(tk.END, f"    Mentions: {count} ({percentage:.1f}%)\n")
                result_display.insert(tk.END, f"    {bar}\n\n")
            
            result_display.insert(tk.END, "=" * 50 + "\n")
            result_display.insert(tk.END, f"Total Mentions: {total_mentions}\n")
            result_display.insert(tk.END, f"Articles Analyzed: {successful_articles}/{len(article_urls)}\n")
            result_display.insert(tk.END, f"Combined Word Count: ~{total_words}\n")
            
            # Launch fireworks for success!
            launch_fireworks()
            animate_fireworks()
        else:
            result_display.delete('1.0', tk.END)
            result_display.insert(tk.END, "No prospect mentions found.\n")
            result_display.insert(tk.END, "Try different articles or check prospect names.")
        
        result_display.config(state=tk.DISABLED)
    
    # Button frame at bottom
    button_frame = tk.Frame(root, bg="#000000")
    button_frame.pack(pady=10)
    
    analyze_btn = tk.Button(
        button_frame,
        text="🔍 ANALYZE BUZZ",
        font=("Arial", 12, "bold"),
        bg="#00ffff",
        fg="#000000",
        activebackground="#00cccc",
        activeforeground="#000000",
        command=on_analyze,
        cursor="hand2",
        width=18
    )
    analyze_btn.pack(side="left", padx=5)
    
    clear_btn = tk.Button(
        button_frame,
        text="CLEAR ALL",
        font=("Arial", 12, "bold"),
        bg="#ff4444",
        fg="#000000",
        activebackground="#cc0000",
        activeforeground="#ffffff",
        command=clear_articles,
        cursor="hand2",
        width=18
    )
    clear_btn.pack(side="left", padx=5)
    
    # Initialize articles display
    update_articles_display()
    
    root.mainloop()


# Run the program
if __name__ == "__main__":
    start_gui()
