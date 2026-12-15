# Potatodawang/fox-nbc-headline-classifier

## Resumen

Fox News vs NBC News headline classifier es un clasificador binario de texto desarrollado por Potatodawang en el contexto del curso CIS 4190/5190 (Track B). Su tarea es predecir si un enlace de noticia proviene de Fox News o de NBC News a partir únicamente de las palabras del titular, por ejemplo `/biden-signs-infrastructure-bill`.

El modelo se distribuye como un ensemble de igual peso de tres aproximaciones: regresión logística sobre TF-IDF con hashing, una red con EmbeddingBag de subpalabras al estilo fastText y un DistilBERT fine-tuned reimplementado en PyTorch puro. Todas las variantes son PyTorch plano con formas de tensor fijas y se ejecutan en CPU sin necesidad de la librería `transformers`.

Es relevante como ejemplo de pipeline de clasificación de titulares de noticias con datos scrapeados de sitemaps públicos, y porque el ensemble alcanza un 89,9 % de precisión en un conjunto de validación de titulares no vistos (959 enlaces) y un 96,09 % en el leaderboard del curso sobre 8.000 enlaces ocultos, frente al 73,9 % de la línea base proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de tres modelos: regresión logística sobre TF-IDF con hashing, red EmbeddingBag de subpalabras + MLP de 128 unidades (estilo fastText) y DistilBERT base uncased fine-tuned reimplementado en PyTorch |
| Parametros totales | No disponible (el ensemble pesa 285 MB en `model.pt`; TF-IDF 16 MB; fastText 134 MB; DistilBERT 134 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT entrenado con máximo 64 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch `model.pt` (state dict por carpeta: `final/`, `tfidf/`, `fasttext/`, `distilbert/`) |

## Arquitectura y entrenamiento

El ensemble combina tres clasificadores entrenados de forma independiente. El primero es una regresión logística liblinear con C = 10 sobre características TF-IDF con hashing (n-gramas de palabras 1–3, n-gramas de caracteres 1–5 y longitud). El segundo es una red con EmbeddingBag de subpalabras de 64 dimensiones seguida de un MLP de 128 unidades, entrenada con SparseAdam/Adam, learning rate 1e-2 con decaimiento lineal, batch 256 y selección del mejor checkpoint entre 6 épocas sobre val20. El tercero es `distilbert-base-uncased` fine-tuned durante 1,5–2 épocas con AdamW a 5e-5, batch 256, 6 % de warm-up, fp16, máximo 64 tokens y mejor checkpoint de 2 épocas en una Colab T4, con su tokenizador WordPiece reimplementado en PyTorch puro.

Los datos de entrenamiento son aproximadamente 639.000 titulares: los enlaces del curso más enlaces scrapeados de los sitemaps de ambas cadenas (Fox News desde 2022, NBC News desde 2015) y enlaces de Fox live-news recopilados por un compañero de equipo, con todos los titulares de val20 eliminados (salvo el modelo TF-IDF final, que se reajusta sobre todos ellos, val20 incluido). El dataset asociado es `Potatodawang/fox-nbc-headline-links`. Ninguno de los modelos consulta titulares de entrenamiento en tiempo de inferencia.

## Capacidades

- Clasificación binaria de titulares de noticias en inglés entre Fox News y NBC News.
- Extracción de características a partir de texto corto (titulares), con normalización a minúsculas y reducción de enlaces completos mediante `preprocess.prepare_data`.
- Inferencia en CPU sin dependencias de `transformers`, usando solo PyTorch con formas de tensor fijas.
- Puntuación de lotes de titulares mediante el método `predict` del modelo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe: limitada al inglés.

## Casos de uso

- Clasificación de enlaces en agregadores de noticias: dado un conjunto de URLs de titulares, el modelo predice la cadena de origen para etiquetar o enrutar contenidos en un pipeline de ingestión.
- Análisis de sesgo mediático a escala: procesar lotes de titulares históricos y comparar la distribución de temas cubiertos por cada cadena.
- Filtrado y deduplicación de fuentes en un corpus de investigación: separar automáticamente titulares de Fox News y NBC News antes de entrenar otros modelos de NLP.
- Monitorización de tendencias en tiempo casi real: clasificar titulares nuevos scrapeados de sitemaps y agregar estadísticas por cadena y por día.
- Evaluación académica de métodos de clasificación de texto: comparar TF-IDF, fastText y DistilBERT sobre la misma tarea con el código y los scripts de entrenamiento disponibles.
- Detección de estilo de titular: usar las características aprendidas (n-gramas de palabras y caracteres) como señal auxiliar en tareas de atribución de estilo periodístico.
- Baseline para experimentos de clasificación de texto corto en CPU: el ensemble corre sin GPU y sirve como referencia reproducible para nuevos modelos.

## Benchmarks y rendimiento

| Modelo | Precisión val20 (titulares no vistos) | Tamaño `model.pt` |
|---|---|---|
| Ensemble de igual peso (envío final) | 89,9 % | 285 MB |
| TF-IDF con hashing + regresión logística | 88,5 % | 16 MB |
| fastText (EmbeddingBag 64-d + MLP 128) | 88,4 % | 134 MB |
| DistilBERT base uncased fine-tuned | 88,5 % | 134 MB |
| Línea base del curso | 73,9 % | no disponible |

El ensemble obtuvo un 96,09 % en el leaderboard del curso sobre 8.000 enlaces ocultos (96,34 % antes de añadir los enlaces del compañero de equipo). El autor señala que el leaderboard es más alto que val20 porque muchos titulares de test aparecen también en los sitemaps públicos usados para entrenar. val20 contiene 959 enlaces, con un error estándar de aproximadamente un punto porcentual, y las épocas se seleccionaron sobre ese mismo conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los modelos corren en CPU y el ensemble pesa 285 MB en disco, por lo que la huella en memoria es reducida.
- GPU recomendadas: no se requiere GPU; el entrenamiento de DistilBERT se realizó en una Colab T4.
- Cabe en cualquier GPU consumer y también en CPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `model.pt` y ejecución de `model.py`), sin necesidad de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Precisión val20 | Tamaño pesos | Licencia |
|---|---|---|---|---|
| Ensemble Fox/NBC (este modelo) | Ensemble TF-IDF + fastText + DistilBERT | 89,9 % | 285 MB | MIT |
| TF-IDF + regresión logística | Lineal | 88,5 % | 16 MB | MIT |
| fastText EmbeddingBag + MLP | Red neuronal ligera | 88,4 % | 134 MB | MIT |
| DistilBERT base uncased fine-tuned | Transformer | 88,5 % | 134 MB | MIT |
| Línea base del curso | No especificada | 73,9 % | no disponible | no disponible |

No se dispone de comparativas con modelos externos de clasificación de noticias en la información proporcionada.

## Limitaciones y advertencias

- val20 contiene 959 enlaces y el error estándar es de aproximadamente un punto porcentual; las épocas se eligieron sobre ese mismo conjunto, lo que puede inflar ligeramente la métrica reportada.
- Fox News cambió su estilo de URL alrededor de 2022 (los slugs antiguos conservan palabras funcionales), por lo que los modelos aprenden parcialmente el estilo del enlace y rinden peor en enlaces de Fox de 2014–2021.
- El leaderboard del curso (96,09 %) es superior a val20 porque muchos titulares de test aparecen en los sitemaps públicos usados para entrenar; no debe interpretarse como una estimación limpia de generalización.
- El modelo TF-IDF final se reajustó sobre todos los datos, val20 incluido, por lo que su métrica de validación no es estrictamente comparable con la de los otros dos modelos.
- Solo soporta inglés y está entrenado específicamente con titulares de Fox News y NBC News; no es un clasificador de sesgo mediático general.
- Riesgo de alucinación no aplicable (es un clasificador, no un modelo generativo).
- Licencia MIT: permite uso comercial con atribución, pero el modelo está pensado como trabajo académico de curso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Potatodawang/fox-nbc-headline-classifier
- Dataset: https://huggingface.co/datasets/Potatodawang/fox-nbc-headline-links
- Código, scripts de entrenamiento e informe: https://github.com/EvelynGao233/519
