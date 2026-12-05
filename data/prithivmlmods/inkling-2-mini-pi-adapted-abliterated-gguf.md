# prithivMLmods/Inkling-2-Mini-pi-adapted-abliterated-GGUF

## Resumen

Inkling-2-Mini-pi-adapted-abliterated-GGUF es una cuantizacion GGUF de un checkpoint fusionado y "abliterado" (con la direccion de rechazo eliminada) derivado de `thinkingmachines/Inkling-2-Mini`, un modelo multimodal de tipo imagen-texto-a-texto con arquitectura Mixture-of-Experts (MoE). El autor de esta publicacion es prithivMLmods, que parte del adaptador LoRA `harness-hub/Inkling-2-Mini-pi-adapted`, lo fusiona en los pesos base y aplica ablacion de la direccion de rechazo para producir un checkpoint autónomo que no requiere soporte de LoRA en tiempo de ejecucion.

El adaptador original fue entrenado durante 100 pasos con aprendizaje por refuerzo AsyncGRPO en TRL sobre entornos sandbox de Harbor, con tareas de programacion y ciberseguridad del dataset UltraTerminal, para convertir el modelo en la columna vertebral del agente de programacion **pi** con esfuerzo de razonamiento alto (ventana de contexto de 131k tokens y hasta 32k tokens de salida por turno). El modelo conserva soporte de numericos NVFP4 y MXFP8, lo que permite servirlo en hardware NVIDIA Blackwell sin adaptadores en runtime.

La relevancia de esta ficha es doble: por un lado documenta un modelo MoE multimodal de aproximadamente 26.070 millones de parametros con licencia Apache 2.0 y capacidades de agente; por otro, advierte de que las cifras de rendimiento publicadas corresponden al adaptador sin abliterar y no han sido reevaluadas sobre este checkpoint fusionado, por lo que deben tratarse como referencia y no como garantia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal imagen-texto-a-texto; transformer con vision encoder, expert routing y multi-token prediction (MTP) |
| Parametros totales | 26.070.390.272 (aprox. 26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 131k tokens (segun la model card del adaptador); hasta 32k tokens de salida por turno |
| Tipos de cuantizacion | BF16, NVFP4, MXFP4_MOE, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_K_S, Q8_0 (dspark); el listado de ficheros del README esta truncado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo con pesos safetensors en el modelo base |
| Tamano del repo | 299,9 GB |
| Pipeline | image-text-to-text |
| Modelo base | harness-hub/Inkling-2-Mini-pi-adapted (a su vez derivado de thinkingmachines/Inkling-2-Mini) |
| Dataset de entrenamiento del adaptador | harness-hub/UltraTerminal |
| Fecha de creacion | 2026-12-05 |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo Mixture-of-Experts con un vision encoder para comprension de imagenes, enrutamiento de expertos (expert routing) y soporte de multi-token prediction (MTP) con repacking. Incorpora numericos de precision mixta NVFP4 y MXFP8, orientados a aceleradores NVIDIA Blackwell (sm120, GB202, B200, B300, RTX Pro 6000). El checkpoint publicado aqui es una fusion del adaptador LoRA en los pesos base seguida de ablacion de la direccion de rechazo, manteniendo el soporte numerico para servirse sin LoRA en runtime.

El adaptador original tenia rango r = 32, alpha = 64 y dropout 0, y actuaba sobre las proyecciones de atencion `q`, `k`, `v` y `o` del modelo de lenguaje. Se entreno durante 100 pasos con AsyncGRPO (TRL) sobre entornos sandbox de Harbor con tareas de codigo y ciberseguridad de UltraTerminal, con el objetivo de optimizar el esfuerzo de razonamiento alto del agente pi. El modelo es compatible con el drafter de decodificacion especulativa `Inkling-2-Mini-dspark`, y el repo incluye variantes GGUF especificas para ese framework (BF16 y Q8_0).

## Capacidades

- Generacion de texto y razonamiento multi-paso con esfuerzo de razonamiento configurable (nivel alto documentado).
- Comprension de imagenes (image-text-to-text) mediante vision encoder.
- Generacion de codigo y resolucion de tareas de ingenieria de software.
- Tareas de ciberseguridad y terminal, segun el dataset de entrenamiento del adaptador.
- Soporte de agentes: disenado como backbone del agente de programacion pi, con uso intensivo de herramientas.
- Tool calling / function calling dentro de entornos sandbox (Harbor).
- Decodificacion especulativa mediante el drafter dspark.
- Capacidades multilingues limitadas al ingles (unico idioma declarado).
- Variante "abliterated": el comportamiento de rechazo difiere del modelo base y del adaptador estandar.

## Casos de uso

- Agente de programacion autonomo: usar el modelo como backbone de un agente tipo pi con esfuerzo de razonamiento alto y ventana de 131k tokens para resolver tareas de ingenieria de software multi-paso, reduciendo llamadas a herramientas segun las cifras del adaptador (22% menos en Terminal-Bench 2.1 y 33% menos en SWE-bench Pro).
- Automatizacion de terminal y operaciones: el entrenamiento sobre UltraTerminal lo hace adecuado para tareas de shell, diagnostico de sistemas y ejecucion de comandos en entornos sandbox.
- Asistencia en ciberseguridad defensiva: analisis de configuraciones, revision de scripts y tareas de hardening en pipelines controlados, aprovechando el entrenamiento especifico del adaptador.
- Comprension de capturas y diagramas: al ser un modelo image-text-to-text, puede interpretar imagenes tecnicas junto a texto, por ejemplo diagramas de arquitectura o capturas de errores en un flujo de soporte a desarrollo.
- Despliegue local en estaciones Blackwell: las variantes NVFP4 (22,9 GB) y MXFP4_MOE (14,8 GB) permiten servir el modelo en GPUs RTX Pro 6000 o RTX 50-series con llama.cpp o llama-server.
- Evaluacion de robustez y seguridad: la variante abliterada sirve para estudiar el comportamiento del modelo sin capas de rechazo, comparando respuestas frente al checkpoint base en tareas de red teaming controlado.
- Generacion asistida con decodificacion especulativa: integrar el drafter dspark para reducir latencia en produccion cuando el throughput importa mas que la calidad maxima.

## Benchmarks y rendimiento

Las cifras publicadas corresponden al adaptador sin abliterar sobre el modelo base y no han sido reevaluadas sobre este checkpoint fusionado.

| Benchmark | Base | Con adaptador pi (esfuerzo alto) | Notas |
|---|---|---|---|
| Terminal-Bench 2.1 (avg@3, limite 1 h) | 44,2% | 56,9% | Ganancia de +12,7 puntos |
| Terminal-Bench 2.1 (pass@3, limite 1 h) | 56,2% | 70,8% | Ganancia de +14,6 puntos |
| Terminal-Bench 2.1 (llamadas a herramientas) | referencia | -22% | Menos tool calls |
| SWE-bench Pro (hard 51, llamadas a herramientas) | referencia | -33% | Menos tool calls |
| Tokens de salida en tareas resueltas | referencia | -38% / -40% | Reduccion segun benchmark |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: BF16 52,2 GB; NVFP4 22,9 GB; MXFP4_MOE 14,8 GB; Q4_K_S 16,1 GB; Q4_0 14,9 GB; Q3_K_L 14,2 GB; Q3_K_M 13,7 GB; Q3_K_S 12,6 GB; Q2_K 10,9 GB.
- GPUs recomendadas: NVIDIA Blackwell para NVFP4 y MXFP4_MOE (RTX Pro 6000, RTX 50-series, B200, B300); BF16 requiere al menos 52 GB, lo que apunta a A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- Consumer GPU: las variantes Q4_K_S y MXFP4_MOE caben en GPUs de 16-24 GB de VRAM (RTX 4090, RTX 5090) si el motor soporta el formato; Q2_K permite bajar a ~11 GB con perdida notable de calidad.
- Despliegue: llama.cpp, llama-cli, llama-server, text-generation-inference; el modelo declara compatibilidad con endpoints.
- Latencia y throughput: no disponibles. La decodificacion especulativa con dspark puede reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted-abliterated (esta ficha) | 26,07B (MoE) | 131k | Imagen-texto-a-texto | Apache 2.0 | GGUF en HF |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Imagen-texto-a-texto | no disponible | HF |
| harness-hub/Inkling-2-Mini-pi-adapted | no disponible | 131k | Imagen-texto-a-texto | no disponible | HF (adaptador LoRA) |
| Inkling-2-Mini-dspark | no disponible | no disponible | Drafter de decodificacion especulativa | no disponible | HF |

No se dispone de datos de benchmarks de terceros ni de modelos comparables de otros fabricantes en la informacion proporcionada, por lo que la comparativa se limita a la familia Inkling.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta documentado.
- El proceso de abliteracion altera el comportamiento de rechazo: puede generar contenido que el modelo base rechazaria, con implicaciones legales y de seguridad en produccion.
- Las cifras de Terminal-Bench y SWE-bench Pro corresponden al adaptador sin abliterar y no se han reevaluado sobre este checkpoint; no deben citarse como rendimiento verificado de esta variante.
- Riesgo de alucinacion inherente a modelos de lenguaje; en tareas de codigo y ciberseguridad conviene validar las salidas antes de ejecutarlas.
- El listado de ficheros del README esta truncado, por lo que pueden existir cuantizaciones adicionales no documentadas en esta ficha.
- El repo ocupa 299,9 GB; descargar el conjunto completo exige planificacion de almacenamiento.
- El modelo base y el adaptador tienen sus propias condiciones; aunque esta publicacion declara Apache 2.0, conviene verificar la licencia de `thinkingmachines/Inkling-2-Mini` antes de uso comercial.
- El soporte NVFP4 y MXFP4_MOE depende del motor de inferencia y del hardware Blackwell; en GPUs anteriores habra que usar cuantizaciones K-quant estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prithivMLmods/Inkling-2-Mini-pi-adapted-abliterated-GGUF
- Modelo base del adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/harness-hub/UltraTerminal
- Fichero BF16: https://huggingface.co/prithivMLmods/Inkling-2-Mini-pi-adapted-abliterated-GGUF/blob/main/Inkling-2-Mini-pi-adapted-abliterated.BF16.gguf
- Fichero NVFP4: https://huggingface.co/prithivMLmods/Inkling-2-Mini-pi-adapted-abliterated-GGUF/blob/main/Inkling-2-Mini-pi-adapted-abliterated-NVFP4.gguf
- Fichero MXFP4_MOE: https://huggingface.co/prithivMLmods/Inkling-2-Mini-pi-adapted-abliterated-GGUF/blob/main/Inkling-2-Mini-pi-adapted-abliterated.MXFP4_MOE.gguf
- Drafter dspark BF16: https://huggingface.co/prithivMLmods/Inkling-2-Mini-pi-adapted-abliterated-GGUF/blob/main/Inkling-2-Mini-pi-adapted-abliterated-dspark.BF16.gguf
- Drafter dspark Q8_0: https://huggingface.co/prithivMLmods/Inkling-2-Mini-pi-adapted-abliterated-GGUF/blob/main/Inkling-2-Mini-pi-adapted-abliterated-dspark.Q8_0.gguf
