# ============================================================
# 单词测验小工具
# 功能：随机抽考四级单词，统计正确率，并把错词保存到 wrong_words.txt
# ============================================================

# ---------- 1. 导入模块 ----------
import random  # 导入 random 模块，用于随机打乱单词顺序
import os      # 导入 os 模块，用于判断错词文件是否存在
import csv     # 导入 csv 模块，用于读取 words.csv 单词表

# ---------- 2. 读词库（CSV 进 list） ----------
# words.csv 的第一行是表头 english,chinese，后面每行是一个单词
# 读进来后放进 cet4_words 列表，列表里的每个元素是一本字典：english 存英文，chinese 存中文释义
cet4_words = []  # 先创建空列表，用来装从 CSV 读出来的单词
with open("words.csv", "r", encoding="utf-8", newline="") as f:  # 打开词库文件；newline="" 可避免 Windows 下多读空行
    reader = csv.DictReader(f)  # 按表头读取，每行会自动变成 {"english": ..., "chinese": ...} 这样的字典
    for row in reader:  # 一行一行遍历 CSV 里的单词
        cet4_words.append({"english": row["english"], "chinese": row["chinese"]})  # 把这一行加入单词列表

# ---------- 3. 初始化变量 ----------
wrong_book = []  # 本次答题的错词列表，保证同一次测试中不重复记录
history = {}     # 历史错词本：键是英文单词，保证每个单词在文件中只出现一次
total = 0        # 本次测试的总题数
right = 0        # 本次答对的题数

# ---------- 4. 读取历史错词本（按英文去重） ----------
# 如果文件存在，就逐行读取并显示；同一个英文单词只保留一条记录
if os.path.exists("wrong_words.txt"):
    print("\n历史错词本：")
    with open("wrong_words.txt", "r", encoding="utf-8") as f:  # 以只读方式打开文件，使用 utf-8 编码
        for line in f:  # 逐行读取文件内容
            line = line.strip()  # 去掉行首尾的空白字符和换行符
            if not line:  # 跳过空行
                continue
            english = line.split("-", 1)[0].strip()  # 取第一个 "-" 前面的英文作为唯一标识
            history[english] = line  # 存进字典：同一个英文只保留最后一条，自动去重
            print(f"- {line}")

# ---------- 5. 打乱顺序并出题判分 ----------
random.shuffle(cet4_words)  # 随机打乱单词顺序，使每次出题顺序不同

for i in range(len(cet4_words)):  # 依次遍历单词库中的每个单词
    word = cet4_words[i]  # 取出当前这道题的单词字典
    print(f"\n第{i+1}题：{word['chinese']}")  # 换行后显示题号和中文释义
    total += 1  # 总题数加 1
    answer = input("请输入英文：").strip().lower()  # 读取输入，去掉首尾空白并转为小写
    if answer == word["english"].lower().strip():  # 与正确答案比较（忽略大小写和首尾空格）
        print("回答正确")
        right += 1  # 答对题数加 1
    else:
        print(f"回答错误,正确答案是：{word['english']}")  # 显示正确答案
        if word not in wrong_book:  # 同一次测试中同一个单词只记录一次
            wrong_book.append(word)  # 把错词加入本次错题本

# ---------- 6. 输出本次成绩和错题 ----------
print(f"\n总题数：{total},正确数：{right},正确率：{right/total:.2%}")  # 输出总题数、正确数和正确率
print("本次错题本：")
for word in wrong_book:
    print(f"- {word['english']}:{word['chinese']}")  # 逐条打印本次答错的单词

# ---------- 7. 合并错词并保存 ----------
# 把本次错词合并进历史错词本；如果该单词已在历史记录里，就直接覆盖，不会重复
for w in wrong_book:
    history[w["english"]] = f"{w['english']}-{w['chinese']}"

# 用 "w" 模式整体重写文件，保证文件中每个单词只出现一次
with open("wrong_words.txt", "w", encoding="utf-8") as f:
    for line in history.values():  # 遍历去重后的历史错词
        f.write(line + "\n")  # 每个单词写一行，末尾加换行符

# ---------- 8. 结束提示 ----------
print("错题本已保存到wrong_words.txt")
