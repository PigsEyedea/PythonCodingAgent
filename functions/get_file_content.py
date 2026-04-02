import os
def get_file_content(working_directory, file_path):
    def func(working_directory, file_path):
        working_dir_abs = os.path.abspath(working_directory)
        targetabspath = os.path.join(working_dir_abs, file_path)

        target_file = os.path.normpath(targetabspath)
        #test vars   
        valid_type = os.path.isfile(target_file)
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

        if valid_target_file == False:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if valid_type == False:
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        MAX_CHARS = 10000

        with open(target_file, 'r', encoding='utf-8') as f:
            content = f.read(MAX_CHARS)
        
        return content
    try:
        return func(working_directory, file_path)
    except Exception as e:
        return f"Error: {str(e)}"