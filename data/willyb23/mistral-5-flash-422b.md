# willyb23/Mistral-5-Flash-422B

## Resumen
Mistral-5-Flash-422B es una receta de despliegue (no un conjunto de pesos propio) publicada por el usuario willyb23 para ejecutar el modelo Mistral 5 Flash 422B-A24B Preview de Mistral —publicado bajo el repositorio NemoChonk Flash— sobre un clúster de cuatro DGX Spark (GB10, sm_121) con vLLM. El repositorio contiene únicamente el Dockerfile, los parches, el script de arranque, la configuración y las pruebas; los pesos se descargan del repositorio oficial de Mistral. La contribución principal es de rendimiento: eleva una petición de código de 26 a 43-44 tok/s y agrega 179 tok/s en 16 peticiones concurrentes, con una ventana de contexto configurada de 1.048.576 tokens.

La relevancia actual reside en dos puntos: primero, demuestra un pipeline de inferencia multimodal (image-text-to-text) de 422B parámetros totales con 24B activos (MoE) funcionando en hardware de escritorio de gama alta (DGX Spark) en lugar de GPUs de centro de datos; segundo, las optimizaciones empleadas (conversión de capas BF16 a MXFP8 en carga, copia NVFP4 de la capa de salida para decodificación especulativa, y all-reduce por RDMA directo) son reutilizables y están documentadas con benchmarks de precisión y velocidad medidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixtura de expertos) con capas de atención lineal (linear attention) |
| Parámetros totales | 422B |
| Parámetros activos | 24B |
| Longitud de contexto | 1.048.576 tokens (ventana configurada) |
| Tipos de cuantización | MXFP8 (capas BF16 convertidas), MXFP4/NVFP4 (capa de salida para drafting) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para los scripts y parches; pesos bajo Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | Safetensors (producción), GGUF (no confirmado) |

## Arquitectura y entrenamiento
El modelo base, mistralai/NemoChonk-Flash-422B-A24B-Preview, es un modelo MoE de Mistral con 422B parámetros totales y 24B activos por token. Incluye capas de atención lineal (linear attention) y un tronco denominado trunk que Mistral distribuye en BF16, mientras que las capas correspondientes del modelo hermano Nano se distribuyen en MXFP8. Esta receta convierte las capas BF16 del tronco a MXFP8 en tiempo de carga, reproduciendo la regla de escalas de 8 bits derivada del checkpoint Nano (reproduce los 40,8 millones de escalas de ese checkpoint). La copia NVFP4 de la capa de salida se usa exclusivamente como modelo draft para decodificación especulativa.

No se detallan en la información disponible los datos de entrenamiento (número de tokens, composición del dataset) ni si hubo RLHF o DPO. Los parches incluidos en la receta habilitan los niveles de razonamiento medium, xhigh, minimal y none para agentes de código, lo que sugiere que el modelo base tiene un modo de razonamiento configurable.

## Capacidades
- Generación de texto y código, con niveles de razonamiento configurables (medium, xhigh, minimal, none)
- Procesamiento de imagen y texto (pipeline image-text-to-text)
- Tool calling y function calling con JSON schema
- Streaming de respuestas
- Razonamiento multi-paso orientado a agentes de código
- Ventana de contexto extremadamente larga (1.048.576 tokens configurados; probado hasta 163.000 tokens con 24/24 aciertos en búsquedas)
- Decodificación especulativa con modelo draft NVFP4
- Capacidades multilingües no documentadas en la información disponible

## Casos de uso
- Asistente de código en equipo: el modelo maneja peticiones de código individuales a 43-44 tok/s y 16 concurrentes a 179 tok/s, suficiente para un equipo de desarrollo interno que use agentes de código contra el motor desplegado en cuatro DGX Spark.
- Atención al cliente dentro del perímetro de una red local: la ventana de 1.048.576 tokens permite mantener conversaciones multi-turno con historiales extensos; el motor sirve la API HTTP vLLM en la red RoCE dedicada.
- Procesado de documentos extensos con multimodalidad: el pipeline image-text-to-text permite incorporar imágenes junto a texto; la ventana de 163.000 tokens probados cubre informes, contratos o expedientes largos.
- búsqueda y recuperación con contexto masivo: el modelo fue evaluado en 24 búsquedas dentro de prompts de 163.000 tokens con 24/24 aciertos, lo que lo hace adecuado para tareas de localización de información en documentos largos.
- Generación estructurada en pipelines: el soporte de JSON schema y tool calling permite integrar el motor en flujos de automatización que requieran salida estructurada (por ejemplo, extracción de campos o clasificación con esquema fijo).
- Despliegue experimental en puesto de trabajo o laboratorio: cuatro DGX Spark con ConnectX-7 en RoCE son una configuración asequible para investigadores que quieran ejecutar un MoE de 422B sin acceso a H100/A100; la receta incluye guardas de memoria y gestión térmica.
- Evaluación y benchmarking propio: los scripts en tests/ (velocidad, precisión y red) permiten reproducir GSM8K y MMLU-Pro y comparar configuraciones de cuantización.

## Benchmarks y rendimiento

| Benchmark / escenario | Antes (configuración base) | Con esta receta |
|---|---|---|
| Una petición de código | 26 tok/s | 43-44 tok/s |
| Una petición de prosa | 24 tok/s | 39-42 tok/s |
| 4 peticiones de código (total) | 72 tok/s | 87-88 tok/s |
| 4 peticiones de prosa (total) | 64 tok/s | 93-98 tok/s |
| 16 peticiones de código (total) | no disponible | 179 tok/s |
| GSM8K (1.319) | 97,65 % (precisión Mistral) | 97,42 % |
| MMLU-Pro (600) | 87,17 % (precisión Mistral) | 87,67 % |

Desglose del origen de la mejora de velocidad:

| Versión | Petición de código, tok/s |
|---|---|
| Configuración base | 26 |
| Capas BF16 a MXFP8 en carga + copia NVFP4 de salida para draft | 32 |
| Sumas RDMA directas entre Sparks + atención lineal en MXFP8 | 44 |

La latencia del all-reduce RDMA es de 22 µs frente a 65 µs de una llamada NCCL.

## Requisitos de hardware
- VRAM/almacenamiento: el checkpoint completo de Mistral ocupa 258 GB (426 GB en bf16 según la model card); la receta requiere cuatro DGX Spark (GB10) con ConnectX-7 (un puerto cada uno) en red RoCE dedicada.
- Memoria restante: 26-30 GB libres por Spark tras cargar el modelo.
- GPU recomendadas: esta receta está diseñada específicamente para cuatro DGX Spark (sm_121). Para una o dos RTX PRO 6000 existe una receta hermana (Mistral-5-Nano-95B), no aplicable a Flash 422B.
- Cabe en GPU de consumo: no en GPUs convencionales; sí en clúster de cuatro DGX Spark, que son sistemas de escritorio de gama alta.
- Opciones de despliegue: vLLM nightly (fijada por digest en el Dockerfile) con parches de los PR 75326, 75384, 75378 y 63161; decodificación especulativa; all-reduce RDMA propio. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 43-44 tok/s en una petición de código, 179 tok/s agregados con 16 peticiones; arranque aproximadamente 9 minutos; temperatura del chip en nodo 0 de 74 °C con cool.sh frente a 89 °C sin él bajo cuatro peticiones.
- Gestión térmica: con prompts muy largos las cuatro máquinas permanecen a plena carga durante minutos; se recomienda vigilar la temperatura.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión GSM8K / MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Flash 422B (esta receta) | 422B totales, 24B activos | 1.048.576 tokens | 97,42 % / 87,67 % | Apache-2.0 (scripts) + Mistral 5 Ecosystem Open-Weight License (pesos) | Hugging Face (checkpoint Mistral + receta willyb23) |
| Mistral NemoChonk Nano (modelo hermano mencionado) | no disponible | no disponible | no disponible | no disponible | Receta para 1-2 RTX PRO 6000 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La receta solo aporta scripts, parches y configuración; no distribuye los pesos. Los pesos siguen bajo la Mistral 5 Ecosystem Open-Weight License, con las restricciones que establezca dicho texto (no se detallan en la información disponible).
- La conversión de BF16 a MXFP8 altera la precisión numérica: para conservar exactamente la precisión de Mistral hay que retirar VLLM_ML5_TRUNK y VLLM_ML5_GDP de start-rank.sh.
- La red entre los cuatro Sparks no tiene cifrado ni autenticación en la capa de transporte: quien pueda alcanzarla puede leer prompts o interferir con el motor. Recomendación explícita del autor: red dedicada, proxy TLS delante y exposición únicamente de /v1/.
- La API sirve HTTP plano en esa red; la clave API cubre los caminos bajo /v1.
- Con prompts muy largos la carga es intensa y sostenida durante minutos; riesgo térmico, mitigado parcialmente por cool.sh (74 °C frente a 89 °C).
- Si un DGX Spark agota memoria, deja de responder; se incluye un guard de memoria en start-rank.sh.
- Riesgo de alucinación y sesgos no evaluados en la información disponible; los únicos benchmarks de precisión publicados son GSM8K y MMLU-Pro sobre muestras concretas (1.319 y 600 ítems respectivamente).
- Idiomas soportados no documentados; no se garantiza calidad en castellano.
- El modelo base es un preview (A24B-Preview), por lo que puede cambiar sin compatibilidad con la receta.
- Los niveles de razonamiento medium, xhigh, minimal y none dependen de los parches incluidos, no del checkpoint original.
- No se ha verificado soporte de llama.cpp, Ollama o TGI ni cuantizaciones GGUF.

## Enlaces
- Receta en Hugging Face: https://huggingface.co/willyb23/Mistral-5-Flash-422B
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Receta hermana (Mistral-5-Nano-95B): https://huggingface.co/willyb23/Mistral-5-Nano-95B
- Explicación detallada: https://willboyden.github.io/portfolio/ai-engineering/local-recipes/nemochonk-flash-422b-four-gb10/
- PR vLLM 75326: https://github.com/vllm-project/vllm/pull/75326
- PR vLLM 75384: https://github.com/vllm-project/vllm/pull/75384
- PR vLLM 75378: https://github.com/vllm-project/vllm/pull/75378
- PR vLLM 63161: https://github.com/vllm-project/vllm/pull/63161
- Licencia Mistral 5 Ecosystem Open-Weight License: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A2 (enlace truncado en la información disponible)
