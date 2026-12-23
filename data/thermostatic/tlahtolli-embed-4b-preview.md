# Thermostatic/tlahtolli-embed-4b-preview

## Resumen

Tlahtolli-Embed-4B Preview es un modelo de embeddings de frases y alineación de textos paralelos (bitext mining) especializado en náhuatl, desarrollado por Thermostatic. Su propósito es resolver un problema concreto: la recuperación y alineación automática de pares de frases entre náhuatl y castellano o inglés en corpus reales (libros, novelas, PDF y diccionarios), tarea en la que los modelos multilingües generalistas como LaBSE o BGE-M3 obtienen errores de recuperación superiores al 59 %. El modelo reduce ese error de recuperación `xSIM` al 2,55 % en el benchmark `Meta BOUQuET test` bloqueado de 3.600 frases, según los datos publicados por el autor.

El modelo se inicializa a partir de Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-rl11-preview, un traductor náhuatl basado en Qwen3.5 de 4B parámetros, y se entrenó con objetivos contrastivos simétricos multi-positivo (InfoNCE con GradCache), invarianza ortográfica INALI y minado de negativos duros. La etiqueta del repositorio indica arquitectura `qwen3_5` y pipeline `feature-extraction`; el repositorio ocupa 9,2 GB en formato safetensors.

Es relevante ahora porque el náhuatl es una lengua con recursos digitales escasos y la alineación de corpus paralelos es el cuello de botella para construir traductores y sistemas de recuperación en la lengua. El modelo se publica como preview bajo licencia Apache 2.0, con 76 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (etiqueta `qwen3_5`), transformer con módulo de lenguaje multimodal (`AutoModelForImageTextToText`), adaptado a extracción de embeddings |
| Parametros totales | 4B (según el nombre del modelo y la tabla comparativa del autor; el recuento no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de uso trunca a `max_length=256` |
| Tipos de cuantizacion | No disponible (solo se documenta bfloat16 en el ejemplo) |
| Idiomas soportados | Náhuatl (nah, nhe, nhw, azz, nlv, nhn, nci, ppl), castellano (es) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamaño del repo: 9,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de un backbone Qwen3.5 de 4B parámetros con adaptadores rsLoRA de rango 64 fusionados en los pesos finales, inicializado desde el checkpoint traductor `neuraltranslate-nahuatl-qwen3.5-4b-rl11-preview`. La extracción de embeddings se realiza tomando el estado oculto del último token con padding a la izquierda y normalización L2 posterior, sin prefijos de consulta ni de pasaje, según el ejemplo de uso publicado.

El entrenamiento emplea GradCache con tamaño de lote efectivo B = 512 y una pérdida InfoNCE simétrica multi-positivo con temperatura tau = 0,03. Se incorporan dos innovaciones destacadas: invarianza ortográfica INALI, de modo que las grafías ACK, SEP, tradicional e INALI de una misma palabra se proyectan al mismo punto del espacio de embeddings, y negativos duros contrafactuales semánticos mínimos en castellano e inglés, además de minado de negativos duros denso en la segunda época. El autor declara 0 % de objetivos sintéticos en náhuatl y 0 % de fuga de benchmark mediante deduplicación NFKD + INALI (`LeakGuardV4`) frente a todos los splits de desarrollo, test y contraste.

## Capacidades

- Generación de embeddings de frases para similitud semántica (`sentence-similarity`) y extracción de características (`feature-extraction`).
- Recuperación bilingüe y multilingüe náhuatl-castellano e inglés-náhuatl con `xSIM` y métricas de recuperación R@1 y MRR.
- Minado de bitextos y alineación de documentos paralelos completos mediante Vecalign (Macro-F1 del 94,74 % en 6 documentos según el autor).
- Invarianza ortográfica entre variantes del náhuatl (ACK, SEP, tradicional, INALI) y entre variantes dialectales etiquetadas (nhe, nhw, azz, nlv, nhn, nci, ppl).
- Soporte de las etiquetas `bitext-mining` y `parallel-alignment` declaradas por el autor.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio; el pipeline es exclusivamente de extracción de características.

## Casos de uso

- Alineación de corpus paralelos: dado un libro o PDF bilingüe náhuatl-castellano, el modelo genera embeddings por frase y permite emparejar oraciones mediante Vecalign, con un Macro-F1 del 94,74 % según el autor, frente al 40-44 % de LaBSE y BGE-M3.
- Construcción de memoria de traducción: extraer pares de frases de diccionarios y novelas para alimentar un traductor neuronal como los modelos `neuraltranslate-nahuatl-qwen3.5-4b-*` del mismo autor.
- Búsqueda semántica en corpus náhuatl: indexar documentos en náhuatl y recuperar fragmentos relevantes a partir de consultas en castellano o inglés gracias a la alineación cross-lingual.
- Normalización ortográfica de corpus: gracias a la invarianza INALI, agrupar variantes de escritura de una misma palabra o frase en un único vector para deduplicación y limpieza de datasets.
- Detección de traducciones paralelas en textos mixtos: identificar automáticamente pasajes traducidos dentro de documentos con contenido bilingüe intercalado.
- Evaluación de calidad de traducciones: usar la similitud coseno entre la frase original y la traducción candidata como señal de calidad o para filtrar pares ruidosos en pipelines de datos.
- Clasificación y agrupamiento de frases náhuatl: agrupar oraciones por temática o detectar duplicados en corpus de baja资源 mediante clustering sobre los embeddings normalizados.

## Benchmarks y rendimiento

Datos publicados por el autor en el benchmark `Meta BOUQuET test` bloqueado (12 splits, 3.600 frases):

| Modelo | Tamaño | Error `xSIM` ↓ | Margin R@1 ↑ | Cosine R@1 ↑ | MRR ↑ | Macro-F1 alineador Vecalign ↑ | Precision / Recall |
|---|---:|---:|---:|---:|---:|---:|---:|
| Tlahtolli-Embed-4B (Ep 2) | 4B | 2,55 % | 97,45 % | 95,22 % | 98,34 % | 94,74 % | 95,30 % / 94,20 % |
| Tlahtolli-Embed-E5-Large | 560M | 13,75 % | 86,25 % | 82,29 % | 90,01 % | 91,51 % | 96,23 % / 87,27 % |
| BAAI/bge-m3 | 568M | 59,38 % | 40,62 % | 35,14 % | 46,54 % | 43,63 % | 67,32 % / 32,37 % |
| sentence-transformers/LaBSE | 471M | 61,70 % | 38,30 % | 30,92 % | 44,52 % | 40,19 % | 71,09 % / 28,06 % |
| intfloat/multilingual-e5-large (Base) | 560M | 66,41 % | 33,59 % | 22,31 % | 40,45 % | 22,97 % | 41,32 % / 15,95 % |

Desglose del error `xSIM` del modelo: 2,73 % en dirección `→NAH` y 2,36 % en `NAH→`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 8-9 GB para los pesos de 4B parámetros, más memoria para activaciones y el lote de frases; no se proporciona una cifra oficial.
- GPU recomendadas: A100, H100 o GPU de 16 GB o más para bfloat16 con lotes grandes; RTX 4090 (24 GB) es adecuada para inferencia en bfloat16.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 12-16 GB de VRAM en bfloat16; no se documentan opciones de cuantización (GGUF, 4-bit) ni su viabilidad en GPUs de 8 GB.
- Opciones de despliegue: el ejemplo oficial usa `transformers >= 5.0` con `AutoModelForImageTextToText` y `trust_remote_code=True`, padding a la izquierda y normalización L2. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo trunca las entradas a 256 tokens y usa `torch.inference_mode()` con `use_cache=False`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Error `xSIM` (BOUQuET) | Macro-F1 alineador | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Tlahtolli-Embed-4B Preview | 4B | No disponible | 2,55 % | 94,74 % | Apache 2.0 | Hugging Face |
| Tlahtolli-Embed-E5-Large Preview | 560M | No disponible | 13,75 % | 91,51 % | No disponible en la información | Hugging Face |
| BAAI/bge-m3 | 568M | No disponible | 59,38 % | 43,63 % | No disponible en la información | Hugging Face |
| sentence-transformers/LaBSE | 471M | No disponible | 61,70 % | 40,19 % | No disponible en la información | Hugging Face |
| intfloat/multilingual-e5-large | 560M | No disponible | 66,41 % | 22,97 % | No disponible en la información | Hugging Face |

La comparativa se limita a los datos del benchmark del autor; no se dispone de resultados independientes que permitan verificar las cifras.

## Limitaciones y advertencias

- El modelo es una versión preview; el autor no garantiza estabilidad de la API ni del comportamiento entre revisiones.
- El recuento de parámetros de 4B procede del nombre del modelo y de la tabla del autor, no de una verificación independiente; no debe inferirse el tamaño de los pesos ni la VRAM a partir del recuento sin comprobar.
- El rendimiento se ha medido únicamente en el benchmark `Meta BOUQuET test` del autor; no hay evaluación independiente publicada.
- Riesgo de alucinación no aplicable en sentido estricto al ser un modelo de embeddings, pero la similitud coseno puede sobreestimar la equivalencia semántica en frases cortas o ambiguas.
- Cobertura lingüística limitada a náhuatl, castellano e inglés; el comportamiento en otras lenguas no está documentado.
- La invarianza ortográfica INALI puede colapsar variantes que en algunos contextos dialectales sean semánticamente distintas; no se documenta el impacto de este efecto.
- Longitud de contexto no documentada; el ejemplo trunca a 256 tokens, por lo que frases o pasajes más largos pueden perder información.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas en la información disponible.
- No se documentan cuantizaciones ni soporte en motores de inferencia de alto rendimiento (vLLM, TGI, llama.cpp), lo que limita el despliegue en producción a `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thermostatic/tlahtolli-embed-4b-preview
- Modelo base: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-rl11-preview
- Tlahtolli-Embed-E5-Large Preview: https://huggingface.co/Thermostatic/tlahtolli-embed-e5-large-preview
- Traductor flagship: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-klsdoa-preview
- Traductor evomerge: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-evomerge-preview
- Traductor RL11: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-rl11-preview
- Traductor fork-fwd: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-fork-fwd-preview
- Traductor fork-rev: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-fork-rev-preview
- Traductor base: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-preview
- Traductor MoE 35B: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen4-35b-a3b-preview
- Traductor ByT5: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-byt5-large-preview
- Estimador de calidad: https://huggingface.co/Thermostatic/tlahtolli-qe-4b-preview
- Estimador de calidad XLM: https://huggingface.co/Thermostatic/tlahtolli-qe-xlm-large-preview
- BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- sentence-transformers/LaBSE: https://huggingface.co/sentence-transformers/LaBSE
- intfloat/multilingual-e5-large: https://huggingface.co/intfloat/multilingual-e5-large
