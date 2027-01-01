# netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit

## Resumen

Qwen4-35B-A3B-LayerFit-MLX-4bit es una cuantizacion de 4 bits, empaquetada para Apple Silicon sobre la libreria MLX, del modelo Qwen4-35B-A3B desarrollado por el equipo Qwen de Alibaba. Se trata de un modelo de mezcla de expertos (MoE) multimodal de tipo vision-lenguaje, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, acompanado por una tabla de embeddings de n-gramas de 20B y una cabeza MTP (multi-token prediction) nativa.

La relevancia de esta variante concreta radica en su estrategia de cuantizacion LayerFit, que asigna 8 bits a las rutas siempre activas (proyecciones de atencion y atencion lineal, expertos compartidos, mezcladores de hiperconexion y proyecciones clave/valor de n-gramas), 6 bits a la cabeza de salida y 4 bits a los expertos enrutados, que concentran la mayor parte de los parametros y de los que solo 8 de 256 se ejecutan por token. El resultado son 35,2 GB de pesos en 7 shards (safetensors) con una fidelidad medida del 90,3 % de acuerdo top-1 en texto y codigo y del 94,2 % en respuestas de chat frente al modelo BF16 original.

El repositorio lo publica NetProjects, no esta afiliado a Alibaba y conserva los ficheros originales de tokenizer y processor. Incluye soporte de entrada de imagen, tool calling y la cabeza MTP, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts multimodal (vision-lenguaje) con atencion lineal, hiperconexiones, tabla de embeddings de n-gramas y cabeza MTP; runtime MLX |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B, mas 20B de embedding de n-gramas y cabeza MTP nativa) |
| Parametros activos | 3B (8 de 256 expertos enrutados por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LayerFit 4-bit: rutas siempre activas a 8-bit, cabeza de salida a 6-bit, expertos enrutados a 4-bit (grupo 64), tabla de n-gramas affine 4-bit (grupo 32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en 7 shards (35,2 GB), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos, que combina capas de atencion estandar con atencion lineal, mezcladores de hiperconexion (hyper-connection mixers) y una cabeza de prediccion multi-token (MTP) nativa. Ademas integra un modulo de embedding de n-gramas de 20B parametros (PLE: n-gram key/value projections), lo que eleva el total de parametros almacenados muy por encima de los 35B nominales del backbone. El pipeline declarado es `image-text-to-text`, por lo que acepta imagenes junto con texto y genera texto.

Esta variante concreta no ha sido reentrenada: es una cuantizacion derivada de la revision upstream `849378c8db0d4537b7c6731738147378729d8920` de `Qwen/Qwen4-35B-A3B`. La calibracion de LayerFit se realizo con 1.024 muestras x 512 tokens recogidas sobre los pesos BF16 originales, capa a capa, y redondeo guiado por matriz de importancia. La herramienta empleada fue oMLX 0.8.5 (`oq`, modo enhanced, calibracion en streaming). La cabeza MTP se actualizo el 8 de diciembre de 2026 con los pesos publicados por Qwen el 7 de diciembre; los pesos principales no cambiaron. No se dispone de informacion sobre dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento.
- Procesamiento de imagenes y respuesta a preguntas visuales (`image-text-to-text`, con `--image` en MLX-VLM).
- Tool calling / function calling estructurado: el paquete fue validado con una llamada a herramienta estructurada y el uso del resultado devuelto.
- Prediccion multi-token (MTP) nativa para decodificacion acelerada o especulativa.
- Soporte de entrada multimodal combinada texto + imagen.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible.
- Audio: no disponible.

## Casos de uso

- Asistente local en Mac para analisis de imagenes: el modelo puede recibir una captura o foto y responder preguntas sobre ella mediante MLX-VLM; es adecuado porque el build incluye el proyector de imagen y funciona 100 % en local en Apple Silicon.
- Automatizacion con herramientas en escritorio: la validacion de tool calling estructurado permite integrarlo en flujos que consultan APIs o ejecutan acciones en el Mac sin enviar datos a la nube.
- Generacion de codigo asistida en equipos de desarrollo con hardware de Apple: el 90,3 % de acuerdo top-1 con el BF16 en texto y codigo indica que la cuantizacion 4-bit conserva calidad util para autocompletado y explicacion de codigo.
- Chat de soporte con contexto visual: con pipeline image-text-to-text, puede atender consultas de usuario adjuntando capturas de error o pantallas de producto; conviene validar el alcance real del contexto antes de fijar el tamano de la conversacion, dado que la longitud de contexto no esta publicada.
- Prototipado de agentes multi-paso con MTP: la cabeza MTP nativa permite explorar decodificacion especulativa y generacion mas rapida en tareas de razonamiento encadenado.
- Inferencia en Macs con poca memoria mediante offload: oMLX 0.8.5 permite mantener la tabla de n-gramas de 12,8 GB en SSD y solo una fraccion de expertos residentes en memoria (`moe_expert_offload_resident_fraction: 0.25`), lo que habilita ejecutar el modelo en equipos con limites de memoria mas bajos a cambio de velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad de la cuantizacion frente al modelo BF16 original:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto plano y codigo (24 ventanas) | 7.488 | 90,3 % | 0,046 |
| Respuestas de chat (12 prompts) | 451 | 94,2 % | 0,076 |

Adicionalmente, con el hermano de 3-bit y offload al 25 % en un M5 Max con limite de memoria MLX de 10 GB, el pico fue de 6,8 GB sin cambios de calidad. Para este build 4-bit el autor indica que necesita "algo mas" de memoria, sin cifra concreta.

## Requisitos de hardware

- Vram/memoria unificada: pesos de 35,2 GB en 7 shards; con MLX-VLM la tabla de n-gramas se mantiene en memoria, por lo que el uso real es superior a los 35,2 GB.
- GPU recomendadas: exclusivamente Apple Silicon (requisito del runtime MLX). No hay soporte documentado para A100, H100 ni RTX 4090 en este repositorio; para CUDA existen builds GGUF alternativos del mismo autor.
- Cabe en consumer GPU: si, en Macs con memoria unificada suficiente (por encima de ~40 GB para evitar offload); en Macs mas pequenos es necesario el offload de n-gramas a SSD y de expertos descrito abajo.
- Opciones de despliegue: MLX-VLM >= 0.8.6 (recomendado para Macs con memoria suficiente), oMLX 0.8.5 con runtime Qwen4 o el runner incluido `run_qwen4.py` (decodificacion greedy, una peticion a la vez), y configuración de offload `qwen4_ple_ssd_offload`, `moe_expert_offload_enabled`, `moe_expert_offload_resident_fraction`.
- Latencia y throughput: no disponibles en cifras concretas; el autor advierte que el offload intercambia calidad constante por perdida de velocidad.
- Dependencias auxiliares documentadas: `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0`, `torchvision==0.29.2` para el runner offline.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LayerFit-MLX-4bit (este) | 35B (3B activos) + 20B n-gram | no disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face (691 descargas) |
| Qwen4-35B-A3B-LayerFit-MLX-5bit | 35B (3B activos) | no disponible | MLX safetensors 5-bit | Apache 2.0 | Hugging Face (mismo autor) |
| Qwen4-35B-A3B-LayerFit-MLX-8bit | 35B (3B activos) | no disponible | MLX safetensors 8-bit | Apache 2.0 | Hugging Face (mismo autor) |
| Qwen4-35B-A3B-GGUF | 35B (3B activos) | no disponible | GGUF, 9 tamanos (IQ2_M a Q8_0) | Apache 2.0 | Hugging Face (mismo autor) |

No se han encontrado en la informacion disponible modelos comparables de terceros con datos de rendimiento para establecer una comparativa numerica; solo se dispone de los builds hermanos del mismo autor y del modelo base Qwen4-35B-A3B BF16.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce divergencia respecto al BF16: el acuerdo top-1 es del 90,3 % en texto/codigo y 94,2 % en chat, lo que implica que alrededor del 6-10 % de las predicciones cambian; no es aceptable para tareas de alta precision sin validacion.
- La longitud de contexto y los idiomas soportados no estan publicados, por lo que no se puede dimensionar conversaciones largas ni garantizar cobertura multilingue.
- Exclusivo de Apple Silicon: no funciona en GPU CUDA ni ROCm; para esos entornos hay que usar los builds GGUF del mismo autor.
- El offload de n-gramas a SSD y de expertos reduce drasticamente la velocidad; no es apto para cargas interactivas de baja latencia en Macs con poca memoria.
- El runner offline `run_qwen4.py` solo hace decodificacion greedy y una peticion a la vez; para concurrencia hay que usar oMLX.
- Riesgo de alucinacion propio de un modelo de 3B activos, agravado por la cuantizacion; debe validarse en produccion.
- La cabeza MTP se actualizo por separado (8 de diciembre de 2026) con pesos de Qwen del 7 de diciembre; conviene verificar la coherencia con los pesos principales en caso de usarla para decodificacion especulativa.
- La licencia Apache 2.0 permite uso comercial con atribucion; no obstante, NetProjects no esta afiliado a Alibaba y el soporte de este build depende del autor.
- Los resultados de fidelidad se midieron con 7.488 posiciones (texto) y 451 posiciones (chat): muestras pequenas que no cubren dominios especializados.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de pesos MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb952
- Build 5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Build 6-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Build 2.5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- Build GGUF (llama.cpp): https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
