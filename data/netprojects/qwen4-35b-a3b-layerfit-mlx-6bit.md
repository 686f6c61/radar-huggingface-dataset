# netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit

## Resumen

Qwen4-35B-A3B-LayerFit-MLX-6bit es una compilacion cuantizada a 6 bits del modelo Qwen4-35B-A3B del equipo Qwen (Alibaba Group), empaquetada por NetProjects para su ejecucion nativa en Apple Silicon mediante la libreria MLX. El modelo original es un mixture-of-experts (MoE) multimodal de tipo vision-lenguaje con 35B parametros nominales, 3B parametros activos por token, una tabla de embeddings n-gram de 20B parametros y una cabeza MTP (multi-token prediction) nativa. Esta version concreta ocupa 48,7 GB en 10 shards e incluye pesos de texto, entrada de imagen, tool calling y la cabeza MTP.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran tamano en hardware de Apple Silicon con una fidelidad medida frente al modelo BF16 original: 92,9% de acuerdo top-1 en texto y codigo, y 94,5% en respuestas de chat, con KL medio de 0,022 y 0,043 respectivamente. Es una de las pocas builds MLX publicadas para Qwen4 con soporte de vision, herramientas y decodificacion especulativa via MTP.

El autor (NetProjects) no esta afiliado a Alibaba ni al equipo Qwen; se trata de una derivacion cuantizada bajo licencia Apache 2.0. La build se actualizo el 8 de diciembre de 2026 para incorporar los nuevos pesos MTP que Qwen publico el 7 de diciembre, manteniendo intactos los pesos principales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal vision-lenguaje, con atencion lineal y cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); 35B nominales + 20B de embedding n-gram |
| Parametros activos | 3B por token (8 de 256 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (LayerFit: 8 bits en rutas always-on, 6 bits en expertos enrutados con grupo 64, tabla n-gram afine 6 bits con grupo 32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 10 shards, 48,7 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal que combina atencion estandar y atencion lineal, con hiper-conexiones (hyper-connection mixers), una tabla de embeddings n-gram de 20B parametros y una cabeza MTP nativa para decodificacion especulativa. Solo 8 de los 256 expertos enrutados se activan por token, lo que reduce el coste computacional a 3B parametros activos pese a los 35B nominales. La entrada acepta texto e imagenes (pipeline image-text-to-text), y el modelo soporta tool calling.

Sobre el entrenamiento del modelo base no se dispone de informacion en la documentacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF/DPO). La cuantizacion LayerFit aplicada por NetProjects asigna 8 bits a las rutas sensibles (proyecciones de atencion y atencion lineal, expertos compartidos, mixers de hiper-conexion, proyecciones key/value n-gram, tabla de embeddings y cabeza de salida) y 6 bits a los expertos enrutados. El redondeo usa matrices de importancia calibradas con 1.024 muestras de 512 tokens sobre los pesos BF16 originales, capa a capa. La tabla n-gram de 17,9 GB se cuantiza a 6 bits afine (grupo 32) y puede mapearse en memoria. La build se genero con oMLX 0.8.5 (modo enhanced, calibracion por streaming).

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno.
- Entrada de imagen (vision-lenguaje): responde preguntas sobre imagenes, por ejemplo identificar formas o colores.
- Tool calling / function calling estructurado, con uso del resultado de la herramienta.
- Decodificacion especulativa mediante cabeza MTP (multi-token prediction).
- Capacidades de codigo y generacion de texto tecnico (evaluadas en el conjunto de fidelidad).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no confirmado en la informacion disponible.
- Audio: no soportado segun la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede mantener conversaciones multi-turno con contexto amplio en Apple Silicon, sirviendose de oMLX como servidor y de la cabeza MTP para acelerar la generacion.
- Analisis de imagenes en local: preguntas sobre capturas, diagramas o fotografias sin enviar datos a la nube, aprovechando la entrada vision-lenguaje y el pipeline image-text-to-text.
- Automatizacion con herramientas: integracion en flujos donde el modelo invoca funciones externas (APIs, calculadoras, consultas a bases de datos) y consume sus resultados, validado en la propia model card.
- Generacion de codigo asistida en estaciones de trabajo Apple: la fidelidad del 92,9% en texto y codigo frente a BF16 permite usar la build para autocompletado y refactorizacion local.
- Prototipado de agentes multi-paso: la combinacion de tool calling y decodificacion especulativa via MTP facilita bucles de razonamiento con varias llamadas encadenadas.
- Despliegue en Macs con poca memoria: mediante las opciones de offload de oMLX (tabla n-gram en SSD y expertos enrutados parcialmente residentes), se puede ejecutar en equipos con menos RAM a costa de velocidad.
- Investigacion y evaluacion de cuantizacion: la build sirve como referencia para medir el impacto de LayerFit 6-bit frente a BF16 en tareas de texto, codigo y chat.

## Benchmarks y rendimiento

Fidelidad medida el 4 de diciembre de 2026 frente a los pesos BF16 originales, con los mismos token ids en ambos lados:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL medio (top-64) |
|---|---|---|---|
| Texto y codigo (24 ventanas) | 7.488 | 92,9% | 0,022 |
| Respuestas de chat (12 prompts) | 451 | 94,5% | 0,043 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 48,7 GB de pesos en 6 bits; el pico real depende de la longitud de contexto y del backend. Con offload parcial (25% de expertos residentes) medido en la build hermana de 3 bits sobre M5 Max con limite MLX de 10 GB, el pico fue de 6,8 GB; esta build de 6 bits requiere mas memoria.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; el modelo esta disenado para MLX, no para CUDA.
- Cabe en consumer GPU: si, en Macs con memoria unificada amplia; no esta pensado para GPUs NVIDIA consumer.
- Opciones de despliegue: oMLX 0.8.5 (Homebrew, runtime Qwen4 incluido), runner offline `run_qwen4.py` incluido en el repo (decodificacion greedy, una peticion a la vez). No compatible con `mlx-lm` / `mlx-vlm` estandar segun la model card. Existe una build GGUF separada para llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LayerFit-MLX-6bit | 56,8B totales / 3B activos | no disponible | 92,9% top-1 vs BF16 (texto/codigo) | apache-2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B (BF16 original) | 35B + 20B n-gram / 3B activos | no disponible | referencia BF16 | apache-2.0 | HF, varios backends |
| Qwen4-35B-A3B-LayerFit-MLX-4bit | no disponible | no disponible | no disponible | apache-2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B-LayerFit-MLX-8bit | no disponible | no disponible | no disponible | apache-2.0 | MLX, Apple Silicon |

## Limitaciones y advertencias

- No es un modelo original: es una cuantizacion a 6 bits; la fidelidad frente a BF16 es alta pero no perfecta (92,9% top-1 en texto/codigo, 94,5% en chat).
- Requiere el runtime Qwen4 incluido en oMLX 0.8.5; no funciona con `mlx-lm` / `mlx-vlm` estandar segun la model card.
- El runner offline incluido solo hace decodificacion greedy y una peticion a la vez; para servirlo en produccion hay que usar oMLX.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones adicionales.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Longitud de contexto: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no esta afiliado a Alibaba ni al equipo Qwen; la atribucion debe mantenerse.
- En Macs con poca memoria hay que recurrir a offload de la tabla n-gram a SSD y de expertos enrutados, lo que reduce la velocidad.
- La cabeza MTP se actualizo el 8 de diciembre de 2026; versiones anteriores pueden tener pesos MTP desactualizados.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb952
- Build 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Build 5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Build 2.5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
