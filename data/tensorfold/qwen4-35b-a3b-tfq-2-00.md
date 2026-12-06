# TensorFold/Qwen4-35B-A3B-TFQ-2.00

## Resumen

Qwen4-35B-A3B-TFQ-2.00 es un checkpoint cuantizado del modelo Qwen4-35B-A3B desarrollado por el colectivo TensorFold mediante su formato propietario TFQ (TensorFold Quantization), en su variante Micro de 2,00 bits por peso. El modelo base es un transformer MoE multimodal de Qwen con 40 capas, 256 expertos enrutados mas un experto compartido, torre de vision ViT de 27 capas y cabeza MTP de una capa MoE. La cuantizacion reduce el peso de las matrices MoE a un promedio de 2,00 bpw mientras mantiene intactos en BF16/F32 los 1.266 tensores no MoE (atencion, embeddings, lm_head, ViT y MTP).

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de aproximadamente 35.000 millones de parametros teoricos (24.485 millones reales en safetensors) en una unica GPU de 16 GB en modo solo texto o en una RTX 4090 de 24 GB con vision y MTP activos, gracias a que la tabla PLE de n-gramas hasheada de 38,15 GiB permanece en RAM de sistema o mapeada desde NVMe sin ocupar VRAM. El checkpoint se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial, y esta orientado a entornos con recursos limitados: Apple Silicon de memoria unificada, GPUs de consumo y estaciones de trabajo con una sola tarjeta.

La ficha describe exclusivamente lo publicado por el autor en la model card; los datos de rendimiento cualitativo del modelo base (benchmarks de razonamiento, codigo o matemáticas) no se incluyen en la informacion disponible y se marcan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (GatedDeltaNet + Indexed Attention, 4x Hyper-Connections, torre ViT de 27 capas, cabeza MTP de 1 capa MoE) |
| Parametros totales | 24.485.178.003 (safetensors reales); el nombre comercial indica 35B-A3B sobre el modelo base |
| Parametros activos | 3B (según denominacion A3B del modelo base; no verificado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ TFP6 zero-LUT con enteros con signo nativos (A8); 2,00 bpw promedio enrutado (rango 1,5-3,5 bpw), expertos compartidos a 4,5 bpw, tensores no MoE en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato TFQ propietario, requiere runtime TensorFold/TFQ) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atencion GatedDeltaNet con Indexed Attention, cuatro Hyper-Connections, una tabla PLE (Per-Layer Embedding) de n-gramas hasheada de 128 shards en la capa 1, una torre de vision ViT de 27 capas y una cabeza MoE MTP de una sola capa para decodificacion especulativa. La capa MoE contiene 256 expertos enrutados mas un experto compartido. Esta ficha no dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO del modelo base.

La cuantizacion aplicada por TensorFold actua sobre las 30.720 matrices MoE enrutadas, partiendo de los pesos BF16 nativos, mediante un procedimiento secuencial calibrado en dos etapas con Hessian-LDLQ-H ponderado por w² por experto, junto con una asignacion de tasas MCKP basada en el jacobiano templado de SwiGLU. Las capas L00 y L39 se protegen a 2,5 bpw y los expertos compartidos se mantienen a 4,5 bpw. Los 1.266 tensores no MoE (atencion, embeddings, lm_head, ViT y MTP) permanecen en BF16/F32 sin tocar. El formato TFP6 usa una representacion zero-LUT puramente ALU con enteros con signo de 8 bits.

## Capacidades

- Generacion de texto conversacional y multimodal (pipeline image-text-to-text declarado en Hugging Face).
- Procesamiento de imagenes mediante la torre ViT de 27 capas (modo multimodal completo en 24 GB de VRAM).
- Razonamiento multi-paso y modo thinking heredado del modelo base (las etiquetas think no se detallan en la informacion disponible).
- Generacion de codigo: el tag `coding` aparece en la model card del checkpoint.
- Tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el modelo base Qwen4 suele soportarlo.
- Capacidades de agente y multi-step reasoning: no confirmadas en la informacion disponible.
- Decodificacion especulativa mediante la cabeza MTP de una capa MoE incluida en el checkpoint.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente de codigo en estacion de trabajo con GPU de 16 GB: el checkpoint en modo solo texto ocupa 12,72 GiB de VRAM y deja 3,3 GiB para cache KV, lo que permite autocompletado y refactorizacion sobre repositorios medianos en una RTX 4060 Ti 16GB o RTX 4080.
- Atencion al cliente multimodal en una RTX 4090: con 15,15 GiB de VRAM y 8,8 GiB de margen KV, se pueden gestionar conversaciones multi-turno con capturas de pantalla o documentos escaneados sin salir de una unica GPU.
- Despliegue en Apple Silicon de 64 GB o 96 GB: el checkpoint completo (53,30 GiB) cabe residente en memoria unificada, lo que habilita prototipado local de agentes con vision en Mac Studio sin servidor dedicado.
- Procesamiento por lotes de documentos con imagenes en un servidor con NVMe: la tabla PLE de 38,15 GiB se mapea desde SSD y libera VRAM para el resto del pipeline, permitiendo clasificacion y extraccion de datos en entornos con una sola GPU de 24 GB.
- Evaluacion comparativa de cuantizaciones: al existir variantes de 2,00, 2,50, 3,00, 4,00 y 4,50 bpw del mismo modelo, se puede medir la degradacion (KL retenido, top-1, delta de perplejidad) y elegir el punto de equilibrio para cada tarea.
- Generacion de codigo en produccion con tool calling: si se confirma el soporte del modelo base, el checkpoint puede integrarse en pipelines de CI/CD para revision automatica de parches, aunque la cuantizacion a 2 bpw exige validacion previa de la calidad en la tarea concreta.
- Inferencia en el borde con GPU de consumo: el modo solo texto en 16 GB permite desplegar el modelo en estaciones de trabajo sin aceleradores de datacenter, manteniendo la torre ViT y el MTP fuera de VRAM.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de la cuantizacion frente al modelo base BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Held-out KL (A8) | 0,117569 |
| Top-1 agreement | 90,40 % |
| Delta de perplejidad | +2,132 % |
| Shards verificados | 40/40 con XXH64 |
| VRAM GPU (multimodal + MTP) | 15,15 GiB |
| VRAM GPU (solo texto) | 12,72 GiB |
| Espacio total en disco | 53,30 GiB (incluye 38,15 GiB de PLE en CPU) |
| Tamano BF16 de referencia | 105,85 GiB |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 15,15 GiB para multimodal completo con MTP; 12,72 GiB en modo solo texto (ViT y MTP descargados).
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para multimodal completo con aproximadamente 8,8 GiB de margen KV; RTX 5080, RTX 4080 o RTX 4060 Ti 16GB para modo solo texto con aproximadamente 3,3 GiB de margen KV.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o 24 GB, siempre que se disponga de al menos 64 GB de RAM de sistema o NVMe para la tabla PLE.
- Apple Silicon: Mac de 64 GB o 96 GB con memoria unificada para ejecucion 100 % residente; Mac de 24-36 GB con PLE mapeada desde SSD.
- Opciones de despliegue: el formato TFQ requiere el runtime TensorFold/TFQ (repositorios en GitHub). No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | VRAM minima | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-TFQ-2.00 (esta ficha) | 24,49B reales / 35B-A3B nominales | no disponible | 2,00 bpw TFQ | 12,72 GiB (texto) / 15,15 GiB (multimodal) | Apache-2.0 | Hugging Face, runtime TFQ |
| Qwen4-35B-A3B-TFQ-Compact-2.50bpw | 24,49B reales | no disponible | 2,50 bpw TFQ | 14,60 GiB / 17,03 GiB | Apache-2.0 | Hugging Face, runtime TFQ |
| Qwen4-35B-A3B-TFQ-Balanced-3.00bpw | 24,49B reales | no disponible | 3,00 bpw TFQ | 16,48 GiB / 18,91 GiB | Apache-2.0 | Hugging Face, runtime TFQ |
| Qwen4-35B-A3B BF16 (base) | 24,49B reales | no disponible | BF16 | 105,85 GiB en disco | Apache-2.0 | Hugging Face |

Las variantes de la misma familia permiten comparar el compromiso entre calidad retenida (KL de 0,117569 en 2,00 bpw frente a 0,049225 en 3,00 bpw) y huella de memoria. No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,00 bpw degrada la fidelidad: 90,40 % de acuerdo top-1 y +2,132 % de perplejidad frente al BF16, lo que puede afectar a tareas sensibles como matematicas o codigo de precision.
- El checkpoint requiere el runtime TFQ/TensorFold, no estandar; no se puede cargar directamente en vLLM, llama.cpp u otros motores convencionales segun la informacion disponible.
- La tabla PLE de 38,15 GiB debe residir en RAM de sistema o NVMe mapeado; en equipos con menos de 64 GB de RAM el rendimiento dependera del ancho de banda del SSD.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos generativos; la cuantizacion agresiva puede incrementarlo y no se ha medido en la informacion disponible.
- Idiomas soportados: no disponibles; el modelo base Qwen suele ser multilingue, pero no se confirma para este checkpoint.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del runtime TFQ.
- La model card declara `inference: false` en los metadatos, lo que puede indicar que el checkpoint no esta listo para inferencia directa en Hugging Face sin el runtime especifico.
- No se han publicado benchmarks de tareas; la idoneidad para produccion debe validarse empiricamente antes de desplegar.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.00
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Compact 2,50 bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Compact-2.50bpw
- Variante Balanced 3,00 bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Balanced-3.00bpw
- Variante Pro 4,00 bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Pro-4.00bpw
- Variante Ultra 4,50 bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Ultra-4.50bpw
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Web de Qwen: https://qwenlm.github.io/
