from enum import Enum

class ResponseSignals(Enum):

    FILE_VALIDATION_SUCCESSFULLY = "File validation successfully"
    FILE_VALIDATION_FAILED = "File validation failed"
    FILE_TYPE_NOT_SUPPORTED = "File type not supported"
    FILE_TOO_LARGE = "File too large"
    FILE_UPLOADED_SUCCESSFULLY = "File uploaded successfully"
    FILE_UPLOADED_FAILED = "File uploaded failed"
    FILE_DELETED_SUCCESSFULLY = "File deleted successfully"
    FILE_DELETED_FAILED = "File deleted failed"
    FILE_NOT_FOUND = "File not found"
    FILE_NOT_READABLE = "File not readable"
