from fastapi import FastAPI
from typing import List
from Tea import Tea

app = FastAPI()

teas: List[Tea] = []

@app.get("/")
def read_root():
	return {"message": "Welcome to Tea House"}

@app.get("/teas")
def get_teas():
	return teas

@app.post("/teas")
def add_tea(tea: Tea):
	teas.append(tea)
	return tea

@app.put("/teas/{tea_id}")
def update_tea(tea_id: int, updated_tea: Tea):
	for index, tea in enumerate(teas):
		if tea.id == tea_id:
			teas[index] = updated_tea
			return updated_tea
	return {"error" : "Tea not found"}

@app.delete("/teas/{tea_id}")
def delete_tea(tea_id : int):
	for index, tea in enumerate(teas):
		if tea.id == tea.id:
			deleted = teas.pop(index)
			return deleted
	return {"error" : "Tea not found"}



