import os
def get_files_info(working_directory, directory="."):
   def func(working_directory, directory="."):
      working_dir_abs = os.path.abspath(working_directory)
      targetabspath = os.path.join(working_dir_abs, directory)

      target_dir = os.path.normpath(targetabspath)
      #test vars   
      valid_type = os.path.isdir(target_dir)
      valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

      if valid_target_dir == False:
         return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

      if valid_type == False:
         return f'Error: "{directory}" is not a directory'

      contents = os.listdir(target_dir)

      filedata=[]
      for file in contents:
         name = file
         path = os.path.join(target_dir,file)
         size = os.path.getsize(path)
         isdir = os.path.isdir(path)
         filedata.append({"name":name,"size":size,"isdir":isdir})

      report=""
      for i in filedata:
         string =f"- {i['name']}: file_size={i['size']} bytes, is_dir={i['isdir']}\n"
         report+=string

      return report[:-1] #remove last newline

   try:
      return func(working_directory, directory)
   except Exception as e:
      return f"Error: {str(e)}"