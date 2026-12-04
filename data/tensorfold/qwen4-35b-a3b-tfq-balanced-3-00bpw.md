# TensorFold/Qwen4-35B-A3B-TFQ-Balanced-3.00bpw

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen (Alibaba). Esta ficha corresponde a la version cuantizada `TFQ-Balanced-3.00bpw`, publicada por TensorFold bajo licencia Apache-2.0. Se trata de un checkpoint de cuantizacion de 3.00 bits por peso (bpw) sobre los pesos nativos BF16 del modelo base, disenado para reducir el espacio en disco y la VRAM necesaria sin sacrificar demasiada calidad.

El modelo base combina una arquitectura MoE con 256 expertos enrutados mas un experto compartido, atencion hibrida (GatedDeltaNet + Indexed Attention), 4 conexiones Hyper-Connections, una torre de vision ViT de 27 capas y una cabeza MTP (Multi-Token Prediction) de una capa MoE. Incluye ademas una tabla de embeddings PLE (Per-Layer Embedding) con hashing de n-gramas de 128 shards que reside en RAM de host o en SSD mediante mmap.

La relevancia de esta variante radica en que permite ejecutar un modelo multimodal de aproximadamente 24.500 millones de parametros reales en una unica GPU de 24 GB (RTX 4090 o 3090) manteniendo capacidades completas de vision y MTP, con un KL de retencion de 0.049225 y un 93.55% de acuerdo top-1 respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida (GatedDeltaNet + Indexed Attention), 40 capas, 256 expertos enrutados + experto compartido, 4x Hyper-Connections, torre ViT de 27 capas, cabeza MTP de 1 capa MoE |
| Parametros totales | 24.485.178.003 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | A3B (aproximadamente 3.000 millones activos, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ TFP6 zero-LUT (int8 con signo nativo, pure-ALU); 3.00 bpw promedio enrutado, 5.5 bpw en expertos compartidos, floor duro de 2.0 bpw, L00 y L39 a 3.5 bpw; tensores no-MoE en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (TFQ TFP6); repo de 61.3 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas, 256 expertos enrutados y un experto compartido, complementada con 4 conexiones Hyper-Connections y una combinacion de GatedDeltaNet e Indexed Attention. Incorpora una torre de vision ViT de 27 capas para entrada image-text-to-text y una cabeza MTP de una capa MoE para decodificacion especulativa o prediccion multi-token. Una caracteristica distintiva es la tabla PLE (Per-Layer Embedding) de n-gramas con hashing, compuesta por 128 shards y 38.15 GiB, que en la capa 1 realiza unicamente un gather por token-ID sin matmuls.

Esta variante cuantizada ha sido producida por TensorFold mediante calibracion secuencial en dos etapas con Hessian-LDLQ-H ponderado por `w²` por experto, y una asignacion de tasas MCKP con Jacobiano SwiGLU atemperado. Las 30.720 matrices MoE enrutadas se cuantizan directamente desde BF16, mientras que los 1.266 tensores no-MoE se mantienen intactos en BF16/F32. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni sobre procesos de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno (tags `conversational`).
- Generacion y asistencia en codigo (tag `coding`).
- Procesamiento multimodal image-text-to-text mediante torre ViT de 27 capas.
- Prediccion multi-token (MTP) mediante cabeza MoE dedicada, util para decodificacion especulativa.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en estacion de trabajo local: con 18.91 GiB de VRAM en modo multimodal completo, el modelo cabe en una RTX 4090 o 3090 y permite procesar imagenes y texto en local sin depender de la nube, manteniendo la torre ViT activa.
- Generacion de codigo en local para desarrolladores: el tag `coding` y la ventana de contexto (no especificada) permiten integrar el modelo en editores o pipelines de revision, aprovechando el bajo footprint para entornos sin GPU de datacenter.
- Prototipado rapido de aplicaciones image-text-to-text: al ser un checkpoint Apache-2.0, se puede desplegar en demos y pruebas de concepto con requisitos de hardware de consumo, acelerando la iteracion sin costes de API.
- Despliegue en Apple Silicon: en Macs de 64 GB o 96 GB el modelo cabe completamente en memoria unificada (57.06 GiB), lo que lo hace adecuado para desarrollo en portatiles de gama alta sin GPU dedicada.
- Inferencia con contexto largo en RTX 5090: los 13.1 GiB de headroom de KV en una GPU de 32 GB permiten sesiones de conversacion o documentos extensos manteniendo multimodal y MTP activos.
- Servicio de atencion al cliente con imagenes: la combinacion de conversacion y vision permite gestionar tickets que incluyan capturas de pantalla o fotos, con la tabla PLE residiendo en RAM de host para no consumir VRAM.
- Evaluacion comparativa de cuantizaciones: investigadores pueden usar esta variante frente a las versiones Micro, Compact, Pro y Ultra del mismo autor para medir el impacto de la tasa de bits en tareas concretas, dado que se publican metricas de KL y top-1 agreement.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta metricas de retencion de la cuantizacion frente al modelo BF16:

| Metrica | Valor |
|---|---|
| Held-Out KL (A8) | 0.049225 |
| Top-1 agreement | 93.55% |
| Delta PPL | +0.251% |
| Shards verificados | 40/40 (XXH64) |

## Requisitos de hardware

- VRAM para inferencia: 18.91 GiB en modo multimodal completo con MTP; 16.48 GiB en modo solo texto sin ViT/MTP.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para multimodal completo; RTX 5090 (32 GB) para multimodal con contexto largo (13.1 GiB de headroom de KV).
- Cabe en GPU de consumo: si, en RTX 4090 y 3090 con aproximadamente 5.1 GiB de headroom de KV; en RTX 5090 con aproximadamente 13.1 GiB.
- Apple Silicon: cabe en Macs de 64 GB o 96 GB en memoria unificada (57.06 GiB totales); en Macs de 36 GB requiere mmap del PLE desde SSD.
- Almacenamiento: 57.06 GiB en disco, incluyendo 38.15 GiB de PLE que puede residir en RAM de host o en SSD via mmap sin consumir VRAM.
- Opciones de despliegue: no se especifican frameworks concretos (vLLM, llama.cpp, Ollama, TGI) en la informacion proporcionada; la model card menciona soporte para CUDA y Apple Silicon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM (multimodal) | Licencia | Notas |
|---|---|---|---|---|---|
| TFQ-Balanced-3.00bpw (este) | 24.485M reales (35B-A3B nominal) | no disponible | 18.91 GiB | Apache-2.0 | KL 0.049225, top-1 93.55%, delta PPL +0.251% |
| TFQ-Micro-2.00bpw | mismo base | no disponible | 15.15 GiB | Apache-2.0 | KL 0.117569, top-1 90.40%, delta PPL +2.132% |
| TFQ-Compact-2.50bpw | mismo base | no disponible | 17.03 GiB | Apache-2.0 | KL 0.073225, top-1 92.38%, delta PPL +0.432% |
| TFQ-Pro-4.00bpw | mismo base | no disponible | 22.66 GiB | Apache-2.0 | KL 0.028033, top-1 95.14%, delta PPL +0.128% |
| TFQ-Ultra-4.50bpw | mismo base | no disponible | 24.54 GiB | Apache-2.0 | KL 0.023324, top-1 95.59%, delta PPL +0.166% |

No se dispone de informacion sobre modelos comparables de otros autores en la documentacion proporcionada.

## Limitaciones y advertencias

- Al ser una cuantizacion a 3.00 bpw, existe una perdida medible de calidad frente al BF16: KL de 0.049225, top-1 agreement del 93.55% y un incremento de perplejidad del 0.251%. Para tareas sensibles a la precision puede ser preferible la variante Pro o Ultra.
- Los sesgos conocidos del modelo base no se documentan en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se aportan evaluaciones especificas en la model card.
- Limitaciones de contexto e idioma: no disponibles; la longitud de contexto y los idiomas soportados no se especifican.
- La tabla PLE de 38.15 GiB debe residir en RAM de host o en SSD via mmap; un sistema con poca RAM o almacenamiento lento puede degradar la latencia de forma significativa.
- El flag `inference: false` aparece en los metadatos de la model card, lo que puede indicar que el autor no garantiza la integridad del pipeline de inferencia en todas las configuraciones.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda verificar los terminos del modelo base Qwen4-35B-A3B y las atribuciones correspondientes.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria amplia del checkpoint.
- La fecha de creacion indicada (2026-12-04) y el nombre del modelo base deben tratarse con cautela; conviene verificar la disponibilidad real del modelo original antes de desplegar en produccion.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Balanced-3.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- TFQ Micro 2.00bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Micro-2.00bpw
- TFQ Compact 2.50bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Compact-2.50bpw
- TFQ Pro 4.00bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Pro-4.00bpw
- TFQ Ultra 4.50bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Ultra-4.50bpw
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Web de Qwen: https://qwenlm.github.io/
