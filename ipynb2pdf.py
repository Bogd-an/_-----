#!/usr/bin/env python3
"""
Простий конвертер без виконання коду
"""

import os
import subprocess
import sys

def should_convert(ipynb_path, pdf_path, threshold_minutes=1):
    """
    Перевіряє, чи потрібно конвертувати файл
    
    :param ipynb_path: шлях до .ipynb файлу
    :param pdf_path: шлях до відповідного .pdf файлу
    :param threshold_minutes: поріг у хвилинах
    :return: True якщо потрібно конвертувати
    """
    if not os.path.exists(ipynb_path):
        return False
    
    # Якщо PDF не існує - точно потрібно конвертувати
    if not os.path.exists(pdf_path):
        return True
    
    try:
        # Отримуємо час останньої модифікації
        ipynb_mtime = os.path.getmtime(ipynb_path)
        pdf_mtime = os.path.getmtime(pdf_path)
        
        # Поріг у секундах
        threshold_seconds = threshold_minutes * 60
        
        # Якщо ipynb новіший більше ніж на поріг
        return (ipynb_mtime - pdf_mtime) > threshold_seconds
        
    except Exception as e:
        print(f"  ⚠ Помилка перевірки часу: {e}")
        return True  # На всяк випадок конвертуємо

def convert_all_ipynb_to_pdf_no_execute():
    """Конвертує всі .ipynb файли без виконання коду"""
    
    # Знаходимо всі .ipynb файли
    ipynb_files = []
    for root, dirs, files in os.walk('.'):
        for file in files:
            if file.endswith('.ipynb'):
                ipynb_files.append(os.path.join(root, file))
    
    print(f"Знайдено {len(ipynb_files)} файлів .ipynb ")
    
    for ipynb in ipynb_files:
        print(ipynb)
        pdf_path = os.path.splitext(ipynb)[0] + '.pdf'
        needConvert = should_convert(ipynb, pdf_path, 1)
        
        if not needConvert: continue

        print(f" конвертую", end=' ')
        
        # Проста команда без --execute
        cmd = [
            'jupyter', 'nbconvert',
            '--to', 'webpdf',  # Змінено з 'pdf'
            # '--no-input',  # ПРИХОВУЄ КОД! ВИДАЛИТИ для показу коду
            '--no-prompt',
            '--allow-chromium-download',  # Додано для webpdf
            ipynb
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
            if result.returncode == 0:
                print(f"  ✓ Успішно через webpdf")
        except Exception as e:
            print(f"  ✗ Виняток: {e}")
    
    print("\nГотово!")

if __name__ == "__main__":
    convert_all_ipynb_to_pdf_no_execute()
