from fastapi import FastAPI
app=FastAPI(title='Push2Repo')
@app.get('/api/health')
def h(): return {'status':'ok','node':'Push2Repo'}
