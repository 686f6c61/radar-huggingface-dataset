# Tiendat88/multilingual-e5-large-instruct-mlx-8bit

## Resumen

`Tiendat88/multilingual-e5-large-instruct-mlx-8bit` es una conversion comunitaria a cuantizacion 8-bit en formato MLX del modelo de embeddings `intfloat/multilingual-e5-large-instruct`. El autor, Tiendat88, no esta afiliado a los autores originales de intfloat. El modelo esta pensado para ejecutar busqueda semantica y generacion de embeddings sobre Apple Silicon (chips M de Apple) mediante la libreria `mlx-embeddings`, reduciendo el peso de 1,12 GB del original a 595 MB (0,6 GB en el repositorio).

La relevancia de esta variante es practica: permite desplegar un modelo de embeddings multilingue de calidad casi identica al original en equipos Mac sin GPU dedicada, a costa de una cuantizacion de 8 bits que, segun las mediciones del autor, mantiene una similitud coseno de 0,9999 respecto al modelo base y un rendimiento casi identico en tareas de recuperacion en vietnamita. El modelo cubre mas de 90 idiomas, incluido el castellano, y sigue la arquitectura XLM-RoBERTa del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) |
| Parametros totales | no disponible (el recuento del Hub aparece sin verificar; el autor no lo indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en los ejemplos y evaluaciones del autor) |
| Tipos de cuantizacion | 8-bit (MLX); existe tambien una variante 6-bit del mismo autor |
| Idiomas soportados | Multilingue, mas de 90 idiomas (af, am, ar, as, az, be, bg, bn, br, bs, ca, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fr, fy, ga, gd, gl, gu, ha, he, hi, hr, hu, hy, id, is, it, ja, jv, ka, kk, km, kn, ko, ku, ky, la, lo, lt, lv, mg, mk, ml, mn, mr, ms, my, ne, nl, no, om, or, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, so, sq, sr, su, sv, sw, ta, te, th, tl, tr, ug, uk, ur, uz, vi, xh, yi, zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (cuantizacion MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo deriva de `intfloat/multilingual-e5-large-instruct`, un encoder basado en XLM-RoBERTa disenado para generar embeddings de frases y documentos. La variante de Tiendat88 no reentrena el modelo: aplica una cuantizacion de 8 bits en formato MLX sobre los pesos originales, lo que reduce el tamano de 1,12 GB a 595 MB. La inferencia en los ejemplos del autor usa pooling por media de tokens (mean pooling) sobre la `last_hidden_state`, con normalizacion L2 posterior, y aplica el prefijo de instruccion `Instruct: ...\nQuery: ...` en las consultas, segun la convencion del modelo E5 instruct.

No se dispone de informacion sobre el proceso de entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada; el autor remite a la model card de `intfloat/multilingual-e5-large-instruct` para esos detalles.

## Capacidades

- Generacion de embeddings de texto multilingues para similitud semantica y recuperacion de informacion (`pipeline: sentence-similarity`).
- Busqueda semantica con instruccion: admite el formato `Instruct: <tarea>\nQuery: <consulta>` del modelo E5 instruct.
- Soporte de mas de 90 idiomas, incluido el castellano.
- Pooling por media de tokens con normalizacion L2 (segun el ejemplo de uso del autor).
- Ejecucion nativa en Apple Silicon mediante `mlx-embeddings`.
- No es un modelo generativo: no soporta tool calling, agentes ni generacion de texto.

## Casos de uso

- Busqueda semantica local en Mac: integrar el modelo con `mlx-embeddings` para indexar documentos y recuperar pasajes por similitud coseno sin GPU dedicada, aprovechando que el modelo pesa 595 MB.
- Sistemas RAG multilingues en portatiles Apple: generar embeddings de consultas y fragmentos en castellano, ingles u otros idiomas y alimentar un indice vectorial para un asistente sobre documentacion interna.
- Deduplicacion y clustering de textos: calcular embeddings de articulos o tickets y agrupar por proximidad coseno; el soporte de mas de 90 idiomas permite mezclar contenidos en varios idiomas en el mismo indice.
- Moderacion y filtrado semantico: comparar mensajes entrantes con un conjunto de ejemplos de referencia para clasificar por similitud en un servicio de atencion al cliente.
- Recomendacion de contenido: embeber titulos y descripciones y recuperar los elementos mas cercanos a un historial de lectura del usuario.
- Evaluacion de similaridad entre pares de frases: usar las puntuaciones coseno para tareas de parafrasis o control de calidad de traducciones en pipelines de datos.
- Prototipado rapido en investigacion: sustituir el modelo original de 1,12 GB por esta variante de 595 MB en experimentos locales con perdida minima de calidad (coseno 0,9999 segun el autor).

## Benchmarks y rendimiento

El autor publica mediciones en vietnamita comparando la variante 8-bit con el modelo original y con la variante 6-bit. XQuAD vi: 600 consultas sobre 240 pasajes. Zalo Legal: 400 consultas sobre una muestra de 2.000 articulos de un corpus de 61.425, por lo que los valores no son comparables con rankings publicos. Textos truncados a 512 tokens. Solo se midio vietnamita.

| Modelo | Tamano | XQuAD vi nDCG@10 | Zalo Legal nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original | 1,12 GB | 97,3 | 92,1 | – |
| 8-bit (este modelo) | 595 MB | 97,2 | 92,6 | 0,9999 |
| 6-bit (mismo autor) | 455 MB | 97,2 | 92,1 | 0,9984 |

No se han publicado resultados de benchmarks en castellano ni en otros idiomas en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo esta orientado a memoria unificada de Apple Silicon. El peso en disco es de 595 MB (0,6 GB en el repositorio).
- GPU recomendadas: chips Apple M1, M2, M3 y superiores con memoria unificada suficiente para cargar el modelo y los lotes de inferencia; no se proporcionan requisitos minimos de memoria en la informacion disponible.
- GPU consumer NVIDIA/AMD: el formato es MLX, especifico de Apple Silicon; no es ejecutable directamente en CUDA sin reconvertir a otro formato.
- Opciones de despliegue: `mlx-embeddings` (libreria oficial del ejemplo de uso). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tiendat88/multilingual-e5-large-instruct-mlx-8bit` (este) | 595 MB (8-bit MLX) | 512 tokens | XQuAD vi 97,2; Zalo Legal 92,6; coseno 0,9999 con el original | MIT | Hub de Hugging Face, MLX |
| `intfloat/multilingual-e5-large-instruct` (original) | 1,12 GB | 512 tokens | XQuAD vi 97,3; Zalo Legal 92,1 | MIT | Hub de Hugging Face, transformers |
| `Tiendat88/multilingual-e5-large-instruct-mlx-6bit` | 455 MB (6-bit MLX) | 512 tokens | XQuAD vi 97,2; Zalo Legal 92,1; coseno 0,9984 con el original | MIT (segun modelo base) | Hub de Hugging Face, MLX |

## Limitaciones y advertencias

- Es una conversion comunitaria, no oficial; el autor no esta afiliado a intfloat.
- Las mediciones de calidad publicadas son exclusivamente en vietnamita; no hay evidencia publicada del rendimiento en castellano ni en otros idiomas.
- Contexto limitado a 512 tokens: los textos mas largos se truncan, lo que puede degradar la recuperacion de documentos extensos.
- La cuantizacion 8-bit introduce una pequena perdida respecto al original (coseno 0,9999), no nula.
- El modelo es un encoder de embeddings: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Los resultados de Zalo Legal se calcularon sobre una muestra reducida del corpus (2.000 de 61.425 articulos) y no son comparables con rankings publicos.
- El recuento de parametros del Hub aparece sin verificar; no se debe inferir tamano de pesos ni VRAM a partir de el.
- Licencia MIT heredada del modelo base; el autor remite a la model card original para informacion de entrenamiento, limitaciones y citacion.
- Dependencia de `mlx-embeddings` y de Apple Silicon; no se describe soporte para otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/multilingual-e5-large-instruct-mlx-8bit
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large-instruct
- Variante 6-bit: https://huggingface.co/Tiendat88/multilingual-e5-large-instruct-mlx-6bit
- Libreria `mlx-embeddings`: https://github.com/Blaizzy/mlx-embeddings
