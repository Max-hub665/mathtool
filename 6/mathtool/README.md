# mathtool

Запускайте приложение из папки с файлом `mathtool.py`.
Чтобы увидеть доступные команды, введите `py mathtool.py --help`.
Примеры запуска и результаты приведены в `tests.txt`.

## Лабораторная № 5

```powershell
py mathtool.py select -k 4 -i selection.txt --seed 1
py mathtool.py shuffle -i selection.txt --seed 1 -o shuffled.txt
py -m unittest discover -s tests -v
```
