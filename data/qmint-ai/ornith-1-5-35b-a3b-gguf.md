# qmint-ai/Ornith-1.5-35B-A3B-GGUF

## Resumen

Ornith-1.5-35B-A3B-GGUF es la cuantizacion en formato GGUF del modelo base ornith-ai/Ornith-1.5-35B-A3B, un modelo de lenguaje de tipo mixto de expertos (MoE) con 35B de parametros totales y aproximadamente 3B activos por token. La cuantizacion la firma qmint-ai y esta disenada para ejecutar el modelo en GPUs de 16 GB y Macs de 16 GB mediante llama.cpp sin parches en tiempo de ejecucion.

El repositorio ofrece dos variantes principales: QM-IQ2_S (12,53 GiB) y QM-IQ2_XXS (9,54 GiB). Ambas mantienen las proyecciones activas del modelo en precision alta (Q8_0/Q6_K y gates en F32) y restringen la compresion de 2-3 bits a los tensores de expertos MoE enrutados, lo que segun el autor reduce la degradacion frente a cuantizaciones comunitarias equivalentes. El modelo tiene licencia MIT, lo que facilita su uso comercial.

Su relevancia actual radica en que permite desplegar un MoE de 35B en hardware de consumo moderno con contexto de 32K y soporte de tool calling, algo historicamente reservado a GPUs de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (30 Gated DeltaNet + 10 atencion GQA) con 256 expertos |
| Parametros totales | 34.660.610.688 (~34,7B) |
| Parametros activos | ~3B (segun el nombre del modelo y la model card) |
| Longitud de contexto | 32.768 tokens verificados en la configuracion recomendada |
| Tipos de cuantizacion | GGUF IQ2_S (12,53 GiB) e IQ2_XXS (9,54 GiB); internamente Q8_0, Q6_K, Q5_K y F32 en capas seleccionadas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); existe una variante MLX 3-bit en otro repositorio |
| Capas y tensores | 40 bloques limpios (sin blk.40 MTP), 733 tensores |
| Calibracion | imatrix con calibracion de logits en 1x RTX 5090 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida de 40 capas: 30 capas de Gated DeltaNet (mecanismo de estado recurrente lineal) combinadas con 10 capas de atencion GQA y una capa MoE con 256 expertos y aproximadamente 3B de parametros activos por token. Este diseno busca reducir el coste de atencion en contextos largos manteniendo la capacidad de un modelo de 35B.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion de qmint-ai elimina la capa de borrador MTP (blk.40) no utilizada, mantiene las 252 proyecciones activas del bloque Spine en Q8_0/Q6_K y 140 gates de router y DeltaNet en F32, y centraliza la compresion de baja precision en los 120 tensores de expertos MoE enrutados. La calibracion se realizo con imatrix sobre una RTX 5090.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento activado por defecto mediante etiquetas think.
- Razonamiento de multiples pasos con presupuesto de razonamiento configurable (--reasoning-budget).
- Soporte de tool calling y function calling mediante plantilla Jinja (--jinja).
- Uso en agentes y CLIs de programacion compatibles con API OpenAI (OpenCode, Cline, Roo Code, Aider, Hermes).
- Contexto largo verificado: 5/5 en prueba de aguja en pajar (NIAH) a 64K y 100/100 en tool-calling.
- Capacidades multilingues: no disponible.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Asistente de programacion local: el modelo puede integrarse en CLIs como OpenCode o Aider apuntando a llama-server en localhost:8080/v1, con tool calling y 32K de contexto, sin enviar codigo a servicios externos.
- Razonamiento STEM en equipos de 16 GB: con --reasoning-budget 3584 y max_tokens de al menos 5120, el modelo resuelve problemas de GPQA-Diamond en GPUs y Macs de 16 GB, alcanzando un 71,7% en la variante IQ2_XXS.
- Atencion al cliente multirrotuno: la ventana de 32K permite mantener conversaciones largas con historial e instrucciones de sistema en un solo servidor llama.cpp.
- Agentes automatizados de varios pasos: el soporte de function calling y la prueba NIAH a 64K lo hacen adecuado para pipelines que consultan herramientas y mantienen estado.
- Procesamiento de documentos largos en local: resumen y extraccion sobre textos de hasta 32K tokens en un Mac de 16 GB a 36,3 t/s.
- Generacion creativa: el autor recomienda --temp 1.0 para tareas creativas, aprovechando el modo de razonamiento desactivado o con presupuesto bajo.
- Prototipado de investigacion en IA: permite experimentar con un MoE de 35B en hardware de consumo bajo licencia MIT.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion:

| Metrica | QM-IQ2_S (12,53 GiB) | QM-IQ2_XXS (9,54 GiB) | Q8_0 (35,22 GiB) |
|---|---|---|---|
| Wiki KLD (menor es mejor) | 0,1313 (85,0% Top-1) | 0,2465 (78,9% Top-1) | referencia |
| 4-Bench (/1240) | 817/1240 (65,9%) | 780/1240 (62,9%) | equivalente segun autor |
| Tool-Call | 100/100 | 100/100 | no disponible |
| 64K NIAH | 5/5 | 5/5 | no disponible |
| GPQA-Diamond (con presupuesto de razonamiento 3584) | no disponible | 71,7% (4096 cap) / 75,3% (5120) | 74/198 truncados sin presupuesto |

| Rendimiento | QM-IQ2_S | QM-IQ2_XXS |
|---|---|---|
| pp512 / tg128 en RTX 5090 | 10.803,6 / 279,6 t/s | no disponible |
| pp512 / tg128 en M4 16 GB | no disponible | 429,4 / 36,3 t/s |
| tg en M5 Pro | no disponible | 80,8 t/s |
| MLX 3-bit en M5 Pro (repo hermano) | - | 74,3 t/s a 15,34 GiB |

## Requisitos de hardware

- VRAM/RAM para inferencia: 12,53 GiB con IQ2_S (objetivo GPU de 16 GB o 24 GB de RAM) y 9,54 GiB con IQ2_XXS (objetivo Mac de 16 GB o GPU de 12 GB).
- En Mac M4 de 16 GB, IQ2_XXS ocupa 9,77 GiB de Metal y 10,11 GiB de RSS a contexto de 32K, dejando 2,07 GiB libres bajo el limite de macOS 26.7.3.
- GPUs recomendadas: RTX 5090 (referencia de calibracion y velocidad maxima); cualquier GPU de 16 GB o mas para IQ2_S; GPU de 12 GB para IQ2_XXS.
- Cabe en GPU de consumo: si, en RTX 4090/5090 y en Apple Silicon de 16 GB o mas.
- Opciones de despliegue: llama.cpp (>= b8149; recomendado >= b8287 para presupuesto de razonamiento), LM Studio, Ollama con build compatible con qwen35moe, llama-server.
- Parametros recomendados: -ngl 99 -fa on -c 32768 -ctk q8_0 -ctv q8_0 --jinja --temp 0.6 --top-p 0.95 --top-k 20 --min-p 0.0.
- Tamano del repo: 23,7 GB; descargas registradas: 3.203.

## Comparativa con modelos similares

| Cuantizacion | Tamano | Bloques | Precision capas activas | Wiki KLD vs Q8_0 | Fuente |
|---|---|---|---|---|---|
| QM-IQ2_S (este repo) | 12,53 GiB | 40 (limpio) | Q8_0/Q6_K + gates F32 | 0,1313 | qmint-ai |
| QM-IQ2_XXS (este repo) | 9,54 GiB | 40 (limpio) | Q8_0/Q6_K/Q5_K + gates F32 | 0,2465 | qmint-ai |
| bartowski (GGUF comunitario) | 9,5-13 GiB | 41 (incluye blk.40 MTP) | Q2_K/Q3_K/Q4_K en DeltaNet | mayor segun autor | bartowski |
| mudler APEX-I-Mini | 9,5-13 GiB | no disponible | Q2_K/Q3_K/Q4_K en DeltaNet | mayor segun autor | mudler |
| MLX 4-bit oficial | 18,17 GiB | no disponible | no disponible | referencia MLX | qmint-ai (MLX-3bit) |
| QM MLX-3bit (repo hermano) | 14,37 GiB | no disponible | no disponible | -18,8% vs MLX 4-bit | qmint-ai |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de truncamiento en modo de razonamiento: sin --reasoning-budget, el modelo puede agotar el limite de tokens en tareas STEM; incluso Q8_0 trunco 74 de 198 ejecuciones en GPQA-Diamond con un limite de 4096.
- La calidad de la cuantizacion de 2 bits depende de la calibracion con imatrix y un solo GPU; el autor no publica evaluaciones independientes.
- El modelo base no documenta los idiomas soportados ni la composicion de su dataset de entrenamiento.
- Los benchmarks publicados provienen del autor de la cuantizacion, no de una evaluacion independiente, y se limitan a Wiki KLD, 4-Bench, NIAH, tool calling y GPQA-Diamond.
- Algunos datos de IQ2_S en GPQA-Diamond no estan disponibles; las cifras de 71,7% y 75,3% corresponden exclusivamente a IQ2_XXS.
- La licencia MIT permite uso comercial, pero no se detallan restricciones adicionales del modelo base.
- El modo MLX 3-bit requiere macOS y Apple Silicon; no es portable a Linux o Windows.
- No se documentan sesgos conocidos; no disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qmint-ai/Ornith-1.5-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Variante MLX 3-bit: https://huggingface.co/qmint-ai/Ornith-1.5-35B-A3B-MLX-3bit
- Configuracion OpenCode: https://opencode.ai/config.json (esquema referenciado en la model card)
- llama.cpp: no disponible en la informacion proporcionada
