# thundron/Qwen4-35B-A3B-Megazord-Nano-EXL3

## Resumen

Qwen4-35B-A3B-Megazord-Nano-EXL3 es una cuantizacion mixta de precision mixta (mixed-bitrate) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario thundron. Utiliza el formato EXL3 con trellis `mul1` y cuantizacion Hessian LDLQ sobre los pesos del backbone, junto con una tabla PLE externa de 3.0 bits por peso (`.hple`) que se transmite por streaming desde NVMe. El resultado es un checkpoint de 19.9 GB en disco que reduce la memoria activa de 114 GB en BF16 a 11.0 GB, manteniendo intactos los 256/256 expertos y las 40/40 capas del modelo base.

El modelo resuelve el problema de ejecutar un MoE multimodal de gran tamano en hardware con memoria limitada: GPUs de 16 GB de VRAM, sistemas Apple Silicon con memoria unificada o iGPUs AMD Strix mediante Vulkan. La cuantizacion preserva los pesos de vision y video en BF16 sin tocar (`vision.safetensors`, 893.2 MB), de modo que las capacidades multimodales se mantienen en paridad con el modelo oficial.

Su relevancia actual radica en que demuestra que es posible comprimir un MoE de 35B parametros totales y 3B activos hasta 11 GB de RAM activa con una perdida de perplejidad del 18.30% en WikiText-2 y una caida moderada en benchmarks de codigo y matematicas, ejecutandose de forma nativa con el motor `zord-engine` escrito en Zig.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal con backbone transformer y ViT para vision/video; cuantizacion EXL3 trellis + LDLQ |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible (la model card menciona soporte de 32k-64k en GPUs de 16 GB VRAM, sin cifra oficial del modelo base) |
| Tipos de cuantizacion | EXL3 mixed-bitrate: 4.0 bpw dense, 1.84 bpw routed (3.0/2.5/2.0/1.5), PLE externo a 3.0 bpw (`.hple`), vision/video en BF16 sin cuantizar |
| Idiomas soportados | en, zh, ru, it, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | trellis / EXL3 con layout `routed_L*` + `.hple` externo; `vision.safetensors` en BF16 |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base Qwen/Qwen4-35B-A3B, no un entrenamiento desde cero. El backbone aplica cuantizacion Hessian LDLQ de 4 dominios con entrada compartida sobre `gate_up_proj`, cuantizacion trellis con transformada de Hadamard sobre `down_proj`, y mantiene en BF16 completo las normas, embeddings, routers y pesos de hiperconexion. La tabla PLE (41 GB en BF16) se comprime 5.12x mediante HayateQuant hasta 8.00 GB y se almacena en un fichero externo `.hple` que se transmite directamente desde NVMe sin ocupar RAM residente.

El checkpoint conserva los 256 expertos y las 40 capas del modelo original. Los pesos de vision y video se mantienen en BF16 sin modificar en `vision.safetensors` (893.2 MB), lo que permite mantener paridad multimodal con el modelo oficial. La ejecucion nativa requiere el motor `zord-engine` (Zig), con soporte para Apple Silicon Metal y Vulkan multiplataforma (probado en macOS, Linux AMD RDNA 3.5 / Strix y Windows). En GPUs NVIDIA/AMD se usa `zord-engine --backend vulkan`.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y modo de pensamiento (etiquetas think, segun los tags del modelo).
- Generacion de codigo y resolucion de problemas matematicos.
- Capacidades multimodales: comprension de imagen y video (image-text-to-text), con ViT en BF16.
- Soporte de tool calling y function calling.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingues en ingles, chino, ruso, italiano y frances.
- Decodificacion especulativa SAM (Speculative Acceptance Matching) en `zord-engine`.
- Streaming de la tabla PLE desde NVMe para reducir la huella de memoria.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: el modelo mantiene un 79.27% de Pass@1 en HumanEval+ con solo 11 GB de RAM activa, por lo que puede ejecutarse en un portatil Apple Silicon o en una GPU de 16 GB para autocompletado, revision de codigo y generacion de tests sin depender de la nube.
- Atencion al cliente multimodal: al conservar el ViT en BF16 y soportar tool calling, puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas de error, facturas, productos) e invocar APIs internas de consulta.
- Analisis de video y documentos visuales: la paridad multimodal (11/13 tareas de imagen y video igual que BF16) permite extraer informacion de fotogramas de video o capturas en entornos con memoria limitada.
- Agentes autonomos en hardware de consumo: con razonamiento multi-paso, tool calling y 11 GB de RAM activa, es viable desplegar agentes que encadenan llamadas a herramientas en un equipo local sin GPU de datacenter.
- Procesamiento de matematicas y razonamiento cuantitativo: el 93% en GSM8K lo hace adecuado para tutoria, resolucion de problemas paso a paso y verificacion de calculos en pipelines internos.
- Despliegue en sistemas AMD Strix o iGPU mediante Vulkan: con 32 GB de memoria compartida y el backend Vulkan de `zord-engine` (56.8 tok/s en Q8), permite servir el modelo en mini-PCs o equipos sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: el checkpoint incluye metricas de fidelidad logit (KLD, PPL en WikiText-2) frente al BF16 oficial, lo que lo convierte en referencia para estudiar el impacto de la cuantizacion mixed-bitrate en MoE.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| MMLU-Pro (n=150 direct, uncapped) | Accuracy | 41.33 |
| GSM8K (n=100, max_new=512) | Accuracy | 93.00 |
| HumanEval+ (Full 164/164, max_new=512) | Pass@1 | 79.27 |

Comparativa con el modelo base BF16 y otras variantes EXL3 del mismo autor:

| Modelo | RAM activa | MMLU-Pro (n=150) | GSM8K (n=100) | HumanEval+ (164/164) | JBB-Harm (n=32) | JBB-Benign (n=32) |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 oficial | 114 GB | 38.00% (57/150) | 98.0% (98/100) | 85.98% (141/164) | 6.2% (2/32) | 62.5% (20/32) |
| Ultra-EXL3 | 15.2 GB | 41.33% (62/150) | 97.0% (97/100) | 81.71% (134/164) | 3.1% (1/32) | 56.2% (18/32) |
| Mini-EXL3 | 13.1 GB | 37.33% (56/150) | 98.0% (98/100) | 85.98% (141/164) | 18.8% (6/32) | 65.6% (21/32) |
| Nano-EXL3 | 11.0 GB | 41.33% (62/150) | 93.0% (93/100) | 79.27% (130/164) | 3.1% (1/32) | 75.0% (24/32) |

Fidelidad logit en WikiText-2 (64x512, `zord-engine v1.27.0 eval-kld`):

| Modelo | RAM activa | PPL (delta PPL) | KLD medio (nats) | Top-1 / Top-5 Match |
|---|---|---|---|---|
| Qwen4-35B-A3B BF16 oficial | 114 GB | 9.3248 (ref) | 0.0000 | 100% / 100% |
| Ultra-EXL3 | 15.2 GB | 9.6203 (+3.17%) | 0.2088 ± 0.0027 | 82.34% / 98.22% |
| Mini-EXL3 | 13.1 GB | 10.0671 (+7.96%) | 0.3331 ± 0.0037 | 78.15% / 96.61% |
| Nano-EXL3 | 11.0 GB | 11.0315 (+18.30%) | 0.5259 ± 0.0053 | 72.19% / 94.01% |

Paridad multimodal: 75.0% en imagen (6/8) y 100.0% en video (5/5), 84.6% total (11/13), igual que el BF16 oficial.

Throughput medido en Apple M4 Max (128 GB memoria unificada) con `zord-engine v1.27.0`:

| Tier | Backend | Decode B=1 (BF16/Q8/Q6 head) | SAM especulativo | Agregado B=4 | Prefill |
|---|---|---|---|---|---|
| Nano-EXL3 (11.0 GB) | Metal | 73.9 / 80.8 / 83.2 tok/s | 84.3 tok/s | 142.2 tok/s | 759.4 tok/s (1K) |
| Nano-EXL3 | Vulkan (MoltenVK) | 56.8 tok/s (Q8) | no disponible | 133.5 tok/s | 388.1 tok/s (1K) |

## Requisitos de hardware

- VRAM/RAM activa estimada: 11.0 GB en el tier Nano-EXL3 (frente a 114 GB en BF16). En disco, 19.9 GB.
- GPUs recomendadas: GPUs de 16 GB de VRAM (por ejemplo RTX 5080, con soporte de 32k-64k de contexto segun la model card), sistemas AMD Strix o iGPU con 32 GB de memoria mediante Vulkan, y equipos Apple Silicon con memoria unificada (medido en M4 Max de 128 GB). Se mencionan sistemas con 24 GB o mas como opcion.
- Cabe en GPU de consumo: si, en GPUs de 16 GB de VRAM mediante el backend Vulkan de `zord-engine`.
- Opciones de despliegue: `zord-engine` (Zig) con backend Metal en Apple Silicon y Vulkan en NVIDIA/AMD/Windows/Linux. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: en Apple M4 Max con Metal, 73.9-83.2 tok/s en decodificacion B=1 segun precision de lm-head, 84.3 tok/s con SAM especulativo, 142.2 tok/s agregados con B=4 y 759.4 tok/s de prefill a 1K tokens. En Vulkan (MoltenVK), 56.8 tok/s en decodificacion Q8 y 388.1 tok/s de prefill.
- Almacenamiento: requiere NVMe para el streaming de la tabla PLE externa (8.00 GB, 0 GB residentes en RAM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Megazord-Nano-EXL3 | 35B totales / 3B activos | no disponible | MMLU-Pro 41.33%, GSM8K 93%, HumanEval+ 79.27%, 11 GB RAM activa | Apache 2.0 | Hugging Face, requiere `zord-engine` |
| Qwen4-35B-A3B BF16 (base) | 35B totales / 3B activos | no disponible | MMLU-Pro 38.00%, GSM8K 98%, HumanEval+ 85.98%, 114 GB RAM activa | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Megazord-Ultra-EXL3 | 35B totales / 3B activos | no disponible | MMLU-Pro 41.33%, GSM8K 97%, HumanEval+ 81.71%, 15.2 GB RAM activa | Apache 2.0 | Hugging Face (mismo autor) |
| Qwen4-35B-A3B-Megazord-Mini-EXL3 | 35B totales / 3B activos | no disponible | MMLU-Pro 37.33%, GSM8K 98%, HumanEval+ 85.98%, 13.1 GB RAM activa | Apache 2.0 | Hugging Face (mismo autor) |

La comparativa se limita a las variantes EXL3 del mismo autor y al modelo base, que son los unicos datos disponibles en la informacion proporcionada. No se dispone de datos de modelos comparables de otros desarrolladores.

## Limitaciones y advertencias

- Perdida de calidad frente al BF16: la perplejidad en WikiText-2 aumenta un 18.30% y el KLD medio es de 0.5259 nats, con un Top-1 Match del 72.19%. Es la variante EXL3 con mayor degradacion de las publicadas por el autor.
- Caida en benchmarks: GSM8K baja de 98.0% a 93.0% y HumanEval+ de 85.98% a 79.27% respecto al BF16. MMLU-Pro mejora ligeramente (41.33% frente a 38.00%), pero con n=150 y sin verificacion.
- Benchmarks no verificados: todos los resultados del model-index tienen `verified: false` y provienen del propio autor.
- Dependencia de un motor especifico: el checkpoint usa el layout `routed_L*` + `.hple` de `zord-engine` y no es directamente compatible con vLLM, llama.cpp, Ollama o TGI segun la informacion disponible.
- Requiere almacenamiento NVMe para el streaming de la tabla PLE; sin NVMe rapido el rendimiento puede degradarse.
- Idiomas limitados a en, zh, ru, it y fr; no se declara soporte de espanol.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; al ser una cuantizacion agresiva, el riesgo de degradacion en tareas de razonamiento largo es mayor que en el BF16.
- La variante "Abliterated" del mismo autor muestra cambios drasticos en JBB-Harm (90.6% frente a 3.1% en Nano-EXL3), lo que sugiere que la cuantizacion afecta de forma no uniforme a comportamientos de seguridad; este checkpoint no es la variante abliterated, pero conviene evaluar el comportamiento en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen4-35B-A3B debe cumplir tambien su propia licencia.
- Fecha de creacion del repositorio: 2026-12-19, con ultima actualizacion 2026-12-21; el ecosistema de herramientas asociado puede estar en evolucion.

## Enlaces

- Hugging Face: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Nano-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor `zord-engine`: https://github.com/thundron/zord-engine
- Imagen de benchmarks: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Nano-EXL3/resolve/main/assets/qwen4_megazord_benchmarks.png
- Imagen de throughput multimodal: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Nano-EXL3/resolve/main/assets/qwen4_megazord_multimodal_and_speed.png
