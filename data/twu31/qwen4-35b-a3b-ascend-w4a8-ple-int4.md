# Twu31/Qwen4-35B-A3B-Ascend-W4A8-PLE-INT4

## Resumen

Qwen4-35B-A3B-Ascend-W4A8-PLE-INT4 es una cuantizacion comunitaria del modelo Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del checkpoint base) publicada por el usuario Twu31. El checkpoint esta optimizado para aceleradores Ascend de Huawei (910B2 y A3) mediante cuantizacion mixta W4A8 y una cuantizacion INT4 agrupada de la tabla de embeddings n-gram PLE, que en el modelo original ocupa 20.480 millones de valores en BF16.

El objetivo es liberar memoria HBM para cache KV en un unico Ascend 910B2 de 64 GB: segun la model card, se ahorran 10,73 GiB de memoria del modelo y la cache KV disponible pasa de 10,42 a 21,15 GiB (2,03x), manteniendo el 98,4% de la velocidad de decodificacion del checkpoint de referencia. Es relevante para despliegues de inferencia en hardware Ascend, donde la memoria es el cuello de botella principal para contextos largos y concurrencia.

Se distribuye en safetensors (37,34 GB de shards) con licencia Apache 2.0, soporte declarado de ingles y chino, y requiere un stack especifico de vLLM-Ascend con parche y kernel Triton incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con tabla de embeddings n-gram PLE |
| Parametros totales | 35B (segun nomenclatura del modelo base; no se detalla el desglose exacto) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 16.384 tokens (limite probado en la model card) |
| Tipos de cuantizacion | W4A8 mixta (herencia del checkpoint Eco-Tech) + INT4 agrupado en la tabla PLE |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (37,34 GB / 34,78 GiB de shards) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso equivalente. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo base Qwen/Qwen4-35B-A3B y no se reproduce aqui.

La innovacion de esta variante es la cuantizacion de la tabla de embeddings n-gram PLE: los 20.480 millones de valores pasan de BF16 a INT4 agrupado, y un kernel Ascend decodifica solo las filas que cada peticion necesita. El resto de pesos proviene del checkpoint W4A8 de Eco-Tech sin cambios. El repositorio incluye un parche de PLE, un kernel Triton (`rows8.py`) y lanzadores para 910B2 y A3, con verificacion de hashes del codigo parcheado antes de cargar pesos. El stack probado usa CANN 9.3.0.P253, torch_npu 2.10.0.post7 y una build fijada de vLLM-Ascend sobre Linux ARM64.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la model card).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a los idiomas declarados (en, zh).
- Capacidad especial: decodificacion selectiva de filas de la tabla PLE en NPU Ascend, que permite mantener la tabla completa en el dispositivo sin sacrificar cache KV.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat en un unico Ascend 910B2: con 21,15 GiB de cache KV disponible (frente a 10,42 GiB del checkpoint INT8 de referencia), el modelo puede atender conversaciones multi-turno mas largas o mas concurrentes sin salir de un solo dispositivo.
- Procesamiento de documentos largos en chino o ingles: el limite probado de 16.384 tokens permite resumir o extraer informacion de articulos, informes y contratos en una sola pasada.
- Despliegue en Ascend A3 con TP2 + EP: el checkpoint es unico para 910B2 y A3, lo que simplifica la gestion de artefactos en flotas heterogeneas; en A3 se liberan 5,37 GiB por die y la cache KV sube de 20,03 a 25,40 GiB por die.
- Generacion de codigo asistida en entornos con hardware Ascend: el modelo base es un MoE de 35B con 3B activos, adecuado para autocompletado y explicacion de codigo en pipelines internos con NPU.
- Evaluacion de cuantizacion en produccion: util como referencia para medir el impacto de INT4 en la tabla PLE frente a INT8 en tareas de generacion de texto, con datos de velocidad y memoria ya publicados.
- Inferencia por lotes en un solo nodo: con cuatro flujos simultaneos se midieron 50,78 tok/s en los primeros cuatro lotes y 117,72 tok/s en los doce siguientes, lo que sirve para dimensionar cargas batch moderadas.
- Prototipado de agentes con contexto largo en chino: aunque no se documenta tool calling, el contexto ampliado y el soporte zh permiten experimentar con tareas de extraccion y resumen multi-turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de servicio en Ascend:

| Escenario | Memoria del modelo ahorrada | Cache KV disponible | Decodificacion en caliente (1 flujo) |
|---|---|---|---|
| 910B2 64 GB, TP1 | 10,73 GiB | 10,42 -> 21,15 GiB | 49,45 -> 48,67 tok/s |
| A3, dos dies de 64 GiB, TP2 + EP | 5,37 GiB por die | 20,03 -> 25,40 GiB por die | 47,61 -> 45,49 tok/s |

Otros datos reportados: pico de HBM muestreado en 910B2 de 59.537 a 59.557 MiB; tiempo hasta el primer texto de 72,75 s en la primera peticion (con compilacion en curso) frente a 4,74 s del baseline ejecutado despues con caches pobladas, por lo que la comparacion de arranque en frio no es justa; throughput de cuatro flujos de 119,21 -> 88,54 tok/s en la comparacion completa de 16 lotes.

## Requisitos de hardware

- VRAM/HBM estimada: 32,10 GiB de memoria de carga del modelo en un Ascend 910B2 de 64 GB; shards de pesos de 37,34 GB (34,78 GiB).
- GPU/NPU recomendadas: Ascend 910B2 de 64 GB (un dispositivo, TP1) o Ascend A3 con dos dies de 64 GiB (TP2 + EP).
- Compatibilidad con GPU consumer: no disponible; el checkpoint esta orientado a NPU Ascend. El autor publica checkpoints separados para NVIDIA (Qwen4 LowLatency y Qwen4 Select).
- Opciones de despliegue: vLLM-Ascend con imagenes fijadas (`quay.io/ascend/vllm-ascend:qwen4-35b-a3b` para 910B2 y `quay.io/ascend/vllm-ascend:qwen4-35b-a3b-a3` para A3), lanzadores `serve_910b.py` y `serve.py`, `--trust-remote-code` obligatorio, CANN 9.3.0.P253 y torch_npu 2.10.0.post7. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 48,67 tok/s en decodificacion en caliente de un flujo en 910B2; 45,49 tok/s en A3; 88,54 tok/s con cuatro flujos en la comparacion de 16 lotes.
- Puertos locales que deben quedar libres: 18440, 19850, 29950 y HCCL 61300-61399.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Twu31/Qwen4-35B-A3B-Ascend-W4A8-PLE-INT4 | 35B totales, 3B activos | 16.384 (probado) | W4A8 + PLE INT4 | Apache 2.0 | Ascend 910B2 / A3 |
| Eco-Tech/Qwen4-35B-A3B-w4a8 | 35B totales, 3B activos | no disponible | W4A8 con tabla PLE INT8 | no disponible | Ascend |
| Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency | 35B totales, 3B activos | no disponible | INT4 GPTQ | no disponible | NVIDIA GPU |
| Twu31/Qwen4-35B-A3B-INT4-W4A16-GPTQ-Style-Select | 35B totales, 3B activos | no disponible | W4A16 GPTQ | no disponible | NVIDIA GPU |

La ventaja diferencial frente al checkpoint W4A8 de Eco-Tech es la mayor cache KV disponible (2,03x en 910B2) con una perdida de velocidad de decodificacion del 1,6%. Frente a los checkpoints para NVIDIA del mismo autor, la diferencia es el hardware objetivo y la tecnica de cuantizacion, no el modelo base.

## Limitaciones y advertencias

- Build no oficial: el propio autor indica que es una release comunitaria independiente y no una publicacion de Qwen.
- Requiere `--trust-remote-code`, un parche de PLE y un kernel Triton; conviene revisar el codigo descargado antes de ejecutarlo.
- Dependencia fuerte de versiones: CANN 9.3.0.P253, torch_npu 2.10.0.post7, Python 3.12, Linux ARM64 y una build fijada de vLLM-Ascend; cualquier cambio de tag puede romper la compatibilidad.
- Contexto maximo probado de 16.384 tokens; no se han validado contextos mayores ni mayor concurrencia.
- Arranque en frio lento: 72,75 s hasta el primer texto en la primera peticion por compilacion; el tiempo de calentamiento debe planificarse en produccion.
- Solo ingles y chino declarados; no hay datos de rendimiento en otros idiomas.
- No se han publicado benchmarks de calidad, por lo que no se cuantifica la degradacion por cuantizacion INT4 en la tabla PLE mas alla de la velocidad.
- Riesgo de alucinacion y sesgos: no documentados en la model card; son los heredados del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero el checkpoint base y el checkpoint W4A8 de origen deben verificarse por separado.
- El repositorio ocupa 37,4 GB; la descarga y el espacio temporal para compilacion y copia del plugin Ascend deben dimensionarse antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Twu31/Qwen4-35B-A3B-Ascend-W4A8-PLE-INT4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint W4A8 de Eco-Tech: https://www.modelscope.cn/models/Eco-Tech/Qwen4-35B-A3B-w4a8
- Checkpoint para NVIDIA LowLatency: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency
- Checkpoint para NVIDIA Select: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-W4A16-GPTQ-Style-Select
- Guia oficial de entorno Qwen4 en vLLM-Ascend: https://docs.vllm.ai/projects/ascend/en/latest/tutorials/models/Qwen4-35B-A3B.html
