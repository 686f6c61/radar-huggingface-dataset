# prithivMLmods/Inkling-2-Mini-pi-adapted-abliterated-GGUF

## Resumen

Inkling-2-Mini-pi-adapted-abliterated-GGUF es una cuantizacion GGUF del checkpoint fusionado que combina el modelo base `thinkingmachines/Inkling-2-Mini` con el adaptador LoRA `harness-hub/Inkling-2-Mini-pi-adapted`, al que se le ha aplicado una ablacion de la direccion de rechazo (abliteration). El adaptador original se entreno con aprendizaje por refuerzo AsyncGRPO en TRL sobre entornos sandbox de Harbor con tareas de codigo y ciberseguridad del dataset `UltraTerminal`, con el objetivo de servir como backbone del agente de programacion `pi` en esfuerzo de razonamiento alto. Esta version GGUF la publica el usuario prithivMLmods y esta pensada para inferencia local con llama.cpp y llama-server.

El modelo es multimodal (image-text-to-text), con arquitectura de mezcla de expertos (MoE) segun las etiquetas de la model card, y cuenta con 26.070.390.272 parametros totales segun los pesos en safetensors del repo. Soporta ventana de contexto de 131k tokens y hasta 32k tokens de salida por turno cuando opera bajo `pi` en esfuerzo alto. La model card menciona compatibilidad con decodificacion especulativa mediante el drafter `Inkling-2-Mini-dspark` y numericos NVFP4 y MXFP8.

La relevancia de esta ficha radica en que ofrece pesos cuantizados en multiples formatos (BF16, NVFP4, MXFP4_MOE, K-quants de 2 a 8 bits) para ejecucion local, incluyendo formatos FP4 optimizados para hardware NVIDIA Blackwell. Al ser una variante abliterated, su comportamiento de rechazo difiere del modelo base, lo que conviene tener en cuenta en despliegues de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun etiquetas de la model card; transformer multimodal con encoder de vision |
| Parametros totales | 26.070.390.272 (26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.000 tokens (bajo `pi` en esfuerzo alto) |
| Tipos de cuantizacion | BF16, NVFP4, MXFP4_MOE, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_K_S, Q8_0 (variante dspark), entre otras K-quants |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (y safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es `thinkingmachines/Inkling-2-Mini`, un modelo multimodal image-text-to-text con arquitectura de mezcla de expertos (MoE) y encoder de vision, segun las etiquetas de la model card. Sobre el se aplico un adaptador LoRA con rango 32, alpha 64 y dropout 0, dirigido a las proyecciones de atencion `q`, `k`, `v` y `o` del modelo de lenguaje. El adaptador se entreno durante 100 pasos con AsyncGRPO (aprendizaje por refuerzo) en TRL sobre entornos sandbox de Harbor, usando tareas de codigo y ciberseguridad del dataset `UltraTerminal`. El objetivo era que el modelo funcionase como backbone del agente de programacion `pi` en esfuerzo de razonamiento alto.

La innovacion principal de esta variante es la fusion del adaptador en el checkpoint base (evitando dependencia de soporte LoRA en tiempo de ejecucion) y la aplicacion de abliteration, que elimina la direccion de rechazo del modelo. Se conserva el soporte de numericos NVFP4 y MXFP8 y la compatibilidad con el drafter de decodificacion especulativa `Inkling-2-Mini-dspark`. La model card menciona tambien multi-token prediction y mtp-repacking como tecnicas asociadas al modelo base.

## Capacidades

- Generacion de texto y razonamiento en esfuerzo alto (`high`), con hasta 32k tokens de salida por turno.
- Comprension de imagenes (image-text-to-text) mediante encoder de vision.
- Generacion y edicion de codigo, con enfasis en tareas de terminal y ciberseguridad.
- Soporte de tool calling y function calling, orientado a agentes.
- Razonamiento multi-paso y uso de herramientas en entornos sandbox (Harbor).
- Capacidades de agente de programacion como backbone de `pi`.
- Compatibilidad con decodificacion especulativa mediante el drafter `Inkling-2-Mini-dspark`.
- Soporte de cuantizacion NVFP4 y MXFP4 para hardware NVIDIA Blackwell.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Agente de programacion autonomo: el modelo puede operar como backbone de `pi` en esfuerzo alto, con 131k de contexto y hasta 32k de salida por turno, lo que permite resolver tareas de terminal y edicion de codigo en pasos multiples. La model card reporta reducciones de tool calls del 22% en Terminal-Bench 2.1 y del 33% en SWE-bench Pro (hard 51) para el adaptador sin abliterar.
- Automatizacion de tareas de ciberseguridad: entrenado sobre `UltraTerminal` con tareas de seguridad, puede asistir en analisis de terminal, scripting y tareas de reconocimiento en entornos controlados.
- Inferencia local en hardware consumer: las cuantizaciones Q4_0 (14,9 GB) y Q3_K_M (13,7 GB) permiten ejecutar el modelo en GPUs con 16-24 GB de VRAM mediante llama.cpp o llama-server.
- Despliegue en NVIDIA Blackwell: los formatos NVFP4 (22,9 GB) y MXFP4_MOE (14,8 GB) estan optimizados para RTX Pro 6000, RTX 50-series, B200 y B300, reduciendo huella de memoria frente a BF16.
- Aceleracion con decodificacion especulativa: el drafter dspark en BF16 (749 MB) o Q8_0 (404 MB) permite reducir latencia en generacion de codigo en produccion.
- Procesamiento de documentacion tecnica con imagenes: al ser multimodal, puede extraer informacion de capturas de terminal, diagramas o documentacion escaneada junto con texto.
- Servicio de generacion de texto via text-generation-inference: el modelo base es compatible con TGI y con endpoints compatibles, lo que facilita su integracion en infraestructura existente.

## Benchmarks y rendimiento

La model card reporta resultados medidos para el adaptador sin abliterar sobre el modelo base, no reevaluados en este checkpoint fusionado:

| Benchmark | Metrica | Base | Adaptador pi (high) |
|---|---|---|---|
| Terminal-Bench 2.1 (limite 1 h) | avg@3 | 44,2% | 56,9% |
| Terminal-Bench 2.1 (limite 1 h) | pass@3 | 56,2% | 70,8% |
| Terminal-Bench 2.1 | Reduccion de tool calls | - | 22% |
| SWE-bench Pro (hard 51) | Reduccion de tool calls | - | 33% |
| Tareas resueltas | Reduccion de output tokens | - | 38%-40% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible, ni evaluaciones del checkpoint abliterated fusionado.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: BF16 52,2 GB; NVFP4 22,9 GB; MXFP4_MOE 14,8 GB; Q4_0 14,9 GB; Q4_K_S 16,1 GB; Q3_K_M 13,7 GB; Q2_K 10,9 GB.
- GPU recomendadas: NVIDIA B200, B300, RTX Pro 6000 y RTX 50-series para formatos FP4; A100 o H100 para BF16.
- Cabe en GPU consumer: Q3_K_M y Q4_0 caben en GPUs de 16-24 GB (RTX 4090, RTX 4080, RTX 3090); Q2_K en GPUs de 12 GB con margen ajustado.
- Opciones de despliegue: llama.cpp, llama-cli, llama-server, text-generation-inference y endpoints compatibles.
- Latencia y throughput: no disponibles; la decodificacion especulativa con dspark puede reducir latencia, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted-abliterated-GGUF | 26,07 B (MoE) | 131k | Apache 2.0 | GGUF | Variante abliterated multimodal con cuantizaciones FP4 |
| Inkling-2-Mini-pi-adapted (base) | no disponible | 131k | Apache 2.0 | safetensors | Adaptador sin abliterar, requiere soporte LoRA |
| Inkling-2-Mini (base original) | no disponible | no disponible | no disponible | safetensors | Modelo base multimodal de thinkingmachines |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration altera el comportamiento de rechazo del modelo, lo que puede producir respuestas inapropiadas o inseguras en dominios sensibles; no se recomienda su uso en produccion sin filtros adicionales.
- Los benchmarks reportados corresponden al adaptador sin abliterar sobre el modelo base y no han sido reevaluados en este checkpoint fusionado.
- El modelo solo soporta ingles; no hay capacidades multilingues verificadas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de ciberseguridad y codigo donde la verificacion es critica.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador pueden tener condiciones adicionales no detalladas en la informacion disponible.
- El repo ocupa 299,9 GB, lo que exige planificacion de almacenamiento y ancho de banda.
- Los formatos NVFP4 y MXFP4 requieren hardware Blackwell y motores de inferencia compatibles; en otros hardware deben usarse las K-quants.
- El rendimiento del agente `pi` depende de la integracion del harness y del esfuerzo de razonamiento configurado; no se garantiza fuera de ese entorno.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prithivMLmods/Inkling-2-Mini-pi-adapted-abliterated-GGUF
- Checkpoint fusionado abliterated: https://huggingface.co/prithivMLmods/Inkling-2-Mini-pi-adapted-abliterated
- Modelo base del adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Dataset de entrenamiento: https://huggingface.co/datasets/harness-hub/UltraTerminal
- Modelo base original: `thinkingmachines/Inkling-2-Mini` (referenciado en la model card, sin URL directa en la informacion disponible)
