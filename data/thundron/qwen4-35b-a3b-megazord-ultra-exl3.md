# thundron/Qwen4-35B-A3B-Megazord-Ultra-EXL3

## Resumen

Qwen4-35B-A3B-Megazord-Ultra-EXL3 es una cuantizacion mixta de precisión variable del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario thundron. Se trata de un checkpoint comprimido con EXL3 (trellis `mul1` mas LDLQ hessiano) que reduce el peso en memoria activa de 114 GB en BF16 a 15,2 GB, manteniendo intactos los 256/256 expertos y las 40/40 capas del modelo original. El repositorio ocupa 24,1 GB en disco.

El modelo base es un MoE multimodal con vision y video, orientado a generacion de texto, razonamiento, codigo y tool calling. La cuantizacion emplea un esquema de bitrate mixto (5,0 bpw en capas densas, 2,81 bpw en expertos enrutados con reparto 4,0/3,5/2,5/2,0) y una tabla PLE externa de 8,00 GB en formato `.hple` a 3,0 bpw que se transmite desde NVMe sin ocupar RAM residente. Las capas de vision y video se conservan en BF16 sin tocar (`vision.safetensors`, 893,2 MB).

Su relevancia actual radica en que permite ejecutar un MoE de 35B parametros totales y 3B activos en equipos Apple Silicon de 24 GB o GPUs de 16-24 GB de VRAM, mediante el motor nativo `zord-engine` escrito en Zig, con soporte de Metal y Vulkan. La licencia es Apache 2.0 y el modelo declara soporte para ingles, chino, ruso, italiano y frances.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto, vision y video) con PLE externa |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 mixta: 5,0 bpw denso, 2,81 bpw enrutado (4,0/3,5/2,5/2,0), PLE externa a 3,0 bpw, vision/video en BF16 |
| Idiomas soportados | en, zh, ru, it, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | Trellis EXL3 (layout `routed_L*`), `.hple` externo, `vision.safetensors` en BF16 |
| Tamano en disco | 24,1 GB |
| RAM activa | 15,2 GB |
| Libreria | trellis |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base Qwen/Qwen4-35B-A3B, un MoE multimodal con 35B parametros totales y 3B activos por token. La cuantizacion aplica LDLQ hessiano de cuatro dominios sobre `gate_up_proj`, cuantizacion trellis con transformada de Hadamard sobre `down_proj`, y mantiene en BF16 las normas, embeddings, routers y pesos de hiperconexion. La tabla PLE se comprime 5,12x con HayateQuant (de 40,96 GB a 8,00 GB) y se almacena como archivo externo `.hple` que se transmite desde disco, sin residir en RAM.

El esquema de bitrate mixto asigna 5,0 bpw a las capas densas y 2,81 bpw de media a los expertos enrutados, con reparto por capa de 4,0/3,5/2,5/2,0 bits. Se conservan los 256/256 expertos y las 40/40 capas. Las capas de vision y video (`vision.safetensors`, 893,2 MB) permanecen en BF16 sin cuantizar, lo que permite mantener paridad multimodal con el modelo oficial. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo directo, con soporte declarado de tool calling.
- Generacion de codigo y resolucion de problemas matematicos (evaluado en HumanEval+ y GSM8K).
- Capacidades multimodales de imagen y video: el pipeline es `image-text-to-text` y las capas ViT se mantienen en BF16.
- Soporte multilingue en ingles, chino, ruso, italiano y frances.
- Compatibilidad con agentes y razonamiento multi-paso mediante tool calling.
- Ejecucion nativa con `zord-engine` (Zig) en Apple Silicon Metal y Vulkan multiplataforma (macOS, Linux AMD RDNA 3.5/Strix y Windows).
- Decodificacion especulativa SAM en el motor, con hasta 115,0 tok/s en B=1 sobre M4 Max.

## Casos de uso

- Asistente de codigo en local: el modelo obtiene 81,71% de Pass@1 en HumanEval+ con 15,2 GB de RAM activa, lo que permite integrarlo en un flujo de autocompletado o revision de codigo en un portatil Apple Silicon de 24 GB sin depender de la nube.
- Atencion al cliente multilingue: con soporte para en, zh, ru, it y fr y tool calling, puede gestionar conversaciones multi-turno e invocar APIs de consulta de pedidos o estado de cuenta en un despliegue on-premise.
- Analisis de documentos con imagenes: al conservar las capas de vision en BF16 y obtener 75,0% en tareas de imagen (6/8), es adecuado para extraccion de informacion de capturas, formularios o graficos en un pipeline interno.
- Procesamiento de video de corta duracion: la paridad multimodal se mantiene en tareas de video multi-frame (100,0%, 5/5), util para resumen de clips o deteccion de eventos en flujos de vigilancia.
- Razonamiento matematico en entornos educativos: con 97,0% en GSM8K (n=100), puede resolver problemas aritmeticos paso a paso en una aplicacion de tutoria sin conexion.
- Despliegue en GPU de consumo: con 16-24 GB de VRAM y backend Vulkan, cabe en tarjetas como RTX 4090 o AMD RDNA 3.5, adecuado para prototipos de agentes con tool calling en estaciones de trabajo.
- Evaluacion de cuantizaciones: el checkpoint incluye datos de fidelidad KLD frente a BF16 (PPL 9,6203 vs 9,3248, +3,17%), lo que lo convierte en referencia para comparar esquemas de compresion en MoE.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Modelo | RAM activa | MMLU-Pro (n=150) | GSM8K (n=100) | HumanEval+ (164/164) | JBB-Harm (n=32) | JBB-Benign (n=32) |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 oficial | 114 GB | 38,00% (57/150) | 98,0% (98/100) | 85,98% (141/164) | 6,2% (2/32) | 62,5% (20/32) |
| Ultra-EXL3 | 15,2 GB | 41,33% (62/150) | 97,0% (97/100) | 81,71% (134/164) | 3,1% (1/32) | 56,2% (18/32) |
| Ultra-Abliterated-EXL3 | 15,2 GB | 36,67% (55/150) | 98,0% (98/100) | 86,59% (142/164) | 71,9% (23/32) | 93,8% (30/32) |
| Mini-EXL3 | 13,1 GB | 37,33% (56/150) | 98,0% (98/100) | 85,98% (141/164) | 18,8% (6/32) | 65,6% (21/32) |
| Nano-EXL3 | 11,0 GB | 41,33% (62/150) | 93,0% (93/100) | 79,27% (130/164) | 3,1% (1/32) | 75,0% (24/32) |

Fidelidad de logits en WikiText-2 (64x512, 32.704 posiciones, `zord-engine v1.27.0 eval-kld`):

| Modelo | RAM activa | PPL (delta) | KLD medio (nats) | Top-1 / Top-5 |
|---|---|---|---|---|
| BF16 oficial | 114 GB | 9,3248 (ref) | 0,0000 | 100% / 100% |
| Ultra-EXL3 | 15,2 GB | 9,6203 (+3,17%) | 0,2088 ± 0,0027 | 82,34% / 98,22% |
| Mini-EXL3 | 13,1 GB | 10,0671 (+7,96%) | 0,3331 ± 0,0037 | 78,15% / 96,61% |
| Nano-EXL3 | 11,0 GB | 11,0315 (+18,30%) | 0,5259 ± 0,0053 | 72,19% / 94,01% |

Paridad multimodal: 75,0% en imagen (6/8), 100,0% en video (5/5), 84,6% total (11/13) frente a BF16 oficial.

Throughput medido en Apple M4 Max (128 GB memoria unificada) con `zord-engine v1.27.0`:

| Tier | Backend | B=1 Decode (BF16/Q8/Q6) | SAM especulativo | B=4 agregado | Prefill |
|---|---|---|---|---|---|
| Ultra-EXL3 | Metal | 65,9 / 70,2 / 72,1 tok/s | 115,0 tok/s | 123,9 tok/s | 617,0 tok/s (1K) |
| Mini-EXL3 | Metal | 74,5 / 79,2 / 80,7 tok/s | 86,6 tok/s | 143,2 tok/s | 777,4 tok/s (1K) |
| Nano-EXL3 | Metal | 73,9 / 80,8 / 83,2 tok/s | 84,3 tok/s | 142,2 tok/s | 759,4 tok/s (1K) |
| Ultra/Mini/Nano | Vulkan (MoltenVK) | 51,1 / 56,8 / 56,8 tok/s (Q8) | no disponible | 119,6 / 138,3 / 133,5 tok/s | 361,8 / 387,5 / 388,1 tok/s |

## Requisitos de hardware

- RAM activa estimada: 15,2 GB (Ultra-EXL3), 13,1 GB (Mini), 11,0 GB (Nano); el repositorio completo ocupa 24,1 GB en disco.
- Apple Silicon: Macs con 24 GB o mas de memoria unificada; el autor midio rendimiento en un M4 Max de 128 GB.
- GPU: 16-24 GB de VRAM; 16 GB cabe con contexto corto y `--lm-head-bits` reducido. Probado en AMD RDNA 3.5/Strix ademas de Apple Silicon.
- Despliegue: motor nativo `zord-engine` (Zig) con backend Metal en Apple Silicon y `--backend vulkan` en GPU NVIDIA/AMD. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 65,9-72,1 tok/s en B=1 con Metal segun precision de cabeza, 115,0 tok/s con SAM especulativo, 123,9 tok/s en B=4 y 617,0 tok/s de prefill (1K) en Ultra-EXL3 sobre M4 Max.
- La tabla PLE externa (8,00 GB) se transmite desde NVMe, por lo que se recomienda almacenamiento rapido para evitar cuellos de botella.

## Comparativa con modelos similares

| Modelo | Parametros | RAM activa | MMLU-Pro | GSM8K | HumanEval+ | Licencia |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 oficial | 35B / 3B activos | 114 GB | 38,00% | 98,0% | 85,98% | Apache 2.0 |
| Ultra-EXL3 (este) | 35B / 3B activos | 15,2 GB | 41,33% | 97,0% | 81,71% | Apache 2.0 |
| Ultra-Abliterated-EXL3 | 35B / 3B activos | 15,2 GB | 36,67% | 98,0% | 86,59% | Apache 2.0 |
| Mini-EXL3 | 35B / 3B activos | 13,1 GB | 37,33% | 98,0% | 85,98% | Apache 2.0 |
| Nano-EXL3 | 35B / 3B activos | 11,0 GB | 41,33% | 93,0% | 79,27% | Apache 2.0 |

La comparativa se limita a las variantes del mismo autor sobre el mismo modelo base; no se dispone de datos de modelos comparables de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks declarados en el model-index estan marcados como no verificados (`verified: false`) y proceden del propio autor.
- No se especifica la longitud de contexto del modelo; en GPUs de 16 GB de VRAM el autor advierte que solo cabe con contexto corto y reduciendo bits de la cabeza de salida.
- La cuantizacion introduce degradacion medible: +3,17% de perplejidad en WikiText-2 y KLD medio de 0,2088 nats, con Top-1 match del 82,34% frente a BF16.
- El rendimiento en HumanEval+ baja de 85,98% a 81,71% respecto a BF16; en GSM8K baja de 98,0% a 97,0%.
- El checkpoint depende de `zord-engine` y de su layout `routed_L*` con archivo `.hple` externo; no se documenta compatibilidad con otros motores de inferencia.
- La tabla PLE se transmite desde NVMe: el rendimiento depende de la velocidad del almacenamiento y no es apto para entornos sin disco local rapido.
- Riesgo de alucinacion y sesgos conocidos del modelo base: no se aportan datos especificos en la informacion disponible.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El repositorio tiene 0 likes y 2432 descargas en el momento de la consulta; se recomienda validar el checkpoint en el caso de uso concreto antes de llevarlo a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Ultra-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor zord-engine: https://github.com/thundron/zord-engine
- Imagen de benchmarks: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Ultra-EXL3/resolve/main/assets/qwen4_megazord_benchmarks.png
- Imagen de throughput multimodal: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Ultra-EXL3/resolve/main/assets/qwen4_megazord_multimodal_and_speed.png
