# TensorFold/Qwen4-35B-A3B-TFQ-Pro

## Resumen

Qwen4-35B-A3B-TFQ-Pro es un checkpoint cuantizado del modelo Qwen4-35B-A3B desarrollado por TensorFold mediante su formato propietario TFQ (TensorFold Quantization), en su variante TFP6 con precision de 4.00 bits por peso en las capas enrutadas. El modelo base es un transformer MoE multimodal de Qwen, con 40 capas, 256 expertos enrutados mas un experto compartido, torre de vision ViT de 27 capas y una cabeza MTP (multi-token prediction) de una capa MoE. La cuantizacion reduce el peso en disco de 105.85 GiB (BF16) a 60.81 GiB, manteniendo todas las 1.266 tensores no-MoE en BF16/F32 nativo.

El interes practico del checkpoint reside en su perfil de memoria: 22.66 GiB de VRAM para el modo multimodal completo con MTP, y 20.23 GiB en modo solo texto, lo que permite ejecutarlo en una unica GPU de 24 GB (RTX 4090/3090) en modo texto o en una RTX 5090 de 32 GB con vision completa. La tabla PLE (Per-Layer Embedding) de 38.15 GiB, que no realiza matmuls, reside en RAM de host o en NVMe con mmap.

La licencia es Apache-2.0 y el checkpoint se publica en formato safetensors/TFP6. El modelo base Qwen4-35B-A3B no esta disponible de forma independiente en la informacion proporcionada; los datos de parametros reales del checkpoint safetensors son 24.485.178.003.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GatedDeltaNet + Indexed Attention, 4x Hyper-Connections, torre ViT de 27 capas, cabeza MTP de 1 capa MoE |
| Parametros totales | 24.485.178.003 (segun safetensors del checkpoint) |
| Parametros activos | 3B (A3B en el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ TFP6 (4.00 bpw enrutado, 5.5 bpw compartido); soporta ejecucion A8 (Hadamard int8) y A16 (BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, TFP6 (shards `moe_L00.tffp6` a `moe_L39.tffp6`), BF16/F32 para tensores no-MoE |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados mas un experto compartido, segun la model card. Incorpora GatedDeltaNet e Indexed Attention, cuatro Hyper-Connections, una tabla PLE (Per-Layer Embedding) de n-gramas hasheada de 128 shards en la capa 1, una torre de vision ViT de 27 capas y una cabeza MTP de una capa MoE. El checkpoint TFQ-Pro no reentrena el modelo: cuantiza los pesos del modelo base.

La cuantizacion se realiza directamente desde los pesos BF16 nativos con un metodo calibrado secuencial en dos etapas: un escaneo de sensibilidad SwiGLU Jacobiano de 40 capas sobre 64 x 1024 tokens estratificados, seguido de una asignacion de tasas MCKP temperada por matriz (minimo 3.0 bpw, maximo 5.5 bpw, potencia 0.75, suelo del 10% en la mediana, L00 y L39 a 4.5 bpw, L01..L38 a 3.975 bpw, expertos compartidos a 5.5 bpw). La calibracion usa 192 x 1024 tokens (196.608) sobre prosa, codigo, matematicas y chat, con Hessian-LDLQ-H de dos etapas y pulido de coordenadas ponderado por Hessiano. Las 30.720 matrices MoE enrutadas se cuantizan; los 1.266 tensores no-MoE permanecen intactos en BF16/F32. Los 40 shards estan verificados con XXH64 (40/40 OK).

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Razonamiento y generacion de codigo (tag `coding`).
- Procesamiento multimodal imagen-texto: pipeline `image-text-to-text` con torre ViT de 27 capas.
- Decodificacion con cabeza MTP (multi-token prediction) de una capa MoE.
- Ejecucion en Apple Silicon (tag `apple-silicon`) y CUDA (tag `cuda`).
- Ejecucion con activaciones int8 via Hadamard 128x128 (`tfp6_a8`) o BF16 (`tfp6_a16`).
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en una unica RTX 4090 o 3090 (24 GB): el modo solo texto ocupa 20.23 GiB de VRAM con unos 3.8 GiB de margen para KV cache, lo que permite servir un MoE de 35B en hardware de consumo.
- Asistente de codigo en estacion de trabajo: el tag `coding` y la ventana de contexto (no disponible) permiten integrar el modelo en editores o pipelines locales sin depender de la nube.
- Procesamiento de documentos con imagenes: la torre ViT de 27 capas y el pipeline `image-text-to-text` habilitan tareas de extraccion y descripcion de contenido visual en una RTX 5090 de 32 GB.
- Inferencia en Apple Silicon: en Macs de 96 o 128 GB el checkpoint completo (60.81 GiB) reside integramente en memoria unificada, util para prototipado y evaluacion local.
- Evaluacion de tecnicas de cuantizacion: el checkpoint incluye metricas de fidelidad (KL de 0.028033 en A8, Top-1 de 95.14% y Top-5 de 99.87%) que permiten comparar el impacto de TFP6 frente al BF16 de referencia.
- Servicio conversacional de bajo coste: al reducir el peso en disco un 1.74x respecto a BF16, se abaratan el almacenamiento y la distribucion de artefactos en entornos con multiples replicas.

## Benchmarks y rendimiento

La model card incluye una evaluacion de fidelidad frente al BF16 de referencia sobre 49.104 tokens held-out disjuntos (48 x 1024) en cuatro dominios (WikiText-103, codigo Python, GSM8K y UltraChat-200k), comparando log-probabilidades FP64 sobre el vocabulario completo de 248.320 tokens.

| Metrica | Valor |
|---|---|
| KL global (A8) | 0.028033 |
| Top-1 agree (A8) | 95.14% |
| Top-5 agree (A8) | 99.87% |
| Shards verificados | 40/40 (XXH64) |
| VRAM multimodal + MTP | 22.66 GiB |
| VRAM solo texto | 20.23 GiB |
| Peso en disco | 60.81 GiB (vs 105.85 GiB BF16) |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 22.66 GiB en modo multimodal completo con MTP; 20.23 GiB en modo solo texto (ViT y MTP descargados).
- GPU recomendadas: RTX 5090 (32 GB) para multimodal completo con unos 9.3 GiB de margen para KV; RTX 4090 o 3090 (24 GB) para solo texto con unos 3.8 GiB de margen.
- Memoria de host: la tabla PLE de 38.15 GiB debe residir en RAM de host (64 GB recomendados) o en NVMe con mmap.
- Apple Silicon: Macs de 96 o 128 GB permiten residencia completa (60.81 GiB); Macs de 36 a 64 GB requieren mmap del PLE desde SSD.
- Opciones de despliegue: no disponible en la informacion proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TFQ-Pro | 24.485.178.003 (3B activos) | no disponible | TFP6 4.00 bpw, 22.66 GiB VRAM | Apache-2.0 | Hugging Face (TensorFold) |
| Qwen4-35B-A3B (BF16) | 35B (3B activos) | no disponible | BF16, 105.85 GiB | Apache-2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-TFQ-Ultra | no disponible | no disponible | TFP (24.54 GiB VRAM) | Apache-2.0 | Hugging Face (TensorFold) |

No se dispone de datos de benchmarks de capacidad para comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: KL de 0.028033 y Top-1 agree del 95.14% frente al BF16, lo que implica divergencia en el 4.86% de las predicciones top-1.
- El checkpoint depende del runtime TensorFold/TFQ; no es un safetensors estandar y requiere herramientas especificas (`tfq3-inspect`, formato `.tffp6`).
- `inference: false` en la model card: el autor no garantiza inferencia directa con las librerias convencionales.
- La tabla PLE de 38.15 GiB obliga a disponer de RAM de host o NVMe rapido; sin ello el modelo no es desplegable en GPU de 24 o 32 GB.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingue.
- Longitud de contexto: no disponible; limita la planificacion de cargas con documentos largos.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Pro
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante TFQ Ultra: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Ultra
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Sitio de Qwen: https://qwenlm.github.io/
