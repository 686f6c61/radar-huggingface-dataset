# Xylolabs/gemma-4-E2B-it-GGUF

## Resumen

Gemma 4 E2B IT GGUF es una cuantización en formato GGUF del modelo instructivo google/gemma-4-E2B-it, publicada por Xylolabs. El modelo base es un transformer de Google con 4.647.450.147 parámetros totales (aproximadamente 4,65 mil millones), orientado a generación de texto conversacional y ajustado con instrucciones (sufijo IT). Esta versión GGUF permite ejecutar el modelo con llama.cpp sobre CUDA, Metal o CPU, lo que facilita su despliegue en hardware de consumo y en entornos sin infraestructura de GPU dedicada.

La relevancia de esta ficha radica en que Xylolabs no se limita a convertir pesos: publica una matriz de cuantización propia (`gemma-4-E2B-it.imatrix`) y una tabla comparativa de precisión frente a cuantizaciones de Unsloth, con métricas de divergencia KL y top-1 sobre WikiText-2, un corpus de chat y un conjunto held-out. Los datos muestran que sus cuantizaciones Q4_K_M y superiores conservan una fidelidad alta respecto a BF16, mientras que las cuantizaciones agresivas de 2-3 bits pierden decenas de puntos de top-1.

El modelo se distribuye bajo licencia Apache 2.0, declara soporte de inglés y coreano, y está etiquetado como compatible con endpoints. El repositorio ocupa 21,6 GB e incluye siete archivos GGUF desde Q2_K (2,33 GB) hasta Q6_K (4,38 GB), además de la imatrix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-E2B-it); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K segun la tabla de hardware del autor; el ejemplo de llama-cli usa `-c 8192` |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_M, Q2_K (con imatrix propia) |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base google/gemma-4-E2B-it: no se especifica si emplea atención completa, atención lineal, mezcla de expertos u otra variante, ni el número de capas, dimensión oculta o cabezas de atención. Lo que sí se conoce es que se trata de un transformer de aproximadamente 4,65 mil millones de parámetros en precisión completa, y que la versión IT ha pasado por un ajuste instructivo (los detalles de dicho ajuste, como el uso de RLHF o DPO, no están disponibles).

La aportación técnica de esta ficha es el proceso de cuantización. Xylolabs genera una importance matrix (`gemma-4-E2B-it.imatrix`, 5,66 MB) y la emplea para producir cuantizaciones K-quant e I-quant. El autor documenta la fidelidad de cada variante frente a BF16 mediante divergencia KL y precisión top-1 en tres conjuntos: WikiText-2, un corpus de chat y un conjunto held-out. Además, la model card menciona un modo de pensamiento (`enable_thinking`) que puede desactivarse pasando `--chat-template-kwargs '{"enable_thinking":false}'` a llama.cpp, lo que sugiere que el modelo base incorpora una fase de razonamiento opcional en la plantilla de chat.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat compatible con llama.cpp (`--jinja`).
- Modo de razonamiento opcional (`enable_thinking`), desactivable para respuestas directas.
- Capacidades multilingües limitadas a inglés y coreano según los metadatos del modelo.
- Ejecución en CPU, CUDA y Metal mediante llama.cpp, con soporte de `llama-cli` y `llama-server`.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno en inglés o coreano con llama-server, aprovechando la plantilla de chat integrada y un contexto configurable de hasta 128K según el autor.
- Despliegue en estaciones de trabajo sin GPU dedicada: con el archivo Q4_K_M (3,11 GB) puede ejecutarse en CPU mediante llama.cpp, lo que permite prototipar asistentes en portátiles convencionales.
- Inferencia en GPU de consumo: el archivo Q6_K (4,38 GB) cabe holgadamente en una RTX 4090 o RTX 3090 de 24 GB, según la tabla de hardware del autor, dejando espacio para contexto largo.
- Servicio de generación de texto en el borde: el tamaño reducido de IQ3_M (2,37 GB) permite empaquetar el modelo en dispositivos con memoria limitada, aceptando la pérdida de precisión documentada (top-1 de 88,2 % en WikiText-2 frente a BF16).
- Evaluación comparativa de cuantizaciones: los datos de KL y top-1 publicados permiten seleccionar el archivo adecuado para un presupuesto de memoria concreto antes de desplegar.
- Respuestas directas de baja latencia: desactivando el modo de pensamiento con `enable_thinking:false`, el modelo evita la fase de razonamiento y responde de forma inmediata, adecuado para tareas de clasificación o respuestas breves.
- Integración en pipelines con llama-server: la compatibilidad con endpoints y la API HTTP de llama-server permiten exponer el modelo como servicio interno para tareas de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de fidelidad de cuantización frente a BF16, que se reproducen a continuación para los archivos propios de Xylolabs:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 2,325 GB | 0,110754 | 87,946 % | 0,086295 | 91,814 % | 0,112531 | 89,471 % |
| IQ3_M | 2,373 GB | 0,099355 | 88,196 % | 0,076995 | 92,255 % | 0,099136 | 90,275 % |
| IQ4_XS | 2,983 GB | 0,033687 | 93,103 % | 0,024051 | 95,608 % | 0,029111 | 94,657 % |
| Q4_K_S | 3,044 GB | 0,029542 | 93,706 % | 0,019518 | 96,284 % | 0,024407 | 95,118 % |
| Q4_K_M | 3,107 GB | 0,025646 | 94,147 % | 0,016835 | 96,225 % | 0,020722 | 95,569 % |
| Q5_K_M | 3,356 GB | 0,014401 | 95,515 % | 0,011227 | 97,118 % | 0,013787 | 96,382 % |
| Q6_K | 4,384 GB | 0,008152 | 96,760 % | 0,005417 | 98,049 % | 0,007210 | 97,422 % |

El autor incluye además una comparación con cuantizaciones de Unsloth del mismo modelo base. En esa tabla, por ejemplo, Unsloth Q4_K_M (3,107 GB) obtiene un top-1 de 84,961 % en WikiText-2 frente al 94,147 % de la Q4_K_M de Xylolabs, y Unsloth IQ2_M cae hasta un 59,971 % de top-1. Estos datos son los reportados por el autor y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,3 GB (Q2_K) y 4,4 GB (Q6_K) solo para los pesos; el contexto adicional consume memoria según la longitud configurada.
- GPU recomendadas por el autor: RTX 4090, RTX 3090 y RTX 5090 con Q6_K y contexto de 128K; RTX 6000 Ada, H100, RTX PRO 6000 Blackwell, DGX Spark y Mac Studio M5 Max también aparecen en la tabla con Q6_K.
- Cabe en GPU de consumo: sí, cualquier archivo GGUF del repositorio cabe en GPUs de 8 GB o más; Q2_K e IQ3_M caben incluso en tarjetas de 4 GB.
- Opciones de despliegue: llama.cpp (versión b12531 o posterior), con `llama-cli` y `llama-server`; el autor no menciona vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Xylolabs gemma-4-E2B-it-GGUF | 4,65 B | 128K (segun autor) | Apache 2.0 | GGUF | Cuantizaciones propias con imatrix y tabla de fidelidad frente a BF16 |
| google/gemma-4-E2B-it | 4,65 B | no disponible | no disponible en la informacion | safetensors | Modelo base de referencia en BF16 |
| Cuantizaciones Unsloth de gemma-4-E2B-it | 4,65 B | no disponible | no disponible en la informacion | GGUF | Mismo modelo base; el autor reporta menor top-1 que sus propias cuantizaciones en tamanos equivalentes |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Idiomas: solo se declaran inglés y coreano; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Cuantizaciones agresivas: Q2_K e IQ3_M pierden precisión de forma notable (top-1 de 87,9 % y 88,2 % en WikiText-2, con KL de 0,11 y 0,099), por lo que no son adecuadas para tareas sensibles a la exactitud.
- Riesgo de alucinación: no se documenta en la información disponible, pero es inherente a los modelos generativos de este tamaño.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-E2B-it, cuya licencia no se detalla en la información disponible.
- Dependencia de versión: requiere llama.cpp b12531 o posterior; versiones anteriores pueden no cargar correctamente la plantilla de chat o el modo de pensamiento.
- Los datos de fidelidad de cuantización proceden del propio autor y no se han verificado de forma independiente.
- El tag `endpoints_compatible` sugiere compatibilidad con endpoints, pero no se detallan los requisitos exactos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Código de llama.cpp (commit referenciado): https://github.com/ggml-org/llama.cpp/tree/e4b620af19f02960dea7a3a81de7c5805aa3a333
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Gráfico de divergencia KL: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfico de precisión top-1: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF/blob/main/LICENSE
