from controllers.BaseController import BaseController
from fastapi import UploadFile
from fastapi import HTTPException
from models import ResponseSignals
from.ProjectController import ProjectController
import re
import os

class DataController(BaseController):
    def __init__(self):
        super().__init__()

    def upload_data(self, project_id: str, file: UploadFile):
        if file.content_type not in self.app_settings.FILE_ALLOWED_TYPES:
            raise HTTPException(status_code=400, detail=ResponseSignals.FILE_TYPE_NOT_SUPPORTED.value)
        if file.size > self.app_settings.FILE_MAX_SIZE:
            raise HTTPException(status_code=400, detail=ResponseSignals.FILE_TOO_LARGE.value)
        return {"message": ResponseSignals.FILE_UPLOADED_SUCCESSFULLY.value} 

    def generate_unique_filename(self ,orig_filename: str, project_id: str):

        random_key = self.generate_random_strings()
        project_path = ProjectController().get_project_path(project_id=project_id)

        cleaned_file_name = self.get_clean_filename(orig_filename=orig_filename )

        new_file_path = os.path.join(
            project_path, random_key + "_" + cleaned_file_name
        )

        while os.path.exists(new_file_path):
            random_key = self.generate_random_strings()
            new_file_path = os.path.join(
                project_path, random_key + "_" + cleaned_file_name
            )
        return new_file_path

    def get_clean_filename(self, orig_filename: str):

        cleaned_file_name = re.sub(r'[^\w.]', '', orig_filename.strip())
        cleaned_file_name = cleaned_file_name.replace(" ", "_")

        return cleaned_file_name
