import os
import subprocess

def run_python_file(working_directory, file_path, args=None):
    def func(working_directory, file_path, args=None):
        working_dir_abs = os.path.abspath(working_directory)
        target_abs = os.path.join(working_dir_abs, file_path)

        target_file = os.path.normpath(target_abs)
        #test vars   
        valid_type = os.path.isfile(target_file)
        in_working_dir = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        is_python = target_file.endswith('.py')

        #run checks
        if in_working_dir == False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if valid_type == False:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if is_python == False:
                    return f'Error: "{file_path}" is not a Python file'

        command = ["python",  target_file]

        
        if args:
            command.extend(args)

        try:
            result = subprocess.run(command, capture_output=True, text=True, cwd=working_dir_abs, timeout=30)
            output = result.stdout
            error = result.stderr
            outstring=""
            if result.returncode != 0:
                outstring += f"Process exited with code {result.returncode}"

            if output == "" and error == "":
                    outstring += "No output produced"
            else:
                if output:
                    outstring += f"STDOUT:{output}"
                if error:
                    outstring += f"STDERR:{error}"


            return outstring
        except Exception as e:
            return f"Error: executing Python file: {e}"
    try:
        return func(working_directory, file_path, args)
    except Exception as e:
        return f"Error: executing Python file: {e}"
