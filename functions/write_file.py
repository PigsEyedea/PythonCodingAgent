import os 
def write_file(working_directory, file_path, content):
    def func(working_directory, file_path, content):
        working_dir_abs = os.path.abspath(working_directory)
        target_abs = os.path.join(working_dir_abs, file_path)

        target_norm = os.path.normpath(target_abs)
        #test vars   
        in_working_dir = os.path.commonpath([working_dir_abs, target_norm]) == working_dir_abs
        isdir = os.path.isdir(target_norm)

        if in_working_dir == False:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if isdir:
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(target_norm), exist_ok=True)

        with open(target_norm, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    try:
        return func(working_directory, file_path, content)
    except Exception as e:
        return f"Error: {str(e)}"