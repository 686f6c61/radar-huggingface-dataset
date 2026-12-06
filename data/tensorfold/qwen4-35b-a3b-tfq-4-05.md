# TensorFold/Qwen4-35B-A3B-TFQ-4.05

## Resumen

Qwen4-35B-A3B-TFQ-4.05 es un checkpoint cuantizado del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicado por TensorFold mediante su formato propietario TFQ (TensorFold Quantization) en su variante Pro a 4.00 bits por peso. El modelo base es un transformer MoE con 40 capas, 256 expertos enrutados mas un experto compartido, torre de vision ViT de 27 capas y cabeza MTP (multi-token prediction) de una capa MoE. El checkpoint resultante ocupa 60,81 GiB en disco frente a los 105,85 GiB del BF16 original, y requiere 22,66 GiB de VRAM para inferencia multimodal completa.

La innovacion principal del empaquetado es el uso del formato TFP6 (zero-LUT, ALU nativo, int8 con signo) combinado con una tabla de embeddings per-layer (PLE) de n-gramas hasheados de 38,15 GiB que reside en RAM de host o mapeada desde NVMe, sin consumir VRAM. Esto permite ejecutar el modelo completo en una unica GPU de 24 GB en modo solo texto o en una RTX 5090 de 32 GB con vision y MTP activos. La licencia Apache-2.0 del modelo base se mantiene.

El checkpoint esta pensado para desarrolladores que necesitan desplegar un MoE multimodal de gran tamano en hardware de consumo o en estaciones de trabajo con una sola GPU, manteniendo una calidad cercana al original: la divergencia KL retenida es 0,028033 y la tasa de coincidencia top-1 es del 95,14 % con un incremento de perplejidad del 0,128 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GatedDeltaNet + Indexed Attention, 40 capas, 256 expertos enrutados + 1 compartido, 4 Hyper-Connections, torre ViT de 27 capas, cabeza MTP de 1 capa MoE |
| Parametros totales | 24.485.178.003 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ TFP6 a 4.00 bpw (routed 3.0-5.5 bpw, shared 5.5 bpw, L00 y L39 a 4.5 bpw); tensor no-MoE en BF16/F32 nativo |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors + shards TFP6 propietarios (.tffp6) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas, 256 expertos enrutados y un experto compartido, complementado con cuatro Hyper-Connections, una tabla PLE de n-gramas hasheados de 128 shards en la capa 1, atencion hibrida GatedDeltaNet + Indexed Attention, una torre de vision ViT de 27 capas y una cabeza MTP de una capa MoE. El checkpoint TFQ no reentrena el modelo: cuantiza directamente desde los pesos BF16 nativos las 30.720 matrices MoE enrutadas mediante un procedimiento calibrado secuencial de dos etapas con Hessian-LDLQ-H ponderado por w² por experto y asignacion de tasa MCKP con jacobiano SwiGLU temperado. Las 1.266 tensores no-MoE (atencion, embeddings, lm_head, ViT, MTP) se mantienen intactos en BF16/F32.

La tabla PLE de 38,15 GiB no realiza matmuls (solo gather por token-ID), por lo que se mantiene fuera de la GPU en RAM de host o mapeada desde SSD. El resultado son 15,20 GiB en 40 shards TFP6 autocontenidos (30.840 tensores) mas 7,46 GiB de pesos BF16 en VRAM. No se documentan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO).

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Generacion de codigo (el modelo base esta etiquetado como "coding" en los tags).
- Procesamiento multimodal imagen-texto: la torre ViT de 27 capas permite entrada de imagenes en el pipeline image-text-to-text.
- Decodificacion con cabeza MTP (multi-token prediction) para acelerar la generacion.
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Despliegue local de un MoE multimodal en una RTX 4090 o 3090 de 24 GB en modo solo texto: el checkpoint ocupa 20,23 GiB de VRAM y deja 3,8 GiB para cache KV, lo que permite ejecutar el modelo sin infraestructura de centro de datos.
- Asistente de codigo en estacion de trabajo: el modelo base esta orientado a programacion y el checkpoint Pro mantiene una coincidencia top-1 del 95,14 % respecto al BF16, adecuado para autocompletado y revision en IDE con latencia de un solo GPU.
- Analisis de imagenes y documentos en una RTX 5090 de 32 GB: la torre ViT completa cabe en VRAM con 9,3 GiB de margen para KV, permitiendo pipelines de image-text-to-text en local.
- Prototipado de agentes conversacionales multi-paso: la cabeza MTP y el contexto conversacional del modelo base permiten cadenas de razonamiento con tool calling si el template del modelo base lo soporta.
- Servicio de inferencia en Mac Studio de 96 o 128 GB de memoria unificada: el modelo completo (60,81 GiB) reside al 100 % en RAM unificada, sin GPU dedicada, para equipos de investigacion con hardware Apple.
- Evaluacion comparativa de tecnicas de cuantizacion: el repo publica cinco anchos de bits (2,00 a 4,50 bpw) con metricas KL y top-1, util para estudiar el compromiso calidad-huella en MoE.
- Fine-tuning o experimentacion con adaptadores sobre el modelo cuantizado: al mantener los tensores no-MoE en BF16, es posible entrenar capas de atencion o cabezas sobre el checkpoint sin descuantizar el MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta metricas de fidelidad de cuantizacion frente al BF16 original:

| Metrica | Valor |
|---|---|
| Held-Out KL (A8) | 0,028033 |
| Top-1 agreement | 95,14 % |
| Delta de perplejidad | +0,128 % |
| Shards verificados XXH64 | 40/40 |

Comparativa interna de anchos de bits del mismo autor:

| Checkpoint | bpw | VRAM (completo / solo texto) | KL | Top-1 | Delta PPL |
|---|---:|---:|---:|---:|---:|
| Micro | 2,00 | 15,15 / 12,72 GiB | 0,117569 | 90,40 % | +2,132 % |
| Compact | 2,50 | 17,03 / 14,60 GiB | 0,073225 | 92,38 % | +0,432 % |
| Balanced | 3,00 | 18,91 / 16,48 GiB | 0,049225 | 93,55 % | +0,251 % |
| Pro (este) | 4,00 | 22,66 / 20,23 GiB | 0,028033 | 95,14 % | +0,128 % |
| Ultra | 4,50 | 24,54 / 22,11 GiB | 0,023324 | 95,59 % | +0,166 % |

## Requisitos de hardware

- VRAM para inferencia multimodal completa + MTP: 22,66 GiB; solo texto: 20,23 GiB.
- GPU recomendadas: RTX 5090 de 32 GB para multimodal completo; RTX 4090 o 3090 de 24 GB para solo texto.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (texto) y RTX 5090 (multimodal).
- RAM de host o NVMe: 38,15 GiB adicionales para la tabla PLE (no consume VRAM).
- Apple Silicon: 96 o 128 GB de memoria unificada para residencia completa (60,81 GiB); 36-64 GB con PLE mapeada desde SSD.
- Opciones de despliegue: el formato TFP6 es propietario de TensorFold; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible. El repo incluye herramientas en github.com/ashhart/TensorFold y github.com/ashhart/TFQ.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face | Referencia de calidad; 105,85 GiB en disco |
| Qwen4-35B-A3B-TFQ-4.05 (este) | 24,49B reales segun safetensors | no disponible | Apache-2.0 | Hugging Face | 60,81 GiB en disco, 22,66 GiB VRAM |
| TFQ-Ultra-4.50bpw (mismo autor) | idem | no disponible | Apache-2.0 | Hugging Face | 62,69 GiB, KL 0,023324, requiere 32 GB |
| TFQ-Balanced-3.00bpw (mismo autor) | idem | no disponible | Apache-2.0 | Hugging Face | 57,06 GiB, KL 0,049225, cabe en 24 GB completo |

No se dispone de datos de benchmarks de tareas para comparar con alternativas de otros autores (por ejemplo, otras familias MoE de 30-40B). La comparativa se limita a los propios checkpoints TFQ del mismo modelo base.

## Limitaciones y advertencias

- El formato TFP6 es propietario: requiere las herramientas de TensorFold y no es compatible con runtimes estandar como llama.cpp, vLLM u Ollama, lo que limita su portabilidad.
- La tabla PLE de 38,15 GiB debe residir en RAM o NVMe; en equipos con poca RAM el rendimiento se degrada por el acceso a disco.
- La cuantizacion introduce una divergencia medible (KL 0,028, top-1 95,14 %): no es lossless y puede afectar tareas sensibles a precision numerica.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Sesgos conocidos del modelo base: no documentados en la informacion disponible.
- Idiomas soportados: no disponible; conviene validar el comportamiento multilingue antes de produccion.
- Longitud de contexto: no disponible; el diseno del cache KV debe validarse empiricamente.
- Licencia Apache-2.0 permite uso comercial, pero el formato TFQ y las herramientas asociadas pueden tener condiciones adicionales no detalladas.
- El checkpoint tiene 54 descargas y 1 like en el momento de la consulta: ecosistema pequeno, menor soporte comunitario.
- La fecha de creacion (2026-12-04) y el nombre Qwen4 sugieren un modelo reciente; verificar compatibilidad con versiones actuales de transformers y tokenizers del modelo base.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.05
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Sitio de Qwen: https://qwenlm.github.io/
- Variante Micro 2.00bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Micro-2.00bpw
- Variante Compact 2.50bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Compact-2.50bpw
- Variante Balanced 3.00bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Balanced-3.00bpw
- Variante Ultra 4.50bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Ultra-4.50bpw
- Licencia: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.05/blob/main/LICENSE
