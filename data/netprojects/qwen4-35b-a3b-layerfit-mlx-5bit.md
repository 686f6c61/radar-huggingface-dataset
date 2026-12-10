# netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit

## Resumen

Qwen4-35B-A3B-LayerFit-MLX-5bit es una cuantizacion de 5 bits del modelo Qwen4-35B-A3B, un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba Group. Esta version concreta ha sido construida y empaquetada por NetProjects para su ejecucion en Apple Silicon mediante el framework MLX, e incorpora pesos cuantizados con una tecnica propietaria denominada LayerFit que asigna distintos niveles de precision segun la sensibilidad medida de cada componente.

El modelo base combina 35.000 millones de parametros con 3.000 millones activos por token, e incluye una tabla de embeddings n-gram de 20.000 millones de parametros y una cabeza MTP (multi-token prediction) nativa. La cuantizacion reduce el peso total a 41,9 GB distribuidos en 9 shards, manteniendo las rutas criticas en 8 bits y los expertos enrutados en 5 bits.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE vision-lenguaje de gran tamano en hardware de consumo Apple (Mac con chip M-series) sin necesidad de GPUs de datacenter, manteniendo una fidelidad alta respecto al modelo BF16 original: 92,1% de acuerdo top-1 en texto y codigo, y 95,6% en respuestas de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (atencion completa y atencion lineal), hiper-conexiones, tabla de embeddings n-gram y cabeza MTP |
| Parametros totales | 56.823.261.843 (incluye 20B de embeddings n-gram); el modelo base se denomina 35B-A3B |
| Parametros activos | 3B por token (8 de 256 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits LayerFit (rutas criticas a 8 bits, expertos enrutados a 5 bits grupo 64, tabla n-gram affine 5 bits grupo 32); existen variantes 2.5, 3, 4, 6 y 8 bits, y GGUF de IQ2_M a Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 9 shards; tambien disponible GGUF en otro repositorio |
| Tamano del repo | 87,5 GB |
| Peso de los pesos | 41,9 GB |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen4-35B-A3B (revision 849378c8db0d4537b7c6731738147378729d8920) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token: de los 256 expertos enrutados, solo 8 se ejecutan en cada paso. Incorpora ademas una tabla de embeddings n-gram de 20.000 millones de parametros (15,4 GB en esta cuantizacion) y una cabeza MTP (multi-token prediction) que permite decodificacion especulativa. La arquitectura incluye atencion completa junto con proyecciones de atencion lineal, hiper-conexiones (hyper-connection mixers) y proyecciones clave/valor para la tabla n-gram.

La cuantizacion LayerFit se realizo con oMLX 0.8.5 (herramienta `oq`, modo enhanced, calibracion en streaming) sobre los pesos BF16 originales. Se recogieron 1.024 muestras de calibracion de 512 tokens, capa a capa, para construir matrices de importancia que guian el redondeo. Las rutas siempre activas (proyecciones de atencion y atencion lineal, expertos compartidos, mezcladores de hiper-conexion, proyecciones clave/valor n-gram, tabla de embeddings y cabeza de salida) se mantienen en 8 bits, mientras que los expertos enrutados se cuantizan a 5 bits con grupo 64. La cabeza MTP se actualizo el 8 de diciembre de 2026 con los nuevos pesos publicados por Qwen el 7 de diciembre (commit e45bb95); los pesos principales no cambiaron.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno.
- Comprension de imagenes y respuesta a preguntas visuales (pipeline image-text-to-text).
- Generacion de codigo y respuesta a prompts de programacion.
- Tool calling / function calling estructurado: el paquete ha sido validado con una llamada a herramienta estructurada y con el uso del resultado devuelto por la herramienta.
- Capacidades de agente y razonamiento multi-paso, apoyadas por la cabeza MTP para decodificacion especulativa.
- Entrada multimodal: acepta imagenes junto con texto en el mismo prompt.
- Capacidades multilingues: no disponible (los idiomas no estan documentados en la informacion proporcionada).
- Modo thinking: no disponible (no se menciona en la model card).

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede mantener conversaciones multi-turno ejecutandose integramente en Apple Silicon mediante oMLX, sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Analisis de documentos con imagenes: al aceptar entrada image-text-to-text, permite responder preguntas sobre capturas, diagramas o formularios escaneados en local; el runner `run_qwen4.py` admite el flag `--image` para este flujo.
- Generacion de codigo en estaciones de trabajo Apple: con 92,1% de acuerdo top-1 frente a BF16 en texto y codigo, es viable para autocompletado, refactorizacion y generacion de tests en un Mac de gama alta.
- Automatizacion con tool calling: el modelo ha sido validado con llamadas a herramientas estructuradas y con el consumo de sus resultados, por lo que puede integrarse en pipelines de agentes que consulten APIs o ejecuten acciones.
- Prototipado de agentes multi-paso: la cabeza MTP y el soporte de razonamiento multi-paso permiten construir flujos de agente en local antes de desplegar en infraestructura mayor.
- Investigacion en cuantizacion: la disponibilidad de variantes de 2,5 a 8 bits y de la tecnica LayerFit permite comparar el impacto de la precision en la fidelidad (top-1 agreement y KL) sobre el mismo modelo base.
- Despliegue en Macs con memoria limitada: con `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` activados, la tabla n-gram puede residir en SSD y solo una fraccion de los expertos en memoria (por ejemplo, 25% de residencia), lo que permite ejecutar el modelo en equipos con menos RAM a costa de velocidad.

## Benchmarks y rendimiento

Fidelidad medida el 4 de diciembre de 2026 frente a los pesos BF16 originales, con los mismos token ids en ambos lados:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto plano y codigo (24 ventanas) | 7.488 | 92,1% | 0,027 |
| Respuestas de chat (12 prompts) | 451 | 95,6% | 0,054 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: los pesos ocupan 41,9 GB; se necesita memoria adicional para el contexto y el estado de inferencia, por lo que se recomienda un Mac con al menos 64 GB de memoria unificada.
- GPU: exclusivamente Apple Silicon (chips M-series); el modelo esta empaquetado para MLX y no esta pensado para GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: si, en Macs de gama alta (M-series Pro, Max y Ultra con 64 GB o mas). En equipos con menos memoria se puede recurrir al offload de la tabla n-gram a SSD y al offload parcial de expertos.
- Opciones de despliegue: oMLX 0.8.5 (instalacion via Homebrew, probada) o el runner offline incluido `run_qwen4.py` (decodificacion greedy, una peticion a la vez). El soporte de Qwen4 no esta aun en `mlx-lm` / `mlx-vlm` estandar. Para llama.cpp existe una version GGUF en el repositorio Qwen4-35B-A3B-GGUF.
- Latencia y throughput: no disponibles de forma numerica. La model card solo indica que el offload de expertos "trade is speed" (el intercambio es velocidad) y que en el hermano de 3 bits con 25% de residencia se usaron 6,8 GB en pico con calidad sin cambios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LayerFit-MLX-5bit (este) | 56,8B totales (3B activos) | no disponible | MLX safetensors, 41,9 GB | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-LayerFit-MLX-4bit | no disponible | no disponible | MLX | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-LayerFit-MLX-8bit | no disponible | no disponible | MLX | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-GGUF (IQ2_M a Q8_0) | mismo modelo base | no disponible | GGUF (llama.cpp) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B-A3B (mas 20B n-gram) | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento (benchmarks) de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a formato, tamano y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de un modelo base de gran escala, es previsible que herede sesgos del corpus de entrenamiento original, pero no hay datos concretos.
- Riesgo de alucinacion: no cuantificado; la fidelidad medida (92,1% y 95,6% de acuerdo top-1) implica que aproximadamente entre el 4% y el 8% de las predicciones top-1 difieren del modelo BF16, lo que puede amplificar divergencias en generaciones largas.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio incluye pesos cuantizados derivados; se debe conservar el aviso de licencia y la atribucion al equipo Qwen. NetProjects no esta afiliado a Alibaba Group ni al equipo Qwen.
- Dependencia de runtime: el soporte de Qwen4 no esta en `mlx-lm` ni en `mlx-vlm` estandar; requiere oMLX 0.8.5 o el runner incluido, y dependencias fijadas (transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0, torchvision 0.29.2) instaladas en un directorio local.
- Rendimiento en equipos pequenos: el offload de expertos y de la tabla n-gram reduce los requisitos de memoria pero penaliza la velocidad; la model card no cuantifica esa penalizacion para esta variante de 5 bits.
- Una sola peticion a la vez en el runner offline: `run_qwen4.py` usa decodificacion greedy y procesa una peticion cada vez, por lo que no es adecuado para servir cargas concurrentes sin oMLX.
- Actualizacion de la cabeza MTP: los pesos de la cabeza MTP cambiaron el 8 de diciembre de 2026; versiones anteriores de esta build pueden diferir en decodificacion especulativa aunque los pesos principales sean identicos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de actualizacion de la cabeza MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb952
- Variante 4 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Variante 6 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Variante 8 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- Variante 3 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Variante 2,5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- Version GGUF para llama.cpp: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Perfil de NetProjects en Hugging Face: https://huggingface.co/netprojects
- Sitio web de NetProjects: https://netprojects.com
