# -*- coding: utf-8 -*-
"""
Created on Tue Jul  8 23:26:38 2025

@author: Seba
"""

import pandas as pd
import random
import random
from collections import defaultdict
# Lista de variables y sus posibles valores
variables_con_pesos = {
    "patrol_Angulo": {
        "lateral": 0.5,
        "frontal": 0.2,
        "trasero": 0.15,
        "superior": 0.1,
        "abajo": 0.05
    },
    "patrol_Distancia": {
        "media": 0.6,
        "cerca": 0.3,
        "lejos": 0.1
    },
    "patrol_cantidad_dano": {
        "rotor": 0.25,
        "cola": 0.25,
        "ambas" : 0.25,
        "nada" : 0.25
    },
    "chat_visible" : {
        "si" : 0.3,
        "no" : 0.7
        },
    "hud_visible" : {
        "si" : 0.8,
        "no" : 0.2
        
        },
    
    "patrol_impactado" : {
        "si" : 0.5,
        "no" : 0.5
        },
    "patrol_obstruido": {
        "no": 0.8,
        "si": 0.2
    },
    "bioma": {
        "Templado": 0.4,
        "Desierto": 0.25,
        "Nieve": 0.15,
        "Oceano": 0.1,
        "Jungla": 0.1
    },
    "jugador_posicion_en_bioma" : 
        {
        "1" : 0.2,
         "2" : 0.2,
         "3" : 0.2,
         "4" : 0.2,
         "5" : 0.2
        },
        
        
        
    "patrol_posicion_pantalla": {
        "Centro": 0.6,
        "Lateral": 0.3,
        "Esquina": 0.1
    },
    "patrol_inclinado": {
        "no": 0.9,
        "si": 0.1
    },
    "jugador_estado_arma": {
        "disparando": 0.8,
        "nada" : 0.1,
        "recargando": 0.1
    },
    "patrol_estado_arma": {
        "cohetes": 0.1,
        "disparando": 0.8,
        "nada" : 1
    },
    "jugador_en_fuego": {
        "no": 0.9,
        "si": 0.1
    },
    "jugador_danado": {
        "si": 0.95,
        "no": 0.05
    },
    "jugador_altura_posicion": {
        "suelo": 0.5,
        "altura": 0.5
    },
    "patrol_en_pantalla": {
        "1": 0.9,
        "2": 0.1
    },
    "jugador_mira_usada": {
        "Normal": 0.9,
        "Holo": 0.1
    },
    "jugador_cubierto_en_edificacion": {
        "no": 0.85,
        "si": 0.15
    }, 
    "jugador_arma_usada" : {
        "m2" : 0.4,
        "ak"  : 0.2,
        "lr" : 0.2,
        "nada" : 0.2
        
    }
}


# Parámetros
def elegir_con_pesos(dic):
    keys = list(dic.keys())
    valores = list(dic.values())
    return random.choices(keys, weights=valores, k=1)[0]

# Generar combinaciones
combinaciones = []
n_total = 200  # puedes ajustarlo
for _ in range(n_total):
    muestra = {v: elegir_con_pesos(variables_con_pesos[v]) for v in variables_con_pesos}
    combinaciones.append(muestra)
    
df = pd.DataFrame(combinaciones)
df.to_csv("dataset_variado.csv", index=False)
