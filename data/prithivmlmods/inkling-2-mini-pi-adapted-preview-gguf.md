# prithivMLmods/Inkling-2-Mini-pi-adapted-preview-GGUF

## Resumen

Inkling-2-Mini-pi-adapted-preview-GGUF es una coleccion de cuantizaciones GGUF del checkpoint fusionado `prithivMLmods/Inkling-2-Mini-pi-adapted-preview-bf16`, a su vez derivado de `thinkingmachines/Inkling-2-Mini` tras incorporar un adaptador LoRA del proyecto `harness-hub`. El adaptador (r = 32 sobre las proyecciones de atencion) se entreno con AsyncGRPO en TRL durante 200 pasos sobre 1.050 tareas de Harbor/OpenEnv (scale800 y TermGrade), con el objetivo de potenciar el agente de codigo **pi** en tareas de ingenieria de software y terminal. Esta version GGUF la publica prithivMLmods y esta pensada para servir el modelo con llama.cpp sin necesidad de soporte de LoRA ni de kernels especificos para expertos cuantizados.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) multimodal con 26.070.385.152 parametros totales, pipeline `image-text-to-text` y licencia Apache 2.0. El repositorio incluye pesos en BF16 completo (52,2 GB), una variante MXFP4_MOE optimizada para NVIDIA Blackwell (14,8 GB), un archivo de proyeccion multimodal `mmproj-bf16` y una variante especifica para decodificacion especulativa `dspark`.

La relevancia actual radica en dos factores: por un lado, la integracion de un adaptador orientado a agentes de terminal que, segun la model card del adaptador, reduce llamadas a herramientas un 27-39% y tokens generados un 37-47% manteniendo precision comparable; por otro, la disponibilidad de una cuantizacion MXFP4 con aceleracion nativa en hardware Blackwell (SM120, GB202, B200, B300), que permite desplegar un MoE de 26B en una sola GPU profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, base `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la prueba de rendimiento se ejecuto con 16.384 tokens) |
| Tipos de cuantizacion | BF16, MXFP4_MOE, Q3_K_L, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-bf16, dspark BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien disponible BF16 safetensors en el repo `-bf16`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal (entrada imagen-texto, salida texto) del que no se detallan en la informacion disponible el numero de parametros activos por token, el numero de expertos ni la composicion exacta del dataset de preentrenamiento. El checkpoint publicado aqui es el resultado de fusionar un adaptador LoRA (r = 32 sobre proyecciones de atencion) en el modelo base y descoantizar los expertos NVFP4/MXFP8 a BF16, de modo que pueda servirse sin soporte de LoRA ni kernels de expertos cuantizados.

El adaptador se entreno durante 200 pasos con AsyncGRPO (una variante asincrona de GRPO) en TRL sobre 1.050 tareas de Harbor/OpenEnv, en concreto los conjuntos scale800 y TermGrade. El objetivo era potenciar el agente **pi** en tareas de ingenieria de software y terminal con esfuerzo de razonamiento desactivado (`reasoning effort none`). La variante `dspark.BF16.gguf` esta formateada para el framework de decodificacion especulativa `dspark`, y el archivo `mmproj-bf16.gguf` contiene la proyeccion multimodal necesaria para las capacidades de vision.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo "thinking" activable (`--reasoning on` en llama.cpp).
- Capacidades multimodales de entrada imagen-texto (requiere `mmproj-bf16.gguf`).
- Tool calling y uso de agentes orientados a terminal y edicion de codigo (entrenado especificamente para el agente `pi`).
- Razonamiento multi-paso para tareas de ingenieria de software (SWE-bench Pro) y terminal (Terminal-Bench).
- Decodificacion especulativa mediante el formato `dspark`.
- Soporte de cuantizacion mixta con imatrix y aceleracion FP4 en hardware Blackwell.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.

## Casos de uso

- Agente de codigo en terminal: el adaptador se entreno para el agente `pi` en tareas de terminal y edicion de repositorios, por lo que es adecuado para automatizar operaciones de shell, parcheo de ficheros y resolucion de issues en pipelines de CI/CD.
- Resolucion automatica de issues de software (SWE-bench Pro): el modelo puede recibir un repositorio y un problema descrito en lenguaje natural y generar un parche, con un consumo de tokens reducido respecto al modelo base segun la model card del adaptador.
- Despliegue en estaciones de trabajo con GPU Blackwell: la variante MXFP4_MOE (14,8 GB) aprovecha los Tensor Cores FP4 de SM120/GB202 y permite servir el modelo en una RTX PRO 6000 con 96 GB de VRAM a velocidades superiores a 100 tokens/s de generacion.
- Asistente de codigo con vision: gracias al archivo `mmproj-bf16`, puede procesar capturas de pantalla de terminales, diagramas o interfaces para asistir en depuracion visual.
- Automatizacion de tareas de Harbor/OpenEnv: el modelo esta adaptado al entorno de evaluacion Harbor, lo que lo hace util para experimentar con agentes en entornos simulados de terminal.
- Servicio de inferencia local con llama.cpp: la disponibilidad de cuantizaciones Q3 a Q8 permite desplegar el modelo en equipos con entre 14 y 28 GB de VRAM/RAM, con distintas calidades.
- Prototipado de decodificacion especulativa: el archivo `dspark.BF16.gguf` (749 MB) permite integrar el modelo como draft model en pipelines de decodificacion especulativa.

## Benchmarks y rendimiento

Resultados de la prueba del autor con `Inkling-2-Mini-pi-adapted-preview.MXFP4_MOE.gguf` en una NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB VRAM), con `llama-cli`, offload completo a GPU, Flash Attention activado y razonamiento activado:

| Metrica | Valor |
|---|---|
| Velocidad media de procesamiento de prompt | 402,44 tokens/s |
| Velocidad media de generacion | 103,94 tokens/s |
| Tiempo total de ejecucion | 67,5 s |
| Longitud de contexto usada | 16.384 tokens |
| Flash Attention | On (`--flash-attn on`) |
| KV Cache (K) | q8_0 |
| Thinking / Reasoning | On (`--reasoning on`) |

Resultados del adaptador reportados en la model card del adaptador (medidos sobre el modelo base, **no re-evaluados** sobre este checkpoint fusionado):

| Benchmark | Con adaptador | Modelo base | Variacion |
|---|---|---|---|
| Terminal-Bench 2.1 | 56,3% | 54,0% | +2,3 pts (dentro del ruido) |
| SWE-bench Pro hard 51 | 74,5% | 70,6% | +3,9 pts |
| Llamadas a herramientas (tareas resueltas por ambos) | reduccion del 27% y 39% | - | - |
| Tokens generados (tareas resueltas por ambos) | reduccion del 37% y 47% | - | - |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos): Q3_K_L ~14,2 GB; MXFP4_MOE ~14,8 GB; Q4_K_M ~17,5 GB; Q5_K_S ~18,6 GB; Q5_K_M ~19,9 GB; Q6_K ~23,5 GB; Q8_0 ~27,8 GB; BF16 ~52,2 GB. Hay que sumar el archivo `mmproj-bf16.gguf` (~642 MB) si se usa vision y el KV cache (q8_0 en la prueba del autor).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) para la variante MXFP4_MOE con offload completo; NVIDIA B200/B300 para FP4 nativo; A100/H100 para BF16 o Q8_0.
- Cabe en GPU de consumo: Q4_K_M (~17,5 GB) y Q5 (~19-20 GB) caben en RTX 4090 (24 GB) y RTX 5090; Q3_K_L (~14,2 GB) cabe en GPUs de 16 GB; las variantes Q6 y Q8 requieren 24 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), llama-cpp-python, Ollama (a partir de GGUF), y text-generation-inference para las variantes safetensors/BF16. La variante MXFP4_MOE requiere hardware Blackwell para aprovechar la aceleracion FP4.
- Latencia y throughput: 402,44 tokens/s de procesamiento de prompt y 103,94 tokens/s de generacion medidos en RTX PRO 6000 Blackwell con MXFP4_MOE y contexto de 16.384 tokens. No hay datos de throughput para otras GPU o cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted-preview (este) | 26,07B (MoE) | no disponible | Apache 2.0 | GGUF, BF16 | Adaptado para agente `pi` en tareas de terminal/SWE |
| thinkingmachines/Inkling-2-Mini (base) | 26,07B (MoE) | no disponible | no disponible | safetensors | Modelo base multimodal sin el adaptador de agente |
| prithivMLmods/Inkling-2-Mini-pi-adapted-preview-bf16 | 26,07B (MoE) | no disponible | Apache 2.0 | safetensors (BF16) | Mismo checkpoint fusionado, sin cuantizar |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no se garantiza calidad en otros idiomas.
- Los benchmarks del adaptador se midieron sobre el modelo base y no se han re-evaluado sobre este checkpoint fusionado y descoantizado a BF16; los numeros pueden no replicarse.
- La longitud de contexto no esta documentada; la prueba del autor uso 16.384 tokens, pero no se confirma cual es el maximo soportado.
- Riesgo de alucinacion inherente a modelos generativos, especialmente en tareas de codigo donde puede inventar APIs o rutas de ficheros inexistentes.
- El adaptador se entreno con `reasoning effort none`; el comportamiento con razonamiento activado puede diferir del reportado.
- La variante MXFP4_MOE esta optimizada para NVIDIA Blackwell; en hardware anterior puede degradarse el rendimiento o no funcionar la aceleracion FP4.
- El repositorio ocupa 190 GB, lo que implica un coste de almacenamiento y descarga considerable; conviene descargar solo el archivo GGUF necesario.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, no detallada en la informacion disponible, antes de un uso comercial.
- No se dispone de informacion sobre sesgos especificos ni sobre la composicion del dataset de preentrenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/Inkling-2-Mini-pi-adapted-preview-GGUF
- Checkpoint BF16 fusionado: https://huggingface.co/prithivMLmods/Inkling-2-Mini-pi-adapted-preview-bf16
- Modelo base del adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Log de la prueba MXFP4-MoE: https://huggingface.co/buckets/prithivMLmods/inkling-2-mini-pi-adapted-preview-mxfp4-moe-12-01-2026/tree/session_20261201_002952_IST
- Dataset scale800-harbor: https://huggingface.co/datasets/harness-hub/scale800-harbor
- Dataset termgrade-train-harbor: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
