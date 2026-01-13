# Vercel Deployment Guide for MSLR

This guide will help you deploy the My Shangri-La Referendum System to Vercel.

## ✅ Prerequisites

1. GitHub account with the code repository
2. Vercel account (free tier works perfectly)
3. Repository URL: https://github.com/engrzani/referendom_app

## 🚀 Step-by-Step Deployment

### Step 1: Sign Up / Login to Vercel

1. Go to [https://vercel.com](https://vercel.com)
2. Click **"Sign Up"** or **"Login"**
3. Choose **"Continue with GitHub"**
4. Authorize Vercel to access your GitHub account

### Step 2: Import Your GitHub Repository

1. Once logged in, click **"Add New..."** → **"Project"**
2. Click **"Import Git Repository"**
3. Find your repository: `engrzani/referendom_app`
4. Click **"Import"**

### Step 3: Configure Project Settings

Vercel will auto-detect Django. Configure these settings:

**Framework Preset:** Other (or leave as detected)

**Build & Output Settings:**
- **Build Command:** `pip install -r requirements.txt && python manage.py collectstatic --noinput`
- **Output Directory:** Leave empty or `staticfiles`
- **Install Command:** `pip install -r requirements.txt`

**Root Directory:** Leave as `.` (root)

### Step 4: Add Environment Variables

Click **"Environment Variables"** and add these:

| Name | Value |
|------|-------|
| `DJANGO_SETTINGS_MODULE` | `mslr.settings` |
| `SECRET_KEY` | `django-insecure-mslr-referendum-shangri-la-2025` |
| `DEBUG` | `False` (for production) |
| `ALLOWED_HOSTS` | `.vercel.app` |

**Note:** For production, generate a new SECRET_KEY using:
```python
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### Step 5: Deploy

1. Click **"Deploy"**
2. Wait 2-3 minutes for build and deployment
3. Vercel will provide you with a URL like: `https://referendom-app.vercel.app`

## 📝 Post-Deployment Setup

### Initialize Database on Vercel

After first deployment, you need to run migrations. Unfortunately, Vercel doesn't support persistent databases for SQLite.

**For Production, Use a Cloud Database:**

#### Option 1: Neon PostgreSQL (Recommended - Free Tier)

1. Go to [https://neon.tech](https://neon.tech)
2. Create free account
3. Create new project
4. Copy connection string
5. Update Vercel environment variables:
   ```
   DATABASE_URL=postgresql://user:pass@host/dbname
   ```

6. Update `settings.py` to use PostgreSQL:
   ```python
   import dj_database_url
   DATABASES = {
       'default': dj_database_url.config(
           default='sqlite:///db.sqlite3',
           conn_max_age=600
       )
   }
   ```

7. Add to `requirements.txt`:
   ```
   psycopg2-binary==2.9.9
   dj-database-url==2.1.0
   ```

#### Option 2: PlanetScale MySQL (Free Tier)

1. Go to [https://planetscale.com](https://planetscale.com)
2. Create free account
3. Create database
4. Copy connection URL
5. Follow similar steps as PostgreSQL

### Run Initial Setup Commands

Since Vercel is serverless, you'll need to:

1. **Clone the deployed repo locally**
2. **Set up database locally with production database URL**
3. **Run migrations:**
   ```bash
   python manage.py migrate
   python manage.py populate_sccs
   python manage.py create_ec_account
   ```

## 🔧 Troubleshooting

### Issue: Static Files Not Loading

**Solution:**
1. Ensure `whitenoise` is in requirements.txt
2. Check `STATICFILES_STORAGE` in settings.py
3. Run: `python manage.py collectstatic`
4. Redeploy

### Issue: Database Errors

**Solution:**
- SQLite won't persist on Vercel (serverless limitation)
- Switch to PostgreSQL (Neon) or MySQL (PlanetScale)
- Update DATABASE_URL in environment variables

### Issue: Build Fails

**Solution:**
1. Check build logs in Vercel dashboard
2. Ensure all dependencies in `requirements.txt`
3. Check Python version in `runtime.txt`
4. Verify `vercel.json` configuration

### Issue: 500 Internal Server Error

**Solution:**
1. Check Function Logs in Vercel dashboard
2. Set `DEBUG=True` temporarily to see errors
3. Check ALLOWED_HOSTS includes `.vercel.app`

## 📱 Accessing Your Deployed App

Once deployed successfully, access your app at:
```
https://your-project-name.vercel.app
```

**Default EC Credentials:**
- Email: ec@referendum.gov.sr
- Password: Shangrilavote&2025@

**Test Voter Registration:**
Use any of the 20 valid SCCs from the database.

## 🔐 Security Recommendations for Production

1. **Change SECRET_KEY:**
   ```bash
   python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
   ```

2. **Set DEBUG=False** in environment variables

3. **Update ALLOWED_HOSTS** to your domain only

4. **Use HTTPS only** (Vercel provides this by default)

5. **Add CSRF_TRUSTED_ORIGINS:**
   ```python
   CSRF_TRUSTED_ORIGINS = ['https://your-app.vercel.app']
   ```

6. **Enable security headers:**
   ```python
   SECURE_SSL_REDIRECT = True
   SECURE_HSTS_SECONDS = 31536000
   SECURE_HSTS_INCLUDE_SUBDOMAINS = True
   SECURE_HSTS_PRELOAD = True
   ```

## 🎯 Alternative Deployment Options

If Vercel doesn't work well with Django (serverless limitations):

### Option 1: Railway (Recommended for Django)
- Go to [https://railway.app](https://railway.app)
- Connect GitHub repository
- Automatic deployment with persistent database
- Free $5 monthly credit

### Option 2: Render
- Go to [https://render.com](https://render.com)
- Free tier with PostgreSQL included
- Easy Django deployment

### Option 3: PythonAnywhere
- Go to [https://www.pythonanywhere.com](https://www.pythonanywhere.com)
- Django-specific hosting
- Free tier available

## 📊 Monitoring Your Deployment

1. **Vercel Dashboard:** Monitor builds, deployments, and analytics
2. **Function Logs:** Check for errors and performance
3. **Analytics:** View visitor data and performance metrics

## 🔄 Continuous Deployment

Every push to your `main` branch will trigger automatic deployment:

```bash
# Make changes
git add .
git commit -m "Update feature"
git push origin main
```

Vercel will automatically build and deploy within minutes.

## 📞 Support

- **Vercel Docs:** [https://vercel.com/docs](https://vercel.com/docs)
- **Django Docs:** [https://docs.djangoproject.com](https://docs.djangoproject.com)
- **Repository:** [https://github.com/engrzani/referendom_app](https://github.com/engrzani/referendom_app)

---

## ✨ Quick Deploy Button (Optional)

Add this to your README.md for one-click deployment:

```markdown
[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/engrzani/referendom_app)
```

---

**🎉 Congratulations!** Your MSLR system is now live on Vercel!

Access it at: `https://your-project-name.vercel.app`
