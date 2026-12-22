# nkiyohara/ia-350m-fineweb-edu

## Resumen

Interdomain Attention 350M · FineWeb-Edu es un modelo de lenguaje causal de 377.360.768 parámetros desarrollado por Naoki Kiyohara y colaboradores (con afiliaciones no detalladas en la información disponible), presentado en el artículo "Interdomain Attention: Beyond Token-Level Key-Value Memory" (ICLR 2027, arXiv:2605.24330). El modelo sustituye la atención estándar por un mecanismo denominado Base IA, en el que cada query lee una memoria recurrente de claves que combina información de una segunda memoria de valores, con historiales de convolución S4D.

La innovación principal es que las dos memorias y los historiales de convolución ocupan un espacio fijo de 25.755.648 bytes por secuencia en FP32, independiente de la longitud del prefijo (excluyendo pesos, activaciones y logits). Esto lo convierte en una alternativa híbrida SSM/atención relevante para contextos largos con coste de memoria constante. Se entrenó sobre 6.999.769.088 tokens del subconjunto FineWeb-Edu 100BT en secuencias de 4.096 tokens.

Es relevante ahora porque propone una arquitectura post-transformer con memoria de coste fijo, publicada en ICLR 2027, y ofrece pesos abiertos bajo licencia Apache 2.0, lo que facilita su evaluación por parte de la comunidad investigadora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Interdomain Attention (Base IA), híbrida SSM/atención con S4D; decoder de 24 capas, ancho 1.024, 16 cabezas de 64, 64 modos S4D por cabeza |
| Parametros totales | 377.360.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | entrenado con secuencias de 4.096 tokens; memoria de coste fijo independiente de la longitud del prefijo |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); tokenizer externo bajo Llama 2 Community License |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo es un decoder causal de 24 capas con ancho 1.024, 16 cabezas de 64 dimensiones y 64 modos S4D por cabeza, más una proyección de salida no atada (untied) de 32.000 tokens. Cada query lee una memoria recurrente de claves que combina información de una segunda memoria de valores; las dos memorias y los historiales de convolución ocupan 25.755.648 bytes por secuencia en FP32, independiente de la longitud del prefijo (sin contar pesos, activaciones ni logits). La proyección de salida no está atada a los embeddings de entrada.

El entrenamiento utilizó 6.999.769.088 tokens del subconjunto FineWeb-Edu 100BT barajado, en secuencias de 4.096 tokens. No se indica en la información disponible si hubo RLHF, DPO u otras fases de alineamiento; el modelo es una base model entrenada para completado de texto. El checkpoint exportado corresponde al paso 13.351, con NLL de validación de 2,466228 y perplejidad de 11,78; el mejor resultado del run en el artículo fue en el paso 13.000, con NLL 2,439508 y perplejidad 11,47. Cada validación usó 200 iteraciones y la perplejidad es la exponencial de la NLL media.

## Capacidades

- Generación de texto causal (completado de texto) en inglés, dado el corpus FineWeb-Edu.
- Modelo base sin instrucciones: no se documenta ajuste por instrucciones ni modo de razonamiento.
- Memoria de coste fijo independiente de la longitud del prefijo, adecuada para secuencias largas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (entrenado sobre FineWeb-Edu, mayoritariamente inglés).
- No se documenta visión, audio ni otras modalidades.

## Casos de uso

- Investigación en arquitecturas post-transformer: el modelo sirve como implementación de referencia de Base IA para reproducir y comparar el mecanismo de memoria de coste fijo frente a atención estándar en tareas de modelado de lenguaje.
- Evaluación de perplejidad en corpus educativos: permite medir el comportamiento del modelo sobre FineWeb-Edu y comparar directamente con la curva de escalado publicada (perplejidad 11,47 en el mejor paso del run).
- Experimentos de memoria constante en secuencias largas: su coste de memoria fijo (25.755.648 bytes por secuencia en FP32, sin pesos ni activaciones) lo hace útil para estudiar el compromiso entre longitud de contexto y uso de memoria frente a modelos con KV cache creciente.
- Generación de texto de dominio educativo: al estar entrenado sobre FineWeb-Edu, puede emplearse para completar pasajes de contenido educativo en inglés en prototipos de investigación.
- Estudio de recuperación de información exacta: la model card advierte de que la memoria fija puede descartar detalles necesarios para recuperación exacta, por lo que es un caso de uso válido para medir recall y precisión frente a modelos con atención completa.
- Base para fine-tuning experimental: al ser un modelo base de 377M con licencia Apache 2.0, puede servir como punto de partida para ajustes supervisados en tareas concretas de investigación.
- Benchmarking de kernels e implementaciones S4D: útil para desarrolladores que quieran validar implementaciones de convoluciones S4D y atención interdominio en PyTorch.

## Benchmarks y rendimiento

| FineWeb-Edu validation | Step | NLL | Perplexity |
|---|---:|---:|---:|
| Paper best of run | 13.000 | 2,439508 | 11,47 |
| Exported final checkpoint | 13.351 | 2,466228 | 11,78 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 1,5 GB en safetensors, lo que sugiere que el checkpoint en FP32 o BF16/FP16 cabe en GPUs de consumo (el tamaño de pesos de 377M parámetros en FP32 sería de aproximadamente 1,5 GB).
- GPU recomendadas: no disponibles; por tamaño, cabría en GPUs de consumo como RTX 3090/4090, aunque no se documenta.
- Cabe en consumer GPU: previsiblemente sí por tamaño de pesos, sin datos oficiales de VRAM de inferencia.
- Opciones de despliegue: la model card solo documenta la librería de referencia `interdomain_attention` (instalable con `python -m pip install ".[text]"`) y PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada. Como referencia de categoría, el modelo se sitúa en el rango de 350-400M parámetros con contexto de entrenamiento de 4.096 tokens y licencia Apache 2.0; no se han publicado comparaciones con alternativas de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Es un modelo base entrenado para completado de texto; puede generar texto falso, sesgado u ofensivo.
- La memoria fija puede descartar detalles necesarios para recuperación exacta; hay que evaluar recall y precisión sobre los datos de destino antes de usarlo.
- No se documentan idiomas soportados; el entrenamiento con FineWeb-Edu implica sesgo hacia inglés.
- No se documenta alineamiento (RLHF/DPO) ni ajuste por instrucciones.
- La licencia de los pesos es Apache 2.0, pero el tokenizer externo (Llama 2) está sujeto a la Llama 2 Community License Agreement y no se incluyen assets del tokenizer en el repositorio.
- El dataset FineWeb-Edu usa ODC-By 1.0; consultar el archivo NOTICE para créditos de investigación y el commit de entrenamiento.
- Requiere acceso autenticado al Hub para descargar el tokenizer de Llama 2 y fijar una revisión concreta del modelo.
- No se documenta soporte de cuantización ni de frameworks de despliegue estándar (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkiyohara/ia-350m-fineweb-edu
- Paper (arXiv): https://arxiv.org/abs/2605.24330
- Código de referencia (v1.0.0): https://github.com/nkiyohara/interdomain-attention/tree/v1.0.0
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Tokenizer Llama 2: https://huggingface.co/meta-llama/Llama-2-7b-hf
