from fastapi import FastAPI, APIRouter, Depends, UploadFile, File 
import os
from helpers.config import get_settings, Settings
from controllers import DataController , ProjectController
import aiofiles
from models import ResponseSignals
import logging

logger = logging.getLogger('uvicorn.error')


data_router = APIRouter(
    prefix="/api/v1/data",
    tags=["api_v1","data"],
)

@data_router.post("/upload/{project_id}")
async def upload_data(project_id: str, file: UploadFile = File(...),
                         app_settings: Settings = Depends(get_settings)):
    data_controller = DataController()
    is_valid = data_controller.upload_data(project_id=project_id, file=file)

    project_dir_path = ProjectController().get_project_path(project_id=project_id)

    file_path = data_controller.generate_unique_filename(
        orig_filename=file.filename,
        project_id=project_id
        )

    try:
        async with aiofiles.open(file_path,"wb") as f:
            while chunk := await file.read(app_settings.FILE_DEFAULT_CHUNK_SIZE):
                await f.write(chunk)
    except Exception as e:

        logger.error(f"Error while uploading file => {e}")

        return ResponseSignals.FILE_UPLOADED_FAILED.value

    return ResponseSignals.FILE_UPLOADED_SUCCESSFULLY.value
    return is_valid
