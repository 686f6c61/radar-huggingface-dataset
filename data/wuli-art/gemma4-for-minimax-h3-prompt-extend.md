# Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend

## Resumen

Gemma4-for-MiniMax-H3-Prompt-Extend es un modelo de mejora de prompts (prompt enhancement, PE) desarrollado por Wuli-art, un fine-tune de google/gemma-4-12B-it orientado especificamente a la generacion de prompts para el sistema audiovisual MiniMax-H3. Su funcion no es generar video ni audio directamente, sino reescribir las instrucciones del usuario y el contexto de la tarea en descripciones audiovisuales estructuradas que el pipeline de MiniMax-H3 consume para producir video con audio sincronizado.

El modelo se entrena conjuntamente para dos formatos de entrada de H3: FL2VA (que cubre T2VA, I2VA, L2VA y FL2VA, es decir, generacion solo texto, primer frame, ultimo frame y ambos frames) y Ref2VA (generacion condicionada por referencias). Un unico conjunto de pesos PE sirve para ambos flujos, lo que simplifica el despliegue. El autor publica ademas dos workflows independientes para ComfyUI y versiones estandar (BF16) y cuantizadas (FP8/Int8).

Con 12B parametros, licencia Apache 2.0, soporte de chino e ingles y un repositorio de 100 GB que incluye pesos y assets, el modelo es relevante porque aborda un cuello de botella practico en pipelines de generacion audiovisual: la calidad del prompt condiciona fuertemente el resultado, y reescribir manualmente descripciones de escena, accion, camara y sonido es costoso. El modelo automatiza esa reescritura con un LLM fine-tuneado especificamente para la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tune de google/gemma-4-12B-it) |
| Parametros totales | 12B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (estandar), FP8, Int8 |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo diffusers); versiones BF16 y FP8/Int8 |
| Modelo base | google/gemma-4-12B-it |
| Pipeline declarado | image-to-video |
| Libreria | diffusers |
| Tamano del repositorio | 100 GB |
| Descargas | 31.031 |
| Likes | 59 |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer decoder-only de 12B parametros, y se somete a un fine-tune supervisado sobre un dataset de entrenamiento propio orientado a la reescritura de prompts audiovisuales. Segun la model card, el autor entreno dos variantes sobre el mismo dataset: una partiendo de Gemma-4-12B-IT y otra de Gemma-4-12B-it-Abliterated. El modelo resultante se entrena de forma conjunta para los formatos FL2VA y Ref2VA con un unico conjunto de pesos PE.

La innovacion tecnica principal no reside en la arquitectura, sino en la especializacion de la tarea: el modelo aprende a organizar escenas, acciones, movimiento de camara, evolucion temporal y descripcion de sonido, incorporando las restricciones de frames cuando se proporcionan (FL2VA) o definiendo sujetos, relaciones de referencia y contenido a retener (Ref2VA). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica la longitud de contexto del modelo base.

## Capacidades

- Reescritura de prompts para generacion audiovisual: transforma instrucciones de usuario en descripciones estructuradas para MiniMax-H3.
- Soporte de dos formatos de entrada: FL2VA (T2VA, I2VA, L2VA, FL2VA) y Ref2VA (generacion condicionada por referencias).
- Organizacion de escenas, acciones, movimiento de camara y evolucion temporal en el prompt enriquecido.
- Descripcion de audio y sonido integrada en el prompt generado.
- Incorporacion de restricciones de frames (primer frame, ultimo frame, ambos) cuando se proporcionan.
- Definicion de sujetos y relaciones de referencia en el flujo Ref2VA.
- Capacidades multilingues limitadas a chino e ingles.
- Integracion con ComfyUI mediante dos workflows JSON independientes.
- Soporte de versiones cuantizadas (FP8/Int8) para reducir requisitos de memoria.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision directa ni modo thinking.

## Casos de uso

- Generacion de video texto-a-video (T2VA): el modelo reescribe una idea breve del usuario en un prompt detallado con escena, accion, camara y sonido, que alimenta el pipeline H3 para producir el clip audiovisual.
- Generacion image-to-video (I2VA): dado un primer frame, el modelo enriquece la instruccion incorporando la restriccion del frame inicial y describiendo la evolucion temporal esperada.
- Generacion con primer y ultimo frame (FL2VA): el modelo organiza la transicion entre ambos frames, describiendo acciones intermedias y movimiento de camara coherente.
- Generacion condicionada por referencias (Ref2VA): el modelo define sujetos, relaciones de referencia y contenido a retener, util para mantener consistencia de personajes u objetos entre generaciones.
- Produccion de contenido audiovisual automatizada: estudios y creadores pueden integrar el PE en flujos ComfyUI para estandarizar la calidad de los prompts sin reescritura manual.
- Prototipado rapido de escenas: comparar variantes de prompt (raw, Gemma4 base, PE oficial de MiniMax-H3, lightx2v Rewriter y este modelo) para elegir la estrategia de mejora mas adecuada.
- Investigacion en prompt engineering audiovisual: el modelo sirve como objeto de estudio para evaluar como la reescritura de prompts afecta a la calidad de video y audio generados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card unicamente referencia una demo interactiva comparativa que enfrenta Raw (sin PE), Gemma4 base, MiniMax-H3 Official PE, lightx2v Rewriter y este modelo sobre 9 casos seleccionados y 45 videos, con reproduccion sincronizada y comparacion en dos columnas, pero no se aportan metricas numericas en el texto disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; para un modelo de 12B en BF16 se requiere del orden de 24 GB o mas solo para pesos, a lo que hay que sumar overhead de inferencia. Las versiones FP8/Int8 reducen sustancialmente el requisito.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, cabria esperar A100, H100 o GPUs consumer de gama alta con suficiente VRAM para BF16.
- Compatibilidad con GPU consumer: probable en GPUs con VRAM suficiente para la cuantizacion elegida; no confirmado en la documentacion.
- Opciones de despliegue: ComfyUI con los workflows FL2VA y Ref2VA proporcionados, cargando el modelo mediante el nodo loader correspondiente. No se documentan otros backends (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4-for-MiniMax-H3-Prompt-Extend (este) | 12B | no disponible | PE especializado para MiniMax-H3 (FL2VA/Ref2VA) | Apache 2.0 | Hugging Face, ModelScope, ComfyUI |
| google/gemma-4-12B-it | 12B | no disponible | LLM generalista | no disponible en la informacion | Hugging Face |
| MiniMax-H3 Official PE | no disponible | no disponible | PE oficial para MiniMax-H3 | no disponible | referenciado en la demo comparativa |
| lightx2v Rewriter | no disponible | no disponible | Reescritura de prompts | no disponible | referenciado en la demo comparativa |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de rendimiento cuantitativos para establecer diferencias objetivas entre ellos.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta disenado exclusivamente para mejorar prompts de MiniMax-H3; no es un LLM generalista ni genera video o audio por si mismo.
- Idiomas limitados a chino e ingles; no se garantiza calidad en castellano u otros idiomas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje: el prompt enriquecido puede introducir elementos no solicitados por el usuario.
- Dependencia de MiniMax-H3: el resultado final depende del pipeline de generacion, no solo del PE.
- Requiere ComfyUI y nodos personalizados; la integracion fuera de ese ecosistema no esta documentada.
- El repositorio de 100 GB incluye pesos y assets; conviene descargar solo los archivos necesarios para el workflow elegido.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Gemma y de MiniMax-H3.
- No se especifican la longitud de contexto ni el numero de tokens de entrenamiento, lo que limita la evaluacion de robustez en prompts muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend
- Modelo en ModelScope: https://modelscope.cn/models/Wuli-Art/Gemma4-for-Minimax-h3-Prompt-Extend
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Workflow FL2VA: https://huggingface.co/Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend/blob/main/minimax_h3_gemma4_pe_fl2va.json
- Workflow Ref2VA: https://huggingface.co/Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend/blob/main/minimax_h3_gemma4_pe_ref2va.json
- Demo interactiva comparativa: https://shark-console.oss-cn-shanghai.aliyuncs.com/wuli%2Fpublic%2Fopen_bench_20261109_fiveway_pick8_showcase.html
