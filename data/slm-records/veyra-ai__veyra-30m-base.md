# SLM-Records/veyra-ai__Veyra-30M-Base

## Resumen

Veyra-30M-Base es un modelo de lenguaje causal de 34,6 millones de parámetros desarrollado por SLM-Records (publicado bajo el espacio veyra-ai) y pensado como modelo base de preentrenamiento, no como asistente conversacional. Se trata de un decoder-only transformer denso con atención agrupada por consultas (8 cabezas de consulta y 2 de clave/valor), entrenado sobre unos 5.000 millones de tokens procedentes principalmente de Cosmopedia v2 y otros corpus educativos como FineWeb-Edu y Python-Edu. Su vocabulario es reducido (8.192 tokens) y la longitud de contexto del checkpoint es de 1.024 tokens.

El propósito del modelo es servir de punto de partida para investigación en modelos de lenguaje pequeños (SLM) y para experimentos de ajuste fino y destilación en entornos con recursos muy limitados. Su relevancia radica en el tamaño: con 34,6 millones de parámetros y pesos en formato safetensors y ONNX, puede ejecutarse y entrenarse en hardware de consumo, lo que lo convierte en una pieza útil para estudiar dinámicas de preentrenamiento, escalado y evaluación comparativa en la categoría de modelos de menos de 100 millones de parámetros.

Conviene destacar que el propio autor advierte de que el modelo no está ajustado por instrucciones y que se espera que alucine, repita texto y falle en preguntas factuales o matemáticas sencillas. Cualquier evaluación debe hacerse en el marco de un modelo base, no de un chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con atención GQA (8 cabezas query, 2 KV), SwiGLU, RMSNorm y RoPE |
| Parametros totales | 34.611.712 (34,6 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens (ampliada desde 512 en la última fase de entrenamiento) |
| Tipos de cuantizacion | No disponible (el repo incluye safetensors y ONNX; no se documentan cuantizaciones GGUF u otras) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX; librería transformers con código personalizado (trust_remote_code) |

Datos arquitectónicos adicionales: hidden size 512, 8 capas, dimensión intermedia del MLP 2.048, vocabulario de 8.192 tokens, embeddings de tokens y cabeza LM compartidos (tied embeddings).

## Arquitectura y entrenamiento

Veyra-30M es un decoder-only transformer denso de 8 capas con hidden size de 512 y MLP de 2.048 con activación SwiGLU. Usa RMSNorm para normalización y RoPE como codificación posicional. La atención emplea group query attention con 8 cabezas query y 2 cabezas KV, lo que reduce el coste de la caché KV. Los embeddings de entrada y la cabeza de salida comparten pesos, algo habitual en modelos de este tamaño para ahorrar parámetros. El vocabulario se limita a 8.192 tokens, lo que reduce el tamaño de la matriz de embeddings y la huella total.

El entrenamiento se describe en tres fases que suman aproximadamente 5.000 millones de tokens: una primera fase de 1.000 millones de tokens de preentrenamiento bootstrap con Cosmopedia v2; una segunda de 1.500 millones de tokens con mezcla de configuraciones del repositorio Cosmopedia v2, incluyendo `cosmopedia-v2`, `fineweb-edu-dedup` y `python-edu`; y una tercera de 2.500 millones de tokens volviendo a Cosmopedia v2 tras ampliar la longitud de contexto de 512 a 1.024 tokens. No se documenta en la información disponible el uso de RLHF, DPO u otro ajuste por preferencias; se trata de un checkpoint puramente preentrenado.

## Capacidades

- Generación de texto autoregresiva en inglés: continuación de texto, completado de párrafos y generación condicionada por un prefijo.
- Modelo base de preentrenamiento: no está ajustado por instrucciones ni alineado; sirve como punto de partida para ajuste supervisado o destilación.
- Razonamiento elemental de opción múltiple en tareas de sentido común y ciencia, con resultados modestos (ver benchmarks).
- Capacidad matemática muy limitada (ArithMark-2.0 y 3.0 con precisión por debajo del 30 %).
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de visión o audio según la información disponible.
- Multilingüe: limitado a inglés.
- No documenta arquitecturas de agentes ni razonamiento multi-paso.

## Casos de uso

- Investigación en dinámicas de preentrenamiento de modelos pequeños: entrenar o reentrenar Veyra-30M con corpus propios permite comparar escalado, longitud de contexto y mezclas de datos con un coste computacional bajo.
- Ajuste fino supervisado sobre tareas específicas: al ser un modelo base, puede adaptarse con LoRA o ajuste completo a tareas restringidas (clasificación de texto, generación de resúmenes cortos) en GPUs de consumo.
- Prototipado de pipelines de evaluación: su tamaño reducido permite ejecutar suites de evaluación como lm-evaluation-harness sobre hardware modesto, útil para validar metodologías antes de escalar a modelos mayores.
- Benchmark de referencia para modelos de menos de 100 M: los resultados en SciQ, PIQA, ARC, HellaSwag y Winogrande pueden servir como línea base en comparativas con otros SLM.
- Educación y demostraciones: su pequeño tamaño y licencia permisiva permiten usarlo en aulas para ilustrar cómo funciona un transformer bloques, tokenización, atención y decodificación.
- Complemento en pipelines de destilación: puede actuar como estudiante o como modelo de exploración de técnicas de destilación o poda antes de aplicarlas a modelos mayores.
- Pruebas de despliegue en entornos restringidos: la exportación a ONNX y el tamaño del repo (0,5 GB) facilitan pruebas de latencia y memoria en dispositivos modestos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Dataset | Tarea | Métrica | Valor |
|---|---|---|---|
| SciCloze-900 | Text generation | Accuracy | 35,00 |
| SciQ | Multiple choice | Accuracy | 56,90 |
| SciQ | Multiple choice | Normalized accuracy | 52,90 |
| PIQA | Multiple choice | Normalized accuracy | 58,92 |
| ARC-Easy | Multiple choice | Normalized accuracy | 35,90 |
| ARC-Challenge | Multiple choice | Normalized accuracy | 24,15 |
| HellaSwag | Multiple choice | Normalized accuracy | 27,92 |
| Winogrande | Multiple choice | Accuracy | 52,17 |
| OpenBookQA | Multiple choice | Accuracy | 15,40 |
| OpenBookQA | Multiple choice | Normalized accuracy | 26,00 |
| BoolQ | Question answering | Accuracy | 49,42 |
| ArithMark-2.0 | Multiple choice | Accuracy | 26,76 |
| ArithMark-3.0 | Multiple choice | Accuracy | 28,90 |

Las fuentes declaradas son evaluaciones locales con lm-evaluation-harness y el espacio AxiomicLabs/Open_SLM_Leaderboard. No se han publicado resultados adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 34,6 millones de parámetros, un forward en fp32 ocupa en torno a 140-150 MB de pesos; en fp16/bf16 alrededor de 70-75 MB. La VRAM real depende de la longitud de contexto y de la caché KV, pero con 1.024 tokens el consumo total es de unas pocas centenas de megabytes.
- GPU recomendadas: cualquier GPU relativamente moderna es suficiente; incluso una RTX 3060 de 12 GB, una RTX 4090 o una A100/H100 están sobradamente dimensionadas. También es viable la inferencia en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo, y también en CPU y en dispositivos integrados.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía documentada; el repositorio incluye pesos ONNX, lo que abre la puerta a ONNX Runtime. No se documenta soporte oficial para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no se han publicado cifras en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Veyra-30M-Base | 34,6 M | 1.024 | Apache 2.0 | Hugging Face, safetensors y ONNX | Base, solo inglés, sin ajuste por instrucciones |
| SmolLM2-135M (Hugging Face) | 135 M | 2.048 | Apache 2.0 | Hugging Face | Incluye versión ajustada por instrucciones; benchmarks publicados más completos |
| GPT-2 (OpenAI) | 124 M | 1.024 | MIT | Hugging Face | Modelo base clásico, buen punto de comparación histórico |
| Pythia-70M (EleutherAI) | 70 M | 2.048 | Apache 2.0 | Hugging Face | Suite de checkpoints de investigación |

Los datos de benchmark de los modelos comparados no se facilitan en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto, licencia y disponibilidad. No se dispone de otros modelos de 30 M directamente comparables con resultados publicados en las fuentes facilitadas.

## Limitaciones y advertencias

- No es un modelo ajustado por instrucciones: el autor advierte explícitamente de que se espera alucinación, repetición y fallos en prompts factuales o matemáticos.
- Sesgos no documentados: no se detalla ningún análisis de sesgo ni evaluación de toxicidad en la información disponible; al entrenarse con datos educativos web (Cosmopedia, FineWeb-Edu), puede heredar sesgos presentes en esos corpus.
- Riesgo de alucinación alto: propio de un modelo base pequeño y sin alineación.
- Contexto limitado a 1.024 tokens, lo que restringe casos de uso con documentos largos o conversaciones multi-turno extensas.
- Idioma: solo inglés; no se ha entrenado para español ni otros idiomas.
- Licencia Apache 2.0: uso comercial permitido con atribución; conviene revisar las licencias de los datasets de entrenamiento (Cosmopedia v2, FineWeb-Edu, Python-Edu) si el uso final es comercial.
- Requiere `trust_remote_code=True` porque el repo utiliza código personalizado de transformers; implica revisar el código del repositorio antes de ejecutarlo en producción.
- El resultado en各个环节 de evaluación está marcado como no verificado (`verified: false`) por el autor; conviene reproducirlo antes de usarlo como referencia.
- El ranking de algunos benchmarks proviene del espacio AxiomicLabs/Open_SLM_Leaderboard; no se detalla la metodología de evaluación en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/veyra-ai__Veyra-30M-Base
- Repositorio citado por el autor: https://huggingface.co/veyra-ai/Veyra-30M-Base
- Espacio Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Dataset de entrenamiento principal: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia-v2
- Dataset de evaluación SciCloze-900: https://huggingface.co/datasets/veyra-ai/SciCloze-900
