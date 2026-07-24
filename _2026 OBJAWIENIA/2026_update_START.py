# -*- coding: utf-8 -*-
"""
Created on Sat Mar  4 13:38:02 2023

@author: lucas
"""

import pandas as pd


dataset = pd.read_csv("all_apparitions_2026.csv")

month_string = "XXX"






# argentina_XXX_YYY = dict()


# argentina_XXX_YYY["source"] = "Argentina"
# argentina_XXX_YYY["year"] = 2026
# argentina_XXX_YYY["month"] = XXX
# argentina_XXX_YYY["day"] = YYY
# argentina_XXX_YYY["month_string"] = month_string
# argentina_XXX_YYY["author"] = zxc
# argentina_XXX_YYY["text_es"] = ""
# argentina_XXX_YYY["text_en"] = ""
# argentina_XXX_YYY["text_de"] = ""
# argentina_XXX_YYY["text_it"] = ""
# argentina_XXX_YYY["text_fr"] = ""
# argentina_XXX_YYY["text_pt"] = ""
# argentina_XXX_YYY["text_zh"] = ""
# argentina_XXX_YYY["text_pl"] = ""

# argentina_XXX_YYY = [argentina_XXX_YYY]

# dataset_XXX_YYY = pd.DataFrame(argentina_XXX_YYY)

# dataset = pd.concat([dataset, dataset_XXX_YYY])

#####################################################################################

# trevignano_XXX_YYY = dict()


# trevignano_XXX_YYY["source"] = "Trevignano Romano"
# trevignano_XXX_YYY["year"] = 2026
# trevignano_XXX_YYY["month"] = XXX
# trevignano_XXX_YYY["day"] = YYY
# trevignano_XXX_YYY["month_string"] = month_string
# trevignano_XXX_YYY["author"] = zxc
# trevignano_XXX_YYY["text_it"] = ""
# trevignano_XXX_YYY["text_en"] = ""
# trevignano_XXX_YYY["text_de"] = ""
# trevignano_XXX_YYY["text_es"] = ""
# trevignano_XXX_YYY["text_fr"] = ""
# trevignano_XXX_YYY["text_pt"] = ""
# trevignano_XXX_YYY["text_zh"] = ""
# trevignano_XXX_YYY["text_pl"] = ""


# trevignano_XXX_YYY = [trevignano_XXX_YYY]

# dataset_XXX_YYY = pd.DataFrame(trevignano_XXX_YYY)

# dataset = pd.concat([dataset, dataset_XXX_YYY])

dataset = dataset.sort_values(["year", "month", "day"])
dataset = dataset.drop_duplicates(subset='text_it')

dataset.to_csv("all_apparitions_2026.csv", index=False)
dataset.to_json("apparitions_2026.js", orient="records")
