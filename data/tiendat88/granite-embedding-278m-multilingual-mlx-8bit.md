# Tiendat88/granite-embedding-278m-multilingual-mlx-8bit

## Resumen

`Tiendat88/granite-embedding-278m-multilingual-mlx-8bit` es una conversion comunitaria a cuantizacion de 8 bits en formato MLX del modelo de embeddings `ibm-granite/granite-embedding-278m-multilingual` de IBM. El modelo original es un encoder basado en XLM-RoBERTa con 278 M de parametros, disenado para generar representaciones vectoriales de frases y parrafos en 12 idiomas (en, ar, cs, de, es, fr, it, ja, ko, nl, pt y zh) y usado en tareas de similitud semantica y busqueda vectorial.

La version aqui descrita reduce el peso del repositorio a 296 MB (frente a los 556 MB del modelo original) mediante cuantizacion de 8 bits, manteniendo una similitud coseno de 0,9999 con los embeddings del modelo de referencia. Esta pensada para ejecutarse en Apple Silicon a traves de la libreria `mlx-embeddings`, lo que permite hacer busqueda semantica local en Mac sin depender de GPUs dedicadas.

Es relevante porque muestra el ecosistema de cuantizacion comunitaria aplicado a modelos de embeddings, un paso necesario para desplegar motores de busqueda semantica y RAG en hardware de consumo. No es un modelo generativo: no produce texto, solo vectores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) |
| Parametros totales | 278 M (segun nombre del modelo base; recuento no verificado en esta ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en los ejemplos y evaluaciones de la model card; no se especifica otra) |
| Tipos de cuantizacion | 8-bit MLX (existe tambien variante comunitaria de 6 bits) |
| Idiomas soportados | en, ar, cs, de, es, fr, it, ja, ko, nl, pt, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un encoder XLM-RoBERTa de 278 M de parametros orientado a embeddings de frases. La model card de esta conversion no detalla el proceso de entrenamiento del modelo original (datos, numero de tokens, uso de RLHF/DPO u otras tecnicas); remite a la model card de `ibm-granite/granite-embedding-278m-multilingual` para esa informacion.

La innovacion de esta version es la cuantizacion a 8 bits en formato MLX para Apple Silicon. Un detalle tecnico importante: el pooling correcto es tomar el vector del token CLS (primer token), no la media de tokens. La model card advierte explicitamente de no usar `text_embeds` de la libreria `mlx-embeddings`, porque aplica mean-pooling y este modelo esta entrenado con pooling CLS. Los embeddings deben normalizarse con norma L2 antes de calcular similitud coseno.

## Capacidades

- Generacion de embeddings de frases y parrafos para similitud semantica.
- Busqueda semantica y recuperacion de documentos (pipeline `sentence-similarity`).
- Soporte multilingue en 12 idiomas, segun los tags de la model card.
- Ejecucion local en Apple Silicon mediante MLX y `mlx-embeddings`.
- No es un modelo generativo: no produce texto, codigo ni razonamiento.
- Sin soporte de tool calling, agentes ni vision (no aplica a este tipo de modelo).
- Entrada truncada a 512 tokens en los ejemplos y evaluaciones proporcionados.

## Casos de uso

- Busqueda semantica local en Mac: indexar documentos y consultar por significado sin enviar datos a la nube, aprovechando la ejecucion en Apple Silicon con MLX.
- Sistemas RAG para asistentes: generar embeddings de fragmentos documentales para recuperar contexto relevante en pipelines de generacion aumentada.
- Deteccion de duplicados y near-duplicates: comparar embeddings normalizados con similitud coseno para agrupar documentos casi identicos.
- Clasificacion y agrupacion de textos: usar los vectores como caracteristicas en clustering o clasificacion supervisada.
- Busqueda multilingue: recuperar documentos en un idioma a partir de consultas en otro, dado el soporte de 12 idiomas del modelo base.
- Recomendacion basada en contenido: construir perfiles vectoriales de articulos o productos y recomendar por similitud.
- Filtrado de contenido en foros o soporte: detectar preguntas repetidas o temas similares en colas de tickets.

## Benchmarks y rendimiento

| Modelo | Tamano | XQuAD vi nDCG@10 | Zalo Legal nDCG@10 | Similitud coseno con el original |
|---|---|---|---|---|
| Original (granite-embedding-278m-multilingual) | 556 MB | 88,6 | 80,4 | – |
| MLX 8-bit (este modelo) | 296 MB | 88,6 | 80,6 | 0,9999 |
| MLX 6-bit (variante comunitaria) | 226 MB | 88,7 | 80,2 | 0,9991 |

Notas de la model card: XQuAD vi usa 600 consultas sobre 240 pasajes; Zalo Legal usa 400 consultas sobre una muestra de 2.000 articulos de un corpus de 61.425, por lo que sus puntuaciones no son comparables con leaderboards oficiales. Los textos se truncan a 512 tokens y solo se evaluo vietnamita. No hay otros benchmarks publicados en la informacion disponible.

## Requisitos de hardware

- Inferencia en Apple Silicon (requisito practico para la libreria MLX). El repositorio ocupa 0,3 GB, apto para cualquier Mac con memoria suficiente para el modelo y el indice.
- VRAM/ memoria unificada: estimacion no disponible con exactitud; el peso cuantizado es de 296 MB.
- GPU recomendadas: Apple Silicon (serie M). No esta pensado para GPUs NVIDIA/AMD en su forma MLX.
- Cabe en GPU de consumo (Apple Silicon integrado) sin problemas.
- Despliegue: `mlx-embeddings` (unica opcion documentada). Opciones como llama.cpp, vLLM u Ollama no estan documentadas para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MLX 8-bit) | 278 M | 512 tokens | XQuAD vi 88,6; Zalo Legal 80,6 | Apache 2.0 | Hugging Face, MLX |
| Granite Embedding 278M multilingual (original) | 278 M | 512 tokens | XQuAD vi 88,6; Zalo Legal 80,4 | Apache 2.0 | Hugging Face |
| Variante MLX 6-bit | 278 M | 512 tokens | XQuAD vi 88,7; Zalo Legal 80,2 | Apache 2.0 | Hugging Face, MLX |

No hay datos de otros modelos comparables (por ejemplo, embeddings multilingues de otros fabricantes) en la informacion disponible.

## Limitaciones y advertencias

- Conversion comunitaria no afiliada a IBM ni al autor original; conviene validar la integridad antes de uso en produccion.
- Riesgo de obtener embeddings incorrectos si se usa mean-pooling en lugar del pooling CLS recomendado por la model card.
- Contexto limitado a 512 tokens; textos mas largos deben trocearse.
- Evaluaciones publicadas solo en vietnamita; el rendimiento en el resto de idiomas no esta verificado en esta ficha.
- No es un modelo generativo; no debe usarse para tareas de generacion o razonamiento.
- Licencia Apache 2.0 permite uso comercial, pero deben consultarse las limitaciones y condiciones de la model card del modelo base.
- Posibles sesgos y alucinaciones inherentes al modelo original no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/granite-embedding-278m-multilingual-mlx-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-278m-multilingual
- Variante 6-bit: https://huggingface.co/Tiendat88/granite-embedding-278m-multilingual-mlx-6bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
