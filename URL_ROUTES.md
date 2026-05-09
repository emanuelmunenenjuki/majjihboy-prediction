# 🌐 Football Predictions Pro - URL Routes

## Main Routes

| URL | Purpose | Requires Auth |
|-----|---------|---------------|
| `/` | Home page with stats and recent content | No |
| `/register/` | User registration form | No |
| `/login/` | User login form | No |
| `/logout/` | User logout | Yes |
| `/profile/` | User profile with tabs | Yes |
| `/admin/` | Django admin panel | Staff only |

## Predictions Routes

| URL | Purpose | Requires Auth |
|-----|---------|---------------|
| `/predictions/free/` | Browse free predictions | No |
| `/predictions/premium/` | Premium predictions (access controlled) | Premium only |
| `/predictions/<id>/` | Prediction detail page | No |
| `/predictions/<id>/like/` | Like/Unlike a prediction | Yes |
| `/predictions/my-predictions/` | User's liked predictions | Yes |

## Accumulators Routes

| URL | Purpose | Requires Auth |
|-----|---------|---------------|
| `/accumulators/free/` | Browse free accumulators | No |
| `/accumulators/premium/` | Premium accumulators (access controlled) | Premium only |
| `/accumulators/<id>/` | Accumulator detail page | No |
| `/accumulators/<id>/like/` | Like/Unlike an accumulator | Yes |
| `/accumulators/my-accumulators/` | User's liked accumulators | Yes |

## Admin Routes

| URL | Purpose | Access |
|-----|---------|--------|
| `/admin/` | Admin dashboard | Superuser/Staff |
| `/admin/users/customuser/` | Manage users | Superuser/Staff |
| `/admin/users/premiumcode/` | Manage premium codes | Superuser/Staff |
| `/admin/users/useractivitylog/` | View user activity | Superuser/Staff |
| `/admin/predictions/prediction/` | Manage predictions | Superuser/Staff |
| `/admin/predictions/comment/` | Manage comments | Superuser/Staff |
| `/admin/predictions/predictionlike/` | View prediction likes | Superuser/Staff |
| `/admin/accumulators/accumulator/` | Manage accumulators | Superuser/Staff |
| `/admin/accumulators/accumulatorlike/` | View accumulator likes | Superuser/Staff |
| `/admin/teams/league/` | Manage leagues | Superuser/Staff |
| `/admin/teams/team/` | Manage teams | Superuser/Staff |
| `/admin/teams/match/` | Manage matches | Superuser/Staff |

## URL Parameters

### Prediction/Accumulator Detail
```
/predictions/<id>/      where id = prediction ID (integer)
/accumulators/<id>/     where id = accumulator ID (integer)
```

### Search/Filter Parameters
```
/predictions/free/?search=term                    # Search predictions
/predictions/free/?type=home_win                  # Filter by type
/predictions/free/?confidence=high                # Filter by confidence
/accumulators/free/?search=term                   # Search accumulators
/accumulators/free/?status=won                    # Filter by status
```

## Query Parameters for Listings

### Predictions
- `search` - Search in team names and analysis
- `type` - Prediction type (home_win, draw, away_win, etc.)
- `confidence` - Confidence level (low, medium, high, very_high)
- `page` - Page number for pagination

### Accumulators
- `search` - Search in name and description
- `status` - Status (pending, won, lost, partially_won, void)
- `page` - Page number for pagination

## Example URLs in Practice

```
# Browse free predictions with filters
http://localhost:8000/predictions/free/?search=Man%20United&type=home_win

# View a specific prediction
http://localhost:8000/predictions/42/

# Like a prediction
http://localhost:8000/predictions/42/like/

# View premium accumulators (premium users only)
http://localhost:8000/accumulators/premium/

# User's liked predictions
http://localhost:8000/predictions/my-predictions/

# Admin: Add new prediction
http://localhost:8000/admin/predictions/prediction/add/

# Admin: Edit team
http://localhost:8000/admin/teams/team/5/change/

# Search league in admin
http://localhost:8000/admin/teams/league/?search=Premier
```

## Redirect Behavior

### After Login
- Default: Redirects to home page
- Can specify `?next=/predictions/premium/` to redirect after login

### After Logout
- Redirects to home page

### After Registration
- Redirects to login page

## Special Routes

### For Premium Members Only
```
/predictions/premium/        # Premium predictions page
/accumulators/premium/       # Premium accumulators page
http://wa.me/NUMBER          # WhatsApp link (external)
```

### For Authenticated Users Only
```
/profile/                    # Profile page
/logout/                     # Logout
/predictions/<id>/like/      # Like prediction
/accumulators/<id>/like/     # Like accumulator
/predictions/my-predictions/ # My liked predictions
/accumulators/my-accumulators/ # My liked accumulators
```

### Public Routes
```
/                           # Home page
/register/                  # Registration
/login/                     # Login
/predictions/free/          # Free predictions
/accumulators/free/         # Free accumulators
/predictions/<id>/          # Prediction details
/accumulators/<id>/         # Accumulator details
```

## API Endpoints (REST Framework - Ready for Implementation)

When REST API is implemented (not yet active):

```
/api/predictions/             # List predictions
/api/predictions/<id>/        # Get prediction detail
/api/accumulators/            # List accumulators
/api/accumulators/<id>/       # Get accumulator detail
/api/users/profile/           # User profile
/api/teams/                   # List teams
/api/leagues/                 # List leagues
/api/matches/                 # List matches
```

## HTTP Methods Used

| Method | Routes | Purpose |
|--------|--------|---------|
| GET | All listed above | Retrieve data and display pages |
| POST | /register/, /login/, /profile/, /like/ | Submit forms, create/update data |
| DELETE | Admin panel | Delete records |

## Static & Media Routes

```
/static/                      # Static files (CSS, JS, images)
/media/                       # User uploaded files (profile pics)
```

## Redirects Summary

```
Unauthenticated:
  /profile/        → /login/?next=/profile/
  /predictions/my-predictions/ → /login/?next=/predictions/my-predictions/
  /accumulators/my-accumulators/ → /login/?next=/accumulators/my-accumulators/
  /predictions/<id>/like/      → /login/?next=/predictions/<id>/like/

Non-Premium:
  /predictions/premium/        → Premium locked page
  /accumulators/premium/       → Premium locked page

After logout:
  Any page         → /

After login:
  /login/          → /

After registration:
  /register/       → /login/
```

## Admin Site Organization

### Teams
- Leagues (manage football leagues)
- Teams (manage football teams)
- Matches (manage matches between teams)

### Predictions
- Predictions (manage football match predictions)
- Comments (manage prediction comments)
- Prediction Likes (view prediction likes - read only)

### Accumulators
- Accumulators (manage prediction accumulators)
- Accumulator Likes (view accumulator likes - read only)

### Users
- Users (manage user accounts)
- Activity Logs (view user activity - read only)
- Premium Codes (manage premium subscription codes)

## Error Handling

- **404 Not Found** - Invalid prediction/accumulator ID
- **403 Forbidden** - Accessing premium content without premium
- **401 Unauthorized** - Accessing protected routes without login
- **400 Bad Request** - Invalid form data

## Testing URLs

### Test User Registration
```
http://localhost:8000/register/
```

### Test User Login
```
http://localhost:8000/login/
```

### Test Free Content
```
http://localhost:8000/predictions/free/
http://localhost:8000/accumulators/free/
```

### Test Premium Content (Will show lock if not premium)
```
http://localhost:8000/predictions/premium/
http://localhost:8000/accumulators/premium/
```

### Test Admin Panel
```
http://localhost:8000/admin/
```

---

## Notes

- All URLs are case-sensitive
- IDs are integers (e.g., 1, 2, 3, etc.)
- Pagination defaults to 12 items per page
- Search is case-insensitive
- Filters work in combination (e.g., `?type=home_win&confidence=high`)

**Last Updated**: May 9, 2026

