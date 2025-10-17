import os

def get_files_info(working_directory, directory="."):
    abs_working_dir = os.path.abspath(working_directory)
    target_dir = os.path.abspath(os.path.join(working_directory, directory))
    if not target_dir.startswith(abs_working_dir):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    try:
        contents = []
        for filename in os.listdir(target_dir):
            filepath = os.path.abspath(os.path.join(target_dir, filename))
            size = 0
            size = os.path.getsize(filepath)
            #size = __get_file_size(filename, os.path.abspath(target_dir))
            contents.append(f"- {filename}: file_size={size} bytes, is_dir={os.path.isdir(filepath)}")
        
        return "\n".join(contents)
    except Exception as e:
        return f"Error listing files: {e}"

#def __get_file_size(filename, fullpath):
#    size = 0
#    new_path = os.path.join(fullpath,filename)
#    if os.path.isfile(new_path):
#        return os.path.getsize(new_path)
#    for filename in os.listdir(new_path):
#        size += __get_file_size(filename, new_path)
#    return size
