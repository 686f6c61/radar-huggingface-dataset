# wzy2786/Agent-Venus-125BA6B-NVFP4

## Resumen

Agent-Venus-125BA6B-NVFP4 es una cuantizacion de precision mixta NVFP4 del modelo multimodal inclusionAI/Agent-Venus-125BA6B, publicada por el usuario wzy2786. El modelo original es un transformer MoE de tipo `Qwen4ExpForConditionalGeneration` orientado a tareas de agente y pipeline image-text-to-text, con 125.000 millones de parametros totales, 6.000 millones activos y una tabla PLE de n-gramas de 51.000 millones de parametros adicional.

La ficha resulta relevante porque reduce el peso en disco de 360,02 GB en BF16 a 132,64 GB (123,53 GiB) repartidos en 66 shards safetensors, manteniendo atencion, torre de vision, routers, expertos compartidos y capas no expertas de MTP en BF16. La cuantizacion se realizo con NVIDIA Model Optimizer 0.49.0 y replica el esquema de tensores y el `quantization_config` de nvidia/Qwen3.8-Flash-Next-NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`Qwen4ExpForConditionalGeneration`) con atencion Gated DeltaNet y QSA, HyperConnections, tabla PLE de n-gramas y MTP |
| Parametros totales | 125.000 millones (125B), mas 51.000 millones de la tabla PLE de n-gramas |
| Parametros activos | 6.000 millones (6B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos MoE enrutados, 48 capas, 512 expertos por capa), FP8 E4M3 (tabla PLE de n-gramas y expertos enrutados de MTP con escalas por bloque 128x128), BF16 (atencion, HyperConnections, expertos compartidos, routers, torre de vision, `embed_tokens`, `lm_head` y capas MTP no expertas) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (heredada del modelo base) |
| Formato de pesos | safetensors (66 shards, 132,64 GB / 123,53 GiB) |

## Arquitectura y entrenamiento

El modelo base combina un backbone transformer con capas MoE enrutadas de 512 expertos por capa en 48 capas, atencion híbrida con Gated DeltaNet y QSA, y modulos HyperConnections. Incluye ademas MTP (multi-token prediction) con expertos enrutados propios y una tabla de embeddings PLE de 128 shards. La torre de vision (`model.visual`) esta integrada en el grafo multimodal.

La cuantizacion se aplico con NVIDIA Model Optimizer 0.49.0 en modo `MIXED_PRECISION`. Los expertos MoE se pasaron a NVFP4 con pesos E2M1, escalas de bloque F8_E4M3 de tamano de grupo 16, `weight_scale_2` alineado en `gate_proj`/`up_proj` y `input_scale` calibrado por capa. La tabla PLE se cuantizo a FP8 E4M3 con una escala global BF16 de 0,000199318. Los expertos MTP se dejaron en FP8 con escalas por bloque. La calibracion uso 256 secuencias de 1024 tokens (262.144 tokens) equilibradas entre llamadas a herramientas (`glaive-function-calling-v2`), razonamiento, codigo, instrucciones en chino (`coig-cqia`) y prosa en ingles (`wikitext-103`). No se informa de datos de entrenamiento del modelo base ni de fases de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en modalidad image-text-to-text.
- Procesamiento de imagenes combinadas con texto (entrada multimodal).
- Razonamiento y ejecucion de tareas de agente, con etiquetas de modo de razonamiento segun el modelo base.
- Llamadas a herramientas (tool calling), segun la orientacion del modelo base y la calibracion con `glaive-function-calling-v2`.
- Generacion de codigo, respaldada por el esquema `qwen4_exp` y la calibracion con datos de codigo.
- Capacidad multilingue (chino e ingles presentes en la calibracion), sin lista oficial de idiomas.
- Prediccion multi-token (MTP) para decodificacion acelerada.

## Casos de uso

- Agentes de atencion al cliente: el modelo gestiona conversaciones con herramientas externas y entrada de imagen (capturas, documentos escaneados) gracias a su soporte image-text-to-text y tool calling.
- Automatizacion de back-office con documentos: la torre de vision y el formato NVFP4 permiten procesar facturas o formularios en B200 y conjugar extraccion estructurada con razonamiento multi-paso.
- Copilotos de codigo en produccion: el modelo base esta especializado en flujos de agente y la calibracion incluye datos de codigo, por lo que es razonable integrarlo en pipelines de asistencia con ejecucion de herramientas; requiere validacion por no haber benchmarks publicados.
- Investigacion en cuantizacion: el modelo sirve como referencia reproducible de NVFP4 mixto con metricas de similitud coseno (0,9955 en expertos, 0,9996 en PLE y 0,99965 en MTP) para evaluar degradacion frente a BF16.
- Despliegue de agentes multimodales en DGX B200: la reduccion de 360 GB a 132,6 GB hace viable la carga completa en un nodo de 8 GPUs con hugeness de memoria.
- Evaluacion comparativa de esquemas de cuantizacion: al replicar el esquema de tensores de nvidia/Qwen3.8-Flash-Next-NVFP4 (299.545/299.545 claves coincidentes), permite A/B tests entre checkpoints bajo el mismo runtime.
- Generacion de descripciones o respuestas sobre imagenes en entornos de investigacion: util como comprobar la calidad practica de NVFP4 en el tower de vision sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

| Metrica de verificacion | Valor |
|---|---|
| Paridad de claves de tensores vs nvidia/Qwen3.8-Flash-Next-NVFP4 | 299.545 / 299.545 (0 faltantes, 0 extra) |
| Similitud coseno de dequantizacion NVFP4 (48 capas, `gate_proj`) | media 0,995506; minimo 0,995472 |
| Similitud coseno de dequantizacion NVFP4 (48 capas, `down_proj`) | media 0,995486; minimo 0,995460 |
| Similitud coseno de dequantizacion PLE FP8 | media 0,999647; minimo 0,999646 |
| Similitud coseno de dequantizacion MTP FP8 | media 0,999649 |

## Requisitos de hardware

- Peso en disco: 132,64 GB (123,53 GiB) en 66 shards safetensors.
- VRAM: no disponible como cifra oficial; el peso en disco minimo sugiere al menos ~124 GiB solo para pesos, mas cache KV, activaciones y torre de vision, por lo que no cabe en GPUs de consumo individual.
- GPU recomendadas: NVIDIA B200 o H200/H100 en nodos de 8 GPUs (p. ej. DGX), dado el tamano del checkpoing y el uso de NVFP4.
- Consumer GPU: no cabe en RTX 4090, RTX 5090 ni similares; no se anuncia variante GGUF ni cuantizacion de menor precision para consumo.
- Opciones de despliegue: el repositorio usa la libreria Model Optimizer y el formato safetensors de NVIDIA; no se listan soporte oficial para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wzy2786/Agent-Venus-125BA6B-NVFP4 | 125B / 6B (+51B PLE) | NVFP4 mixto (132,6 GB) | no disponible | Qwen Community 1.0 | HF, 0 descargas, 0 likes |
| inclusionAI/Agent-Venus-125BA6B | 125B / 6B (+51B PLE) | BF16 (360,0 GB) | no disponible | Qwen Community 1.0 | HF (modelo base) |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | no disponible | NVFP4 (esquema equivalente) | no disponible | no disponible | HF |

## Limitaciones y advertencias

- No hay benchmarks publicados del modelo cuantizado ni del base; el impacto de la cuantizacion en tareas de agente solo esta medido por similitud coseno, no por evaluacion funcional.
- La tabla PLE de n-gramas se cuantiza a FP8; aunque la similitud coseno es 0,9996, no se ha verificado el efecto en generacion libre.
- No se indica soporte de context extensible ni longitud de contexto oficial; hay que consultar la model card del modelo base.
- Repositorio recien creado (0 descargas, 0 likes) y tamano de repo reportado en 0,0 GB pese a los 66 shards: hay que verificar que los ficheros pesados estan efectivamente subidos antes de usarlo.
- Licencia Qwen Community 1.0 con condiciones adicionales (uso comercial restringido y obligaciones de atribucion), heredada del modelo base; revisar el fichero LICENSE.
- Al ser una cuantizacion experimental de NVIDIA Model Optimizer 0.49.0, el runtime requiere versiones compatibles de CUDA y kernels NVFP4; no se garantiza portabilidad a otras GPUs.
- Riesgo de sesgo y alucinacion del modelo base; no se documentan mitigaciones en la model card del modelo cuantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wzy2786/Agent-Venus-125BA6B-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Modelo de referencia de esquema: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Licencia (LINK heredado): https://huggingface.co/wzy2786/Agent-Venus-125BA6B-NVFP4/blob/main/LICENSE
