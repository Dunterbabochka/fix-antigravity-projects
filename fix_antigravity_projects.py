import os
import glob
import json

def convert_to_uri(path: str) -> str:
    # Если путь уже в формате URI, ничего не делаем
    if path.startswith('file:///'):
        return path
    
    # Заменяем обратные слэши на прямые
    normalized = path.replace('\\', '/')
    
    # Кодируем двоеточие диска (например, D: -> d%3A)
    if len(normalized) > 1 and normalized[1] == ':':
        drive = normalized[0].lower()
        rest = normalized[2:]
        normalized = f"{drive}%3A{rest}"
        
    return f"file:///{normalized}"

def main():
    # Путь к папке проектов Antigravity
    projects_dir = os.path.expanduser('~/.gemini/config/projects')
    
    if not os.path.exists(projects_dir):
        print(f"Папка проектов не найдена: {projects_dir}")
        return

    json_files = glob.glob(os.path.join(projects_dir, '*.json'))
    print(f"Найдено файлов конфигурации: {len(json_files)}")

    for filepath in json_files:
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
                
            modified = False
            resources = data.get('projectResources', {}).get('resources', [])
            
            for resource in resources:
                # Проверяем обычную папку
                if 'folderUri' in resource:
                    old_val = resource['folderUri']
                    new_val = convert_to_uri(old_val)
                    if old_val != new_val:
                        resource['folderUri'] = new_val
                        modified = True
                
                # Проверяем Git-репозиторий
                elif 'gitFolder' in resource and 'folderUri' in resource['gitFolder']:
                    old_val = resource['gitFolder']['folderUri']
                    new_val = convert_to_uri(old_val)
                    if old_val != new_val:
                        resource['gitFolder']['folderUri'] = new_val
                        modified = True
            
            # Также исправляем имя проекта, если в нём был записан путь
            if 'name' in data:
                old_name = data['name']
                if (':' in old_name or '\\' in old_name) and not old_name.startswith('file:///'):
                    data['name'] = convert_to_uri(old_name)
                    modified = True
                    
            if modified:
                with open(filepath, 'w', encoding='utf-8') as f:
                    json.dump(data, f, indent=2, ensure_ascii=False)
                print(f"Исправлен проект: {os.path.basename(filepath)} ({data.get('name', '')})")
                
        except Exception as e:
            print(f"Ошибка при обработке {os.path.basename(filepath)}: {e}")

    print("\nГотово! Пожалуйста, полностью перезапустите Antigravity.")

if __name__ == '__main__':
    main()