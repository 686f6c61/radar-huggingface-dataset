# PureTensorAI/Jais-3-3.7B-NVFP4A16

## Resumen

Jais-3-3.7B-NVFP4A16 es una cuantización de 4 bits del modelo base inception42/Jais-3-3.7B, un transformer decoder-only orientado a generación de texto en árabe e inglés. La publica PureTensorAI, un tercero no afiliado a los autores originales, a partir de los pesos oficiales en BF16. El checkpoint emplea el esquema NVFP4A16 de compressed-tensors: pesos en FP4 (E2M1) con escalas FP8 por grupo de 16 y una escala FP32 por tensor, mientras las activaciones permanecen en 16 bits (W4A16). El resultado es un fichero de 4,69 GB frente a los 10,12 GB del BF16.

El interés práctico está en que reduce aproximadamente a la mitad el espacio de pesos y acelera la inferencia en GPUs Blackwell con el kernel weight-only FP4 de vLLM, manteniendo una calidad casi idéntica en árabe y en razonamiento matemático. El autor reporta una velocidad de servicio de 1,78x respecto a BF16 en un solo stream y 1,58x con 32 peticiones concurrentes. La contrapartida documentada es una pérdida de unos 4 puntos en MMLU en inglés.

Esta es una versión de prueba, calibrada con un 50% de texto árabe y un 50% de inglés, pensada para servir Jais-3 en producción con menor huella de memoria. Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Jais-3-3.7B) |
| Parametros totales | 5.058.255.360 (5,06 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4A16 (W4A16): pesos FP4 E2M1, escala FP8 E4M3 por grupo de 16, escala FP32 por tensor; GPTQ con block_size 128 |
| Idiomas soportados | Árabe (ar), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (`nvfp4-pack-quantized`), custom_code |

## Arquitectura y entrenamiento

El checkpoint cuantiza los pesos de todas las capas `Linear` de los 36 bloques transformer del modelo base. Se mantienen en BF16 los embeddings de tokens y la cabeza de salida (alrededor de una cuarta parte de los parámetros, de ahí que el fichero sea 2,2 veces menor y no 3,5), así como todas las normas y todas las activaciones. El método de cuantización es GPTQ con `block_size` 128, `dampening_frac` 0,01 y `actorder` estático.

La calibración se realizó con 2.048 muestras en formato chat de hasta 2.048 tokens cada una: 1.024 pares instrucción-respuesta en árabe extraídos de `arbml/CIDAR` y 1.024 de `mlabonne/open-perfectblend`. Las herramientas empleadas fueron llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y torch 2.14.1. La plantilla de chat del modelo base exige un campo de razonamiento en los turnos del asistente; durante calibración y evaluación se pasó un `reasoning_content` vacío. El autor probó además una cuantización completa de 4 bits (pesos y activaciones), que descartó por perder 6,3 puntos en MMLU, 4,7 en ArabicMMLU y 6,0 en GSM8K servido, sin ganancia de velocidad frente a esta variante.

## Capacidades

- Generación de texto conversacional en árabe e inglés, con plantilla de chat que incluye campo de razonamiento del asistente (etiquetas think).
- Razonamiento de sentido común y conocimiento general (evaluado en MMLU y ArabicMMLU).
- Razonamiento matemático de varios pasos (evaluado en GSM8K).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistentes conversacionales en árabe: el modelo está entrenado y calibrado con texto árabe de instrucciones, y conserva la precisión del BF16 en ArabicMMLU (61,81 frente a 61,56), por lo que sirve para atención al usuario en ese idioma con una huella de memoria reducida.
- Servicio de chat bilingüe árabe-inglés en vLLM: con el kernel weight-only FP4 de vLLM sobre GPU Blackwell se obtiene 1,78x de throughput en un stream y 1,58x con 32 concurrentes, lo que permite atender más peticiones por GPU.
- Despliegue en hardware con memoria limitada: el fichero de 4,69 GB frente a 10,12 GB del BF16 facilita alojar el modelo en GPUs de gama media o compartir GPU entre varias instancias.
- Resolución de problemas matemáticos de enunciado: con 79,23 de exact match en GSM8K, es adecuado para tutores o asistentes educativos que resuelvan ejercicios paso a paso.
- Generación de contenido y resúmenes en árabe: la baja divergencia KL en árabe (0,048) y el 91,4% de coincidencia en el token top respecto a BF16 indican que la distribución de salida se mantiene fiel para generación abierta.
- Prototipado e investigación sobre cuantización: al publicarse las recetas, métricas de KL y comparativas de calibración, sirve como referencia para estudiar el impacto de NVFP4A16 en modelos multilingües.
- Integración en pipelines de transformers: se carga con la librería transformers más compressed-tensors, lo que permite incorporarlo a flujos existentes de generación de texto sin cambiar de framework.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), con BF16 como referencia y lm-evaluation-harness 0.4.13:

| Benchmark | BF16 | Este checkpoint | Cambio | Test de McNemar |
|---|---:|---:|---:|---|
| ArabicMMLU, accuracy (14.455 preguntas) | 61,56 | 61,81 | +0,25 | 675 perdidas, 712 ganadas, p = 0,33 |
| GSM8K, exact match (1.319 problemas) | 79,45 | 79,23 | -0,22 | 79 perdidas, 76 ganadas, p = 0,87 |
| MMLU, accuracy (14.042 preguntas) | 68,28 | 64,28 | -4,00 | 1.024 perdidas, 462 ganadas, p = 4e-49 |
| WikiText-2, perplejidad (131.072 tokens) | 11,67 | 12,21 | +0,54 | - |

Divergencia KL frente a BF16 (distribución completa del siguiente token, teacher-forced, ventanas de 1.024 tokens):

| Texto | Tokens | KL media | KL percentil 99 | Mismo token top que BF16 |
|---|---:|---:|---:|---:|
| WikiText-2 test (inglés) | 131.072 | 0,047 | 0,37 | 88,9% |
| Chat en inglés (`ultrachat_200k`, test_sft, 256 conversaciones) | 238.748 | 0,061 | 0,85 | 90,9% |
| Árabe (`arbml/CIDAR`, 256 pares desde la fila 9.000) | 64.040 | 0,048 | 0,81 | 91,4% |

Comparativa de receta de calibración (mismo proceso, solo cambia el texto de calibración):

| Calibración | MMLU | ArabicMMLU | GSM8K | KL wiki inglés | KL árabe |
|---|---:|---:|---:|---:|---:|
| BF16 referencia | 68,28 | 61,56 | 79,45 | 0 | 0 |
| Mitad árabe, mitad inglés (este checkpoint) | 64,28 | 61,81 | 79,23 | 0,047 | 0,048 |
| Solo inglés (no publicada) | 66,16 | 59,32 | 78,92 | 0,046 | 0,059 |

Rendimiento en vLLM 0.34.0 sobre GPU Blackwell (compute capability 12.0), kernel `MarlinNvFp4LinearKernel`:

| Métrica | BF16 | Este checkpoint |
|---|---:|---:|
| GSM8K vía API de completions (flexible-extract) | 79,38 | 78,77 |
| Throughput, un stream | 1,00x | 1,78x |
| Throughput, 8 concurrentes | 1,00x | 1,75x |
| Throughput, 32 concurrentes | 1,00x | 1,58x |

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 5 GB solo para pesos en FP4; con caché KV y overhead de servicio, prever al menos 8-10 GB según longitud de contexto y concurrencia.
- GPU recomendadas: GPUs Blackwell para aprovechar el kernel weight-only FP4 de vLLM; el autor probó en una estación de trabajo con compute capability 12.0. En arquitecturas anteriores el kernel NVFP4 puede no estar disponible y el rendimiento no será el reportado.
- Cabe en GPU de consumo: sí, por tamaño de pesos (unos 5 GB) es viable en tarjetas con 8 GB o más, siempre que el backend soporte el esquema compressed-tensors NVFP4A16.
- Opciones de despliegue: vLLM (`vllm serve PureTensorAI/Jais-3-3.7B-NVFP4A16 --trust-remote-code`) y transformers con `compressed-tensors` instalado. Soporte en llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: 1,78x en un stream, 1,75x con 8 concurrentes y 1,58x con 32 concurrentes frente a BF16, medido con generaciones greedy de 256 tokens fijos; variará en otro hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | MMLU | ArabicMMLU | GSM8K | Licencia |
|---|---|---:|---|---:|---:|---:|---|
| Jais-3-3.7B-NVFP4A16 (este) | 5,06 B | NVFP4A16 (W4A16) | no disponible | 64,28 | 61,81 | 79,23 | Apache 2.0 |
| inception42/Jais-3-3.7B (BF16) | 5,06 B | BF16 | no disponible | 68,28 | 61,56 | 79,45 | Apache 2.0 |

No se dispone en la información proporcionada de datos de otros modelos comparables de la misma categoría (tamaño o tarea) para ampliar la tabla.

## Limitaciones y advertencias

- Pérdida de calidad en inglés: MMLU cae 4,00 puntos frente a BF16 con significación estadística (p = 4e-49); no es ruido de medición.
- La calibración mezcla árabe e inglés; el autor reconoce que las métricas KL de chat y árabe son favorables porque esos conjuntos comparten familia con los datos de calibración.
- Variabilidad entre builds: una segunda construcción con filas de calibración distintas dio 66,44 en MMLU, 60,83 en ArabicMMLU y 78,24 en GSM8K, por lo que las cifras exactas pueden oscilar entre ejecuciones.
- Riesgo de alucinación: no se documenta en la información proporcionada; aplican los riesgos habituales de un modelo de 5B parámetros.
- Sesgos conocidos: no documentados en la información proporcionada.
- Limitaciones de idioma: solo árabe e inglés declarados; el rendimiento en otras lenguas no está evaluado.
- Licencia Apache 2.0 permite uso comercial, pero es una publicación de prueba de un tercero no afiliado a los autores del modelo base; conviene validar el checkpoint en el dominio propio antes de producción.
- Requiere `--trust-remote-code` y la librería `compressed-tensors`; el soporte de NVFP4A16 depende del backend y de la generación de GPU.
- La plantilla de chat exige un campo de razonamiento en los turnos del asistente; hay que gestionarlo correctamente en la integración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PureTensorAI/Jais-3-3.7B-NVFP4A16
- Modelo base: https://huggingface.co/inception42/Jais-3-3.7B
- Dataset de calibración árabe: https://huggingface.co/datasets/arbml/CIDAR
- Dataset de calibración inglés: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset de evaluación de chat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Referencia arXiv citada en los tags: arxiv:2611.10224 (no verificada en la información proporcionada)
