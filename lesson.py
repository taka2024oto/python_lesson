#改行　()で囲む　/を入れてから改行する
#改行を表す　\n
# x=文字列.replace("置換前の文字列","置換後の文字列")
# x=文字列.strip() 文字列の先頭と末尾の空白と改行を取り除く
#大文字に変換する　x = "文字列".upper()
#小文字に変換する　x = "文字列".lower()
#変数の埋め込み　print(f"{avg_scores}点")

#リスト x = [20,12,40]
#リストの最大値 y = max(x)
#リストの最小値 z = min(x)
#リストの合計 a = sum(x)
#リストの並び替えて新しいリストを返す　b = sorted(x)　
#リストの降順並び替えて新しいリストを返す　c = sorted(x , reverse=True)
#リストを昇順に並び替え  x.sort()　リスト自体を並び替える
#リストを逆順に並び替え　x.revers()　リスト自体を並び替える
#リストに要素を追加する　x.append(追加する要素)
#リストから要素を削除する　x.remove(削除するリスト)
#空のリストを作る　x=[]
scores = [82,74,60,92,70]
#リストの平均を出す　avg_scores =sum(scores)/len(scores)
#リストの切り出し　リストor文字列[開始：終了]0～　or ～-1
#指定文字で区切ってリストにする　x = "対象文字列".split("区切り文字")
#指定文字でリストを結合する　x = "文字列".join(リスト)
#指定したインデックス要素を取り出しその要素をリストから削除する　x = リスト.pop(インデックス) xに該当の要素が代入されている
#

#辞書
scores_2 = {"数学":82,
            "国語":74,
            "英語":60,
            "理科":92,
            "社会":70}
#辞書要素の値の抽出１　science = scores_2["理科"]
#辞書要素の値の抽出２　science_2 = scores_2.get("理科")
#辞書要素の追加　scores_2["P.G"] = 82
#辞書の値の変更　scores_2["国語"]=80
#辞書の要素数を調べる　a = len(scores_2)
#辞書のkeyの値だけを取り出す&dict_values型からlist型へ変換　b = list(scores_2.keys())
#辞書のvalueの値だけを取り出しリスト型に変換する　c = list(scores_2.values())
#辞書のvalueの値だけを取り出し合計する（リスト型に変換しなければsumで合計できる）c2 = sum(scores_2.values())
#空の辞書を作る１　d = {}
#空の辞書を作る２　e =dict()

#集合　numbers ={1,2,3,4,5}
#集合の要素の追加　numbers.add(6)
#集合の要素の削除　numbers.remove(1)
#リストを集合に変換する　ⅹ= set(numbers)　重複要素があれば削除される
#集合をリストに変換する　ⅹ= list(numbers)
#積集合　集合　& 集合
#差集合　集合１　- 集合２（集合１にしかない要素が抽出される）
#和集合　集合　|　集合
#空の集合を作る　x=set()

#タプル　x=(10,12)
#タプル要素の取り出し　x[0]


# 変数　in 　リスト(集合・タプル・文字列）　変数がリストに含まれていたらTrue 含まれていなければFalse
# 変数　not in リスト（集合・タプル・文字列）変数がリストに含まれていなければTure
# "文字列".startswith("先頭の文字列")　先頭の文字列で始まればTrue
# "文字列".endswith("末尾の文字列")　末尾の文字列で終わればTrue
# for 変数　in　リスト:（集合・タプル）

# for 変数１(key),変数２(value) in 辞書.items():   「.items()」は重要
# fruits = {"apple":130,"banana":350,"lemon":100}
# for name,price in fruits.items():
#     print(f"{name}:{price}円")

#for x in range(5): 0～４までの整数を順番に出力
#for x in range(1,6):1~5を出力
#for x in range(-10,-6):-10,-9,-8,-7と出力

#breakの使い方、インデントの位置に注意
#if chara=="-": 
#   break
#print(chara)

#continueの使い方（ng_numberを飛ばす）
#for number in range(1,21):
#    if number in ng_numbers:
#       continue
#    print(number)

#モジュール
# from　ファイル名　import モジュール名

# from datetime import datetime（今の日時を取得）
# t = datetime.today()

#datetimeモジュールのdateクラスを使う
#from datetime import date（今の日付を取得）
#　x　=　date.today()

#import math（mathモジュール）
#circle_area = 半径　**2(二乗) *math.pi

#import os（環境変数を取得）
#x = os.getenv("HOMEPATH")
#osのgetenv関数は引数に環境変数の名前を渡して呼び出すとその環境変数の値を取得できる

# from pathlib import Path (pathlibモジュール)
# current_dir = Path.cwd()　（Pathクラスのcwdメソッドを使う）
#　作業しているファイルが置いてあるフォルダのパスを取得

# import time(timeモジュール)
# for i in range(1,4):
#   print(i)
#   time.sleep(1)　
# sleep関数は引数に入れた秒数だけ処理を中断する

#外部ライブラリ（グラフ）
# import matplotlib.pyplot as plt
# label = ["A","B","C","D"]
# num = [20,17,25,9]
# plt.bar(label,num)
# plt.savefig('./bar.png') 出力先の指定

#外部ライブラリart
# from art import text2art
# result = text2art("変換したいテキスト ")
# print(result)

# 外部ライブラリqrcode
# import qrcode
# img = qrcode.make("URL")
# img.save("保存するファイル名.png")


# with文 open(他ファイルの操作)
# doc.txtに文字列を書き込む
# with open("ファイルパス","w")as f:
#   f.write("書き込む内容")
#
#open関数で開く
#モード"w"(ファイルが存在しない場合は新規作成。存在する場合は上書き)
#モード"a"（ファイルが存在しない場合は新規作成。存在する場合は末尾に追記）
#as f と書いてファイルオブジェクトをfに代入
#withブロックを抜けると自動的にファイルが閉じられる
#ファイルオブジェクトのwriteメソッドでファイル書き込み

#他ファイルを読み込む
# wiht open("ファイルパス","r")as f:
#   text = f.read()
#モード"r"（ファイルが存在する場合に読み込む。ファイルが存在しない場合はエラー）
#ファイルオブジェクトのreadメソッドで読み込む
#
#with open("ファイルパス","r")as f :
#   lines = f.readlines()
#ファイルオブジェクトのreadlineメソッドはファイルの中身の１行ずつが要素となるリストを取得

#例外の発生
#try:
#   例外が発生する可能性があるコード
#except 例外の種類:
#   例外が発生した時の処理
#例外が発生する可能性のあるコードをtryのブロックで囲む
#例外が発生した場合に実行する処理をexceptのブロックに書く
#exceptの後ろには例外の種類を指定。例外ごとに複数exceptを設#定できる。
#except(例外の種類１,例外の種類２):
#と表記すると複数の例外に対して同じ処理を行う