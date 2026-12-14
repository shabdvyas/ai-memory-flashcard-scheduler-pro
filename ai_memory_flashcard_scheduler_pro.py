"""AI Memory Flashcard Scheduler Pro - SM-2 spaced repetition (distinct from a basic flashcard app)."""
from dataclasses import dataclass, field
from datetime import date, timedelta

@dataclass
class Card:
    front:str; back:str; ease:float=2.5; interval:int=0; reps:int=0; due:date=field(default_factory=date.today)

    def review(self,quality:int,today=None):
        """quality 0-5 (SM-2). Returns next interval in days."""
        today=today or date.today()
        if quality<3:
            self.reps=0; self.interval=1
        else:
            self.interval=1 if self.reps==0 else 6 if self.reps==1 else round(self.interval*self.ease)
            self.reps+=1
        self.ease=max(1.3,self.ease+(0.1-(5-quality)*(0.08+(5-quality)*0.02)))
        self.due=today+timedelta(days=self.interval)
        return self.interval

def main():
    cards=[Card("Capital of Australia?","Canberra"),Card("H2O chemical name?","Dihydrogen monoxide / water"),
           Card("Python keyword for function?","def"),Card("7 x 8 = ?","56")]
    # Simulate reviews over days with sample quality scores
    schedule=[(0,[5,4,5,3]),(1,[5,2,4,5]),(7,[4,4,5,4])]
    print("=== AI Memory Flashcard Scheduler Pro (SM-2) ===")
    start=date.today()
    for offset,qualities in schedule:
        day=start+timedelta(days=offset)
        print(f"\nDay {offset} ({day}):")
        for card,q in zip(cards,qualities):
            nxt=card.review(q,day)
            print(f"  {card.front:34s} quality {q}/5 -> next in {nxt}d (due {card.due}, ease {card.ease:.2f})")
    due_today=[c.front for c in cards if c.due<=start+timedelta(days=7)]
    print(f"\nCards due within a week: {len(due_today)}")

if __name__=="__main__": main()
