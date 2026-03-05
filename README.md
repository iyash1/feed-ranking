
# Feed Ranking Algorithm 📱

## Overview
This algorithm ranks social media posts based on three key factors to show you the most relevant content first.

## How It Works 🚀

### Scoring System
Each post receives a **score** calculated from:

#### 1. **Relationship Weight** 👥
- **Close Friends**: 50 points
- **Groups**: 10 points
- **Pages**: 5 points

Posts from close friends are prioritized higher!

#### 2. **Engagement** ❤️
- Each like = 2 points
- More likes = higher score

#### 3. **Recency** ⏰
- Newer posts score higher
- Score decreases as posts get older
- Maximum recency bonus: 100 points

### Final Score Calculation
```
Total Score = Relationship Weight + (Likes × 2) + Recency Score
```

## Example 📊

| Author | Relation | Likes | Age | Score |
|--------|----------|-------|-----|-------|
| Alice | close_friend | 20 | 10 min | 130 |
| Bob | group | 5 | 2 min | 108 |
| Dave | page | 100 | 120 min | 105 |
| Charlie | close_friend | 3 | 60 min | 93 |

**Result**: Feed shows Alice → Bob → Dave → Charlie ✅
