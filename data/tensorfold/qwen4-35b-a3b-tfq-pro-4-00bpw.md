# TensorFold/Qwen4-35B-A3B-TFQ-Pro-4.00bpw

## Resumen

Qwen4-35B-A3B-TFQ-Pro-4.00bpw es un checkpoint cuantizado del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por TensorFold mediante su formato propietario TFQ (TensorFold Quantization) en su variante TFP6, un esquema de cuantizacion nativo en int8 con signo y LUT cero (aritmetica pura ALU). El modelo base es un transformer MoE multimodal con 40 capas, 256 expertos enrutados mas un experto compartido, torre de vision ViT de 27 capas, atencion GatedDeltaNet e Indexed Attention, y una cabeza MTP (multi-token prediction) de una capa MoE. El checkpoint cuantizado conserva 24.485 millones de parametros en safetensors y reduce el peso en disco de 105,85 GiB (BF16) a 60,81 GiB.

La propuesta de valor de esta variante concreta es el equilibrio entre calidad y huella de memoria: con 4,00 bits por peso en las matrices enrutadas (y 5,5 bpw en el experto compartido), el checkpoint cabe en una GPU de 24 GB en modo solo texto (20,23 GiB) o en una RTX 5090 de 32 GB con multimodal y MTP completos (22,66 GiB). La tabla PLE (Per-Layer Embedding) de 38,15 GiB, que es una tabla de lookup n-grama hasheada sin matmuls, se mantiene en RAM de host o mapeada desde NVMe, por lo que no consume VRAM.

Frente a las otras variantes de la familia TFQ (Micro 2,00 bpw, Compact 2,50 bpw, Balanced 3,00 bpw, Ultra 4,50 bpw), esta version Pro es la que ofrece mejor relacion calidad/memoria para GPUs de consumo de gama alta: su KL retenido es 0,028033 y la concordancia top-1 con el modelo BF16 es del 95,14%, con un incremento de perplejidad de solo +0,128%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (40 capas, 256 expertos enrutados + experto compartido, GatedDeltaNet + Indexed Attention, torre ViT de 27 capas, cabeza MTP de 1 capa MoE, 4x Hyper-Connections) |
| Parametros totales | 24.485.178.003 (segun safetensors del checkpoint cuantizado) |
| Parametros activos | No disponible (el nombre del modelo base indica A3B, es decir, aproximadamente 3.000 millones activos, aunque no se confirma en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | TFQ Pro 4,00 bpw (TFP6 zero-LUT int8 con signo); matrices enrutadas entre 3,0 y 5,5 bpw, capas L00 y L39 a 4,5 bpw, expertos compartidos a 5,5 bpw; tensores no MoE (1.266) en BF16/F32 nativo |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards TFQ: 40 shards `.tffp6` autocontenidos con 30.840 tensores) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal. La arquitectura combina 40 capas con 256 expertos enrutados mas un experto compartido, cuatro conexiones Hyper-Connections, atencion GatedDeltaNet e Indexed Attention, una torre de vision ViT de 27 capas y una cabeza de prediccion multi-token (MTP) de una capa MoE. Ademas incluye una tabla PLE (Per-Layer Embedding) de lookup n-grama hasheada de 128 shards en la capa 1, que realiza unicamente gather por ID de token sin matmuls.

El proceso de cuantizacion de TensorFold aplica un esquema calibrado secuencial en dos etapas con Hessian-LDLQ-H ponderado por `w²` por experto, junto con una asignacion de tasa MCKP basada en el jacobiano de SwiGLU atemperado. Las 30.720 matrices MoE enrutadas se cuantizan directamente desde los pesos BF16 nativos, mientras que los 1.266 tensores no MoE (attention, embeddings, lm_head, ViT, MTP) se mantienen intactos en BF16/F32. El formato TFP6 usa enteros con signo de 8 bits sin tabla de lookup, lo que permite ejecucion con aritmetica pura en ALU. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (tags `conversational`).
- Razonamiento y generacion de codigo (tags `coding`).
- Procesamiento multimodal imagen-texto: pipeline `image-text-to-text` con torre ViT de 27 capas.
- Prediccion multi-token (MTP) mediante cabeza MoE dedicada, que puede habilitar decodificacion especulativa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Ejecucion en Apple Silicon (unified memory) y CUDA, segun los tags del repositorio.

## Casos de uso

- Asistente de codigo en local sobre GPU de consumo: el checkpoint cabe en una RTX 4090 o 3090 de 24 GB en modo solo texto (20,23 GiB de VRAM), lo que permite desplegar un modelo MoE de 24.500 millones de parametros para autocompletado y generacion de codigo sin depender de la nube.
- Analisis de documentos con imagenes: al conservar la torre ViT completa en BF16 y caber en una RTX 5090 de 32 GB con multimodal activo (22,66 GiB), el modelo puede procesar capturas, diagramas y documentos escaneados junto con texto en un unico flujo.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP de una capa MoE incluida en el checkpoint permite experimentar con decodificacion multi-token para reducir latencia en generacion larga.
- Despliegue en estaciones Mac de gran memoria: en Macs de 96 GB o 128 GB el checkpoint completo (60,81 GiB) reside en memoria unificada, y en equipos de 36 a 64 GB puede ejecutarse con la tabla PLE mapeada desde SSD, lo que facilita entornos de desarrollo sin GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: investigadores que comparan esquemas de cuantizacion pueden usar esta variante Pro (KL 0,028033, top-1 95,14%, delta de perplejidad +0,128%) como referencia de calidad casi sin perdida frente al BF16.
- Servicio de chat con contexto largo en una sola GPU: el margen de KV cache de aproximadamente 3,8 GiB en 24 GB (modo texto) o 9,3 GiB en 32 GB (multimodal) permite mantener conversaciones multi-turno con cache de atencion amplia.
- Fine-tuning ligero o adaptadores sobre el modelo cuantizado: al mantener los tensores no MoE en BF16 nativo, es posible aplicar adaptadores sobre las capas de atencion y lm_head sin tocar las matrices MoE cuantizadas.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad de la cuantizacion respecto al modelo BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

| Metrica | TFQ Pro 4,00 bpw | Referencia BF16 |
|---|---|---|
| KL retenido (A8) | 0,028033 | 0 (referencia) |
| Concordancia top-1 | 95,14% | 100% |
| Delta de perplejidad | +0,128% | 0% |
| VRAM GPU (multimodal + MTP) | 22,66 GiB | 105,85 GiB en disco (BF16) |
| VRAM GPU (solo texto) | 20,23 GiB | No disponible |
| Tamano total en disco | 60,81 GiB | 105,85 GiB |

Comparativa interna de la familia TFQ del mismo modelo base:

| Checkpoint | bpw | VRAM full / texto | KL (A8) | Top-1 | Delta PPL |
|---|---:|---:|---:|---:|---:|
| Micro | 2,00 | 15,15 / 12,72 GiB | 0,117569 | 90,40% | +2,132% |
| Compact | 2,50 | 17,03 / 14,60 GiB | 0,073225 | 92,38% | +0,432% |
| Balanced | 3,00 | 18,91 / 16,48 GiB | 0,049225 | 93,55% | +0,251% |
| Pro (este) | 4,00 | 22,66 / 20,23 GiB | 0,028033 | 95,14% | +0,128% |
| Ultra | 4,50 | 24,54 / 22,11 GiB | 0,023324 | 95,59% | +0,166% |

## Requisitos de hardware

- VRAM estimada: 22,66 GiB para multimodal + MTP completo; 20,23 GiB en modo solo texto (sin ViT ni MTP).
- GPU de 32 GB: RTX 5090, con aproximadamente 9,3 GiB de margen para KV cache.
- GPU de 24 GB: RTX 4090 o RTX 3090 en modo solo texto, con aproximadamente 3,8 GiB de margen para KV cache.
- La tabla PLE de 38,15 GiB no consume VRAM: reside en RAM de host o mapeada desde NVMe (se recomiendan 64 GB de RAM de host).
- Apple Silicon: Macs de 96 GB o 128 GB pueden mantener el checkpoint completo (60,81 GiB) residente en memoria unificada; Macs de 36 a 64 GB pueden ejecutarlo con la PLE mapeada desde SSD.
- Opciones de despliegue: no se especifican en la informacion proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato TFQ es propietario de TensorFold).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en tareas de modelos comparables en la informacion proporcionada. La comparacion posible es con las otras variantes de cuantizacion del mismo modelo base:

| Modelo | Parametros | Contexto | Calidad (top-1 / delta PPL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TFQ Pro 4,00 bpw (este) | 24.485 M | No disponible | 95,14% / +0,128% | Apache-2.0 | Hugging Face (0 descargas) |
| TFQ Balanced 3,00 bpw | No disponible | No disponible | 93,55% / +0,251% | Apache-2.0 | Hugging Face |
| TFQ Ultra 4,50 bpw | No disponible | No disponible | 95,59% / +0,166% | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B BF16 (base) | No disponible | No disponible | Referencia | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El checkpoint usa un formato de cuantizacion propietario (TFQ/TFP6) que requiere el ecosistema TensorFold; no es compatible directamente con runners estandar como llama.cpp, vLLM u Ollama, lo que limita las opciones de despliegue.
- La model card marca `inference: false`, lo que sugiere que la infraestructura de inferencia puede no estar publicada o validada en el momento de la publicacion.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validacion comunitaria del funcionamiento del checkpoint.
- La calidad no es identica al BF16: hay un 4,86% de discrepancias top-1 y un incremento de perplejidad de +0,128%, que puede acumularse en tareas de razonamiento largo o generacion de codigo.
- El checkpoint depende de una tabla PLE de 38,15 GiB en RAM de host o NVMe; un host con poca RAM o almacenamiento lento degradara la latencia de forma notable.
- Riesgo de alucinacion y sesgos: no hay informacion especifica sobre sesgos del modelo base en la documentacion proporcionada; se aplican los riesgos habituales de los modelos de lenguaje.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado fuera de los idiomas del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del formato TFQ antes de desplegar en produccion.
- La fecha de creacion del repositorio (2026-12-04) y la ausencia de datos de benchmarks de tareas impiden confirmar el rendimiento real en MMLU, HumanEval, GSM8K u otras evaluaciones estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Pro-4.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante TFQ Micro 2,00 bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Micro-2.00bpw
- Variante TFQ Compact 2,50 bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Compact-2.50bpw
- Variante TFQ Balanced 3,00 bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Balanced-3.00bpw
- Variante TFQ Ultra 4,50 bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Ultra-4.50bpw
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Sitio de Qwen: https://qwenlm.github.io/
