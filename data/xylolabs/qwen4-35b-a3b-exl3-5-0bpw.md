# Xylolabs/Qwen4-35B-A3B-EXL3-5.0bpw

## Resumen

Qwen4-35B-A3B-EXL3-5.0bpw es una cuantización en formato EXL3 (5,0 bits por peso) del modelo MoE Qwen4-35B-A3B, desarrollada por Xylolabs para su uso con ExLlamaV3 y TabbyAPI. El modelo base es un transformer híbrido de atención lineal y atención dispersa con arquitectura MoE, 35.000 millones de parámetros totales y 3.000 millones de parámetros activos por token, y mantiene tanto la torre de visión como la cabeza de predicción multi-token (MTP). Esta cuantización concreta está pensada para tarjetas de 32 GB de VRAM y ofrece, según el autor, la mayor precisión de sus tres tamaños publicados.

La relevancia de esta ficha radica en que combina un modelo multimodal de última generación con una cuantización de precisión intermedia (5,0 bpw) que reduce el consumo de memoria a 23,2 GiB en 4.096 tokens de contexto, con una divergencia KL media de 0,0247 respecto a BF16 y un top-1 del 93,93 % en texto reservado. Frente a cuantizaciones GGUF de tamaño similar (Q4_K_M: 22,7 GiB, KL 0,0423), la versión EXL3 5,0 bpw mejora la fidelidad al modelo original a cambio de un mayor tamaño en disco (45,55 GB frente a 35,76 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención lineal + atención dispersa) con embeddings n-gram y cabeza MTP |
| Parametros totales | 35B (metadatos del Hub: 12.367.027.840 parámetros en pesos) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1.000.000 tokens nativos en el modelo base; la guía de despliegue de esta cuantización usa 32.768 tokens |
| Tipos de cuantizacion | EXL3 5,0 bits por peso (variantes del mismo autor: EXL3 4,0 bpw y 3,0 bpw; GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ4_NL, IQ3_S) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3), librería exllamav3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token. Su arquitectura combina atención lineal con atención dispersa, lo que reduce el coste de inferencia en secuencias largas y disminuye drásticamente el espacio del caché KV, permitiendo una ventana de contexto nativa de 1.000.000 de tokens. Además, incorpora embeddings n-gram para mejorar la calidad sin aumentar el cómputo ni la memoria del acelerador, y una cabeza de predicción multi-token (MTP) que acelera la generación. La cuantización de Xylolabs conserva la torre de visión y la cabeza MTP del modelo original.

Los detalles cuantitativos del entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. Sí se indica que la versión MTP se actualizó el 2026/12/07 sin modificar los pesos principales del modelo. El proceso de cuantización es EXL3, con un tamaño de 5,0 bits por peso y un repo de 45,6 GB; el autor publica tablas de precisión frente a BF16 (divergencia KL media y top-1 en texto reservado) para cada variante.

## Capacidades

- Generación de texto y razonamiento en modo conversacional y agente.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`), con torre de visión incluida.
- Predicción multi-token (MTP) para acelerar la generación.
- Modo de razonamiento con etiquetas think, desactivable mediante `enable_thinking: false`.
- Soporte de contextos muy largos (hasta 1.000.000 de tokens nativos en el modelo base; 32.768 configurados en la guía de despliegue).
- Capacidades de agente de largo horizonte, según la documentación de la serie Qwen4.
- No se detallan en la información disponible capacidades de tool calling, función calling ni idiomas soportados.

## Casos de uso

- Despliegue local multimodal en una GPU de 32 GB: el modelo ocupa 23,2 GiB a 4.096 tokens de contexto, por lo que cabe en tarjetas como la RTX 3090/4090 de 24 GB (con margen justo) o en gamas profesionales de 32 GB, con torre de visión operativa para tareas de imagen y texto.
- Asistencia de agente en servidor con TabbyAPI: la guía oficial indica 24,2 GiB y 150 tokens/s a 32.768 tokens de contexto en una NVIDIA H200, lo que lo hace adecuado para agentes con contexto medio-alto en un único acelerador.
- Atención al cliente multi-turno: combina contexto de trabajo de 32.768 tokens y modo de razonamiento desactivable, útil para respuestas rápidas en conversaciones largas.
- Generación de código y documentación técnica: el modelo base está orientado a usos de conocimiento y productividad; la cuantización conserva la fidelidad (KL 0,0247) necesaria para tareas de código e instrucciones.
- Análisis de imágenes con texto asociado (OCR, descripción, preguntas sobre capturas): la torre de visión permanece en la cuantización, lo que permite usos imagen-texto sin un modelo adicional.
- Prototipado de modelos MoE en entornos con VRAM limitada: permite probar la arquitectura Qwen4 con 3B de parámetros activos sin disponer de 80 GB por GPU.
- Evaluación de calidad de cuantizaciones: el autor publica KL y top-1 frente a BF16 para comparar con GGUF en distintos presupuestos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se aportan métricas de fidelidad de cuantización (divergencia KL media frente a BF16 y top-1 en texto reservado):

| Cuantizacion | Memoria GPU | Tamano | Mean KL | Top-1 |
|---|---:|---:|---:|---:|
| Xylolabs Q8_0 | 35,6 GiB | 60,82 GB | 0,0242 | 94,05 % |
| Xylolabs Q6_K | 28,4 GiB | 52,68 GB | 0,0259 | 93,73 % |
| Xylolabs Q5_K_M | 25,7 GiB | 42,96 GB | 0,0302 | 93,39 % |
| Xylolabs EXL3 5,0 bpw | 23,2 GiB | 45,55 GB | 0,0247 | 93,93 % |
| Xylolabs Q4_K_M | 22,7 GiB | 35,76 GB | 0,0423 | 91,85 % |
| ProCreations 4,5 bpw | 21,6 GiB | 38,95 GB | 0,0371 | 92,41 % |
| Xylolabs IQ4_NL | 20,7 GiB | 33,55 GB | 0,0484 | 91,07 % |
| Xylolabs EXL3 4,0 bpw | 19,3 GiB | 41,35 GB | 0,0401 | 92,12 % |
| Xylolabs Q3_K_M | 18,8 GiB | 31,44 GB | 0,0605 | 90,22 % |
| Xylolabs IQ3_S | 17,7 GiB | 30,36 GB | 0,0711 | 89,48 % |
| spiritbuun KFC-3,25bpw | 16,3 GiB | 37,87 GB | 0,0628 | 89,39 % |
| Xylolabs EXL3 3,0 bpw | 15,3 GiB | 37,14 GB | 0,0842 | 88,83 % |

Los datos de la tabla de memoria se miden a 4.096 tokens de contexto; en la guía de despliegue se indica que a 32.768 tokens la cuantización EXL3 5,0 bpw ocupa 24,2 GiB y alcanza 150 tokens/s en una NVIDIA H200.

## Requisitos de hardware

- VRAM estimada: 23,2 GiB a 4.096 tokens de contexto; 24,2 GiB a 32.768 tokens de contexto (incluye torre de visión). La tabla n-gram de 20,8 GB se lee de disco y no consume VRAM, por lo que se recomienda un SSD.
- GPU recomendadas: NVIDIA con 32 GB de memoria (por ejemplo, RTX A6000 o gamas profesionales de 32 GB) para operar con margen; gamas de 24 GB pueden funcionar si se reduce el contexto.
- Rendimiento medido: 150 tokens/s a 32.768 tokens de contexto en una NVIDIA H200, según el autor.
- Opciones de despliegue: TabbyAPI con ExLlamaV3 (versión concreta con commit `263a74089a418e02405573278d215287511dbe5d`). También existe versión equivalente en GGUF para llama.cpp/Ollama, aunque esta ficha se refiere solo a la cuantización EXL3.
- No se han publicado datos de latencia para GPU de consumo (RTX 4090, etc.) en la información disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar el rendimiento del modelo base Qwen4-35B-A3B con alternativas de la misma categoría (por ejemplo, otros MoE de 30-40B con 3B activos como Mixtral o similares) en la información proporcionada. La comparativa disponible es entre cuantizaciones del mismo modelo:

| Modelo | Memoria GPU | Tamano | Mean KL | Top-1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Xylolabs EXL3 5,0 bpw | 23,2 GiB | 45,55 GB | 0,0247 | 93,93 % | Apache-2.0 | Hugging Face (47 descargas) |
| Xylolabs Q4_K_M | 22,7 GiB | 35,76 GB | 0,0423 | 91,85 % | Apache-2.0 | Hugging Face |
| ProCreations 4,5 bpw | 21,6 GiB | 38,95 GB | 0,0371 | 92,41 % | no disponible | ModelScope |
| Xylolabs EXL3 4,0 bpw | 19,3 GiB | 41,35 GB | 0,0401 | 92,12 % | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- No hay información sobre sesgos conocidos en la información disponible.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; al ser una cuantización, la fidelidad medida (KL 0,0247) es ligeramente superior a la de Q8_0 (0,0242), lo que implica una degradación mínima frente al modelo original.
- Contexto: aunque el modelo base admite 1.000.000 de tokens, la guía de despliegue de esta cuantización configura 32.768 tokens; el uso de contextos mayores requiere más VRAM y no está cuantificado por el autor.
- Idiomas soportados: no disponibles en la información del modelo; conviene validar el rendimiento en castellano antes de producción.
- Restricciones de licencia: Apache-2.0, misma que el modelo original; uso comercial permitido con las condiciones estándar de Apache-2.0 (NOTICE incluido).
- Requiere NVIDIA GPU con 32 GB de memoria para operar con comodidad; la tabla n-gram de 20,8 GB se lee desde disco, por lo que un almacenamiento lento puede penalizar la latencia.
- El repositorio tiene muy pocas descargas (47) y 1 me gusta, por lo que la validación de la comunidad es escasa.
- La versión de TabbyAPI recomendada está fijada a un commit concreto; versiones posteriores pueden no ser compatibles sin cambios.
- El modelo base es multimodal y de gran tamaño; el uso de contexto largo y visión simultáneamente puede superar el presupuesto de 23-24 GiB.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-EXL3-5.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de despliegue del autor: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-exl3-5.0bpw/
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Cuantización alternativa ProCreations: https://modelscope.cn/models/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Cuantización alternativa spiritbuun: https://modelscope.cn/models/hf/spiritbuun-Qwen4-35B-A3B-EXL3-KFC-3.25bpw
