# Amazon Reviews 2023 Dataset Documentation

## Current Data Status

### Downloaded Categories
| Category | Reviews | File Size | Users | Items | Status |
|----------|---------|-----------|-------|-------|--------|
| All_Beauty | 701.5K | ~31MB | 632K | 112.6K | ✅ Ready |
| Amazon_Fashion | 2.5M | ~95MB | 2.0M | 825.9K | ✅ Ready |

### Total Statistics
- **Total Reviews**: 3.2M
- **Total Storage**: ~200MB compressed
- **S3 Location**: `s3://amazon-reviews-ml-[ACCOUNT]/data/raw/`

## Data Schema

### Review Fields (JSONL)
- `rating`: float (1.0-5.0)
- `title`: string
- `text`: string (review body)  
- `asin`: string (product ID)
- `parent_asin`: string (for joining with metadata)
- `user_id`: string
- `timestamp`: int (unix time)
- `verified_purchase`: boolean
- `helpful_vote`: int

### Metadata Fields (JSONL)
- `parent_asin`: string (join key)
- `title`: string (product name)
- `average_rating`: float
- `rating_number`: int
- `features`: list
- `price`: float
- `categories`: list

## Processing Strategy
- **Day 1-3**: Use All_Beauty (smallest) for development
- **Day 4-7**: Add Amazon_Fashion for multi-category testing
- **Week 2**: Scale to additional categories as needed

## Cost Estimates
- Current S3 storage: < $0.01/month
- Processing costs: Free tier eligible
