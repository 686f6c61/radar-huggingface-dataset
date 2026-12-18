# summerAIO/Engramer

## Resumen

Engramer es un artefacto de inferencia publicado por el usuario summerAIO que implementa una "compuerta engram dispersa" (sparse engram gate) para el modelo base `sabicap/sabi-noema-1.5`. No se trata de un modelo de lenguaje completo, sino de un conjunto de pesos auxiliares en formato COO (coordinate format) que actuan como moduladores de activacion sobre cuatro capas concretas del modelo base (capas 40, 44, 48 y 52), sin modificar los pesos originales del transformer.

El componente se obtiene mediante regresion logistica con regularizacion L1, entrenada en streaming sobre los datasets `HuggingFaceFW/fineweb-edu` (como dominio positivo) y `HuggingFaceFW/fineweb` (como dominio negativo). El objetivo declarado es aprender una direccion de "steering" que permita enrutar y modular la generacion del modelo base hacia contenido de mayor calidad educativa, con un coste computacional minimo (el fichero principal pesa 400,4 KB).

La relevancia practica es limitada pero conceptualmente interesante: demuestra un patron de "steering ligero" que no requiere reentrenar el modelo base, con un incremento reportado de precision en QA del 66,7 % al 83,3 % en el benchmark interno del autor. El repo ocupa 0,0 GB y no tiene descargas ni likes registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo completo; compuertas sparse en formato COO sobre las capas 40, 44, 48 y 52 de `sabicap/sabi-noema-1.5` |
| Parametros totales | No disponible (el artefacto pesa 400,4 KB en el fichero de 4 capas y 200,8 KB en la version podada de 2 capas) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | No disponible para el artefacto; el benchmark reporta inferencia en 4-bit NF4 del modelo base |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros `.pt` (PyTorch) en formato COO: `engram_fineweb_sparse.pt` y `engram_fineweb_L40_L52.pt` |

## Arquitectura y entrenamiento

El artefacto no es un transformer en si mismo, sino un conjunto de compuertas sparse obtenidas mediante regresion logistica con regularizacion L1. La representacion en formato COO implica que solo se almacenan las entradas no nulas de la matriz de pesos, lo que explica el tamano reducido (400,4 KB para 4 capas, 200,8 KB para las 2 capas podadas). Se aplican sobre las capas 40, 44, 48 y 52 del modelo base `sabicap/sabi-noema-1.5`, y la version "pruned" retiene solo las capas 40 y 52, que el autor identifica como las optimas segun el benchmark interno.

El entrenamiento se realiza en streaming sobre `HuggingFaceFW/fineweb-edu` frente a `HuggingFaceFW/fineweb`, lo que configura un problema de clasificacion binaria de dominio: la compuerta aprende a distinguir activaciones asociadas a texto educativo de las asociadas a texto general. No se modifica ningun peso del modelo base. La inferencia se aplica como steering con un coeficiente `alpha` (los valores probados son 0,15 y 0,25).

## Capacidades

- Modulacion de activaciones del modelo base `sabicap/sabi-noema-1.5` en las capas 40, 44, 48 y 52 mediante compuertas sparse.
- Enrutamiento de dominio con AUROC reportado de 1,0 y precision del 100 % con umbral 0,555 en el benchmark interno del autor.
- Steering de generacion hacia contenido de dominio "educativo" (fineweb-edu) con un incremento de precision en QA del 66,7 % al 83,3 % segun el autor.
- No incorpora generacion de texto, codigo, vision ni tool calling por si mismo: esas capacidades dependen exclusivamente del modelo base.
- No se documentan capacidades multilingues, modo de razonamiento ni soporte de agentes.
- Script de inferencia incluido (`inference.py`) con descarga automatica desde Hugging Face y aplicacion del steering.

## Casos de uso

- Filtrado de dominio en pipelines de generacion: usar la compuerta como clasificador de activaciones para decidir si una respuesta del modelo base pertenece a un registro educativo, con umbral 0,555 y AUROC 1,0 reportado por el autor.
- Steering ligero en produccion: aplicar el fichero podado `engram_fineweb_L40_L52.pt` (200,8 KB) sobre el modelo base para sesgar la generacion hacia contenido de mayor calidad educativa sin reentrenar ni duplicar el modelo.
- Experimentacion academica sobre sparse gating: reproducir el patron de extraccion de compuertas por regresion logistica L1 sobre pares de datasets contrastados (fineweb-edu vs fineweb) para estudiar interpretabilidad y steering.
- Evaluacion de tecnicas de control de activaciones: comparar el efecto de distintos valores de `alpha` (0,15 frente a 0,25) sobre la precision en QA y la velocidad de generacion del modelo base.
- Integracion en entornos con restricciones de VRAM: el artefacto pesa menos de 0,5 MB y el benchmark reporta un pico de 33,25 GB en 4-bit NF4, lo que permite desplegarlo junto al modelo base en GPUs de gama alta sin sobrecoste apreciable de memoria.
- Prototipado de routing por dominio en sistemas multi-modelo: usar la compuerta como señal barata para decidir que modelo o prompt aplicar a una consulta dada, aprovechando el AUROC reportado.
- Investigacion sobre alineacion sin reentrenamiento: documentar el efecto de compuertas sparse sobre sesgos de estilo y dominio en modelos base de terceros, como caso de estudio reproducible.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen del benchmark interno del autor (`aa_benchmark_report.json`), con las capas podadas `[40, 52]`. No hay comparacion con modelos externos.

| Config | QA Acc | TTFT (ms) | Speed (tok/s) | Speed Delta |
|---|---|---|---|---|
| Base Only | 66,7 % | 228,8 | 6,20 | +0,00 % |
| Engram (`alpha=0.15`) | 83,3 % | 225,1 | 6,27 | +1,13 % |
| Engram (`alpha=0.25`) | 83,3 % | 224,3 | 6,30 | +1,61 % |

Metricas adicionales reportadas: Domain Routing AUROC de 1,0 (Acc = 100,0 %, threshold = 0,555) y pico de VRAM de 33,25 GB en 4-bit NF4. No se especifica el tamano del conjunto de evaluacion de QA ni el modelo base exacto sobre el que se midio el pico de VRAM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma independiente; el benchmark reporta 33,25 GB de pico en 4-bit NF4 para el modelo base mas el engram.
- GPU recomendadas: no especificadas por el autor; el pico de 33,25 GB sugiere GPUs de 40 GB o superiores (A100 40 GB, A100 80 GB, H100, RTX A6000 48 GB).
- Cabe en consumer GPU: no con el modelo base en 4-bit NF4 segun el dato de 33,25 GB; el artefacto engram por si solo ocupa menos de 0,5 MB.
- Opciones de despliegue: script `inference.py` incluido, con descarga automatica via `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: TTFT de 224,3 a 228,8 ms y velocidad de 6,20 a 6,30 tok/s segun la tabla del autor, con un delta de velocidad de hasta +1,61 % al aplicar `alpha=0.25`.

## Comparativa con modelos similares

No disponible. El artefacto es una compuerta sparse auxiliar y no un modelo de lenguaje completo, por lo que no existe una categoria de comparacion directa. La unica referencia asociada es el modelo base `sabicap/sabi-noema-1.5`, cuyas especificaciones no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- El autor no documenta sesgos conocidos; el steering hacia fineweb-edu puede introducir un sesgo de estilo o dominio no medido.
- Riesgo de alucinacion: no evaluado de forma independiente; depende del modelo base.
- La evaluacion de QA se basa en un conjunto de tamano no especificado (66,7 % y 83,3 % son compatibles con un conjunto muy pequeno, por ejemplo 6 o 12 items), lo que limita la significancia estadistica.
- El AUROC de 1,0 con precision del 100 % es sospechosamente perfecto y no se acompana de validacion cruzada ni de conjunto de test independiente descrito.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `sabicap/sabi-noema-1.5` tiene su propia licencia no detallada aqui; conviene verificarla antes de produccion.
- El repo tiene 0 descargas y 0 likes, sin pipeline declarado ni idiomas especificados; el artefacto no ha sido validado por la comunidad.
- El fichero de pesos esta en formato `.pt` (pickle de PyTorch), lo que implica riesgos de seguridad al cargarlo con `torch.load`; no se ofrece version en safetensors.
- El pico de VRAM de 33,25 GB en 4-bit NF4 no especifica la GPU ni el modelo base exacto, por lo que no es directamente extrapolable.
- La fecha de creacion registrada (2026-12-17) es posterior a la fecha actual, lo que sugiere un artefacto de prueba o un error en los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/summerAIO/Engramer
- Modelo base: https://huggingface.co/sabicap/sabi-noema-1.5
- Dataset positivo: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset negativo: https://huggingface.co/datasets/HuggingFaceFW/fineweb
