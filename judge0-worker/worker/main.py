import os
import time
import json
import requests
import subprocess
import tempfile

def execute_code(source_code, language_id):
    """Execute code and return stdout, stderr, and exit code"""
    # Map language IDs to file extensions
    lang_ext_map = {
        3: ('python', '.py'),
        4: ('java', '.java'),
        5: ('g++', '.cpp'),
        6: ('node', '.js')
    }
    
    if language_id not in lang_ext_map:
        return "", f"Unsupported language ID: {language_id}", 1
    
    interpreter, extension = lang_ext_map[language_id]
    
    # Create a temporary file
    with tempfile.NamedTemporaryFile(mode='w', suffix=extension, delete=False) as f:
        f.write(source_code)
        temp_file_path = f.name
    
    try:
        # Execute based on language
        if language_id == 3:  # Python
            result = subprocess.run(['python3', temp_file_path], 
                                  capture_output=True, text=True, timeout=30)
        elif language_id == 6:  # JavaScript (Node.js)
            result = subprocess.run(['node', temp_file_path], 
                                  capture_output=True, text=True, timeout=30)
        elif language_id == 5:  # C++
            # Compile first
            compile_result = subprocess.run([interpreter, temp_file_path, '-o', temp_file_path + '.out'], 
                                          capture_output=True, text=True)
            if compile_result.returncode != 0:
                return "", compile_result.stderr, compile_result.returncode
            
            # Execute compiled program
            result = subprocess.run([temp_file_path + '.out'], 
                                  capture_output=True, text=True, timeout=30)
        elif language_id == 4:  # Java
            # For simplicity, we'll assume the class name is "Main"
            source_code = source_code.replace('public class ', 'public class Main')
            with open(temp_file_path, 'w') as f:
                f.write(source_code)
                
            # Compile
            compile_result = subprocess.run(['javac', temp_file_path], 
                                          capture_output=True, text=True)
            if compile_result.returncode != 0:
                return "", compile_result.stderr, compile_result.returncode
            
            # Execute
            result = subprocess.run(['java', '-cp', os.path.dirname(temp_file_path), 'Main'], 
                                  capture_output=True, text=True, timeout=30)
        
        return result.stdout, result.stderr, result.returncode
    except subprocess.TimeoutExpired:
        return "", "Execution timed out", 124
    except Exception as e:
        return "", str(e), 1
    finally:
        # Clean up temporary files
        try:
            os.unlink(temp_file_path)
            if language_id == 5:  # C++ compiled output
                os.unlink(temp_file_path + '.out')
            if language_id == 4:  # Java compiled class file
                class_file = temp_file_path.replace('.java', '.class')
                if os.path.exists(class_file):
                    os.unlink(class_file)
        except:
            pass

def process_task(task):
    """Process a single task"""
    print(f"Processing task: {task['id']}")
    
    # Update the task status to "processing"
    api_url = os.getenv('API_URL')
    requests.patch(f"{api_url}/status/{task['id']}", json={"status": "processing"})
    
    # Execute the code
    stdout, stderr, exit_code = execute_code(task['source_code'], task['language_id'])
    
    # Update the task status to "completed" with output
    update_data = {
        "status": "completed",
        "stdout": stdout,
        "stderr": stderr,
        "exit_code": exit_code
    }
    requests.patch(f"{api_url}/status/{task['id']}", json=update_data)

def main():
    """Main worker loop"""
    api_url = os.getenv('API_URL')
    while True:
        try:
            # Poll for tasks from the queue
            response = requests.get(f"{api_url}/tasks", timeout=10)
            if response.status_code == 200:
                tasks = response.json()
                for task in tasks:
                    process_task(task)
            else:
                print(f"Failed to fetch tasks (HTTP {response.status_code}), retrying in 5 seconds...")
        except requests.exceptions.RequestException as e:
            print(f"Network error when fetching tasks: {e}, retrying in 5 seconds...")
        except Exception as e:
            print(f"Unexpected error: {e}, retrying in 5 seconds...")
        
        time.sleep(5)

if __name__ == "__main__":
    main()
