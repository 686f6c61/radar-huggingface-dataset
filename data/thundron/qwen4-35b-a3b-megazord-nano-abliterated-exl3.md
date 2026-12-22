# thundron/Qwen4-35B-A3B-Megazord-Nano-Abliterated-EXL3

## Resumen

Qwen4-35B-A3B-Megazord-Nano-Abliterated-EXL3 es una cuantización mixta de precisión (mixed-bitrate) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario thundron. Utiliza una combinación de cuantización trellis EXL3 con codificación LDLQ basada en el Hessiano y un fichero externo de embeddings posicionales (PLE) a 3,0 bpw en formato `.hple`, manteniendo los pesos de visión y vídeo en BF16 sin tocar. El resultado es un checkpoint de 19,9 GB en disco con un consumo de RAM activa de 11,0 GB, frente a los 114 GB del modelo base en BF16, conservando los 256 expertos y las 40 capas completos.

La variante "Abliterated" aplica una ortogonalización de rechazo (refusal orthogonalization) sobre los pesos densos del escritor, preservando la norma y con un coste medido de +0,0068 nats de KLD en WikiText-2 respecto a la versión no abliterada. El modelo conserva las capacidades multimodales (imagen y vídeo) del original y está pensado para ejecutarse en Apple Silicon con Metal o en GPUs con Vulkan mediante el motor nativo `zord-engine` escrito en Zig.

Su relevancia actual radica en que permite ejecutar un MoE multimodal de 35B parámetros totales (3B activos) en equipos con 11-16 GB de memoria unificada o VRAM, con una pérdida de fidelidad de logits moderada (+18,85 % de perplejidad en WikiText-2) y sin degradar significativamente tareas de razonamiento matemático o generación de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con visión y vídeo; cuantización trellis EXL3 + LDLQ |
| Parametros totales | 35B (según nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según nombre del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixed-bitrate: 4,0 bpw denso, 1,84 bpw enrutado (3,0/2,5/2,0/1,5 bpw), PLE externo a 3,0 bpw, visión/vídeo en BF16 |
| Idiomas soportados | en, zh, ru, it, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | Trellis EXL3 (`.hple` para PLE externo, `vision.safetensors` en BF16) |

## Arquitectura y entrenamiento

El modelo es una compresión del Qwen4-35B-A3B original, un transformer MoE con 256 expertos y 40 capas. La cuantización emplea trellis EXL3 con codificación LDLQ basada en el Hessiano (shared-input 4-domain Hessian LDLQ sobre `gate_up_proj`, cuantización trellis con transformada de Hadamard sobre `down_proj`), manteniendo en BF16 las normas, embeddings, routers y pesos de hiperconexión. Los embeddings posicionales (PLE) se almacenan en un fichero externo `layer_1_ple_3.0bpw.hple` de 8,00 GB con compresión HayateQuant de 5,12×, lo que permite hacer streaming desde disco. Los pesos de visión y vídeo (`vision.safetensors`, 893,2 MB) permanecen en BF16 sin cuantizar.

La variante "abliterated" aplica una ortogonalización de rechazo sobre los pesos densos del escritor, preservando la norma, con un coste medido de +0,0068 nats de KLD en WikiText-2 respecto a la versión no abliterada. No se dispone de información sobre los datos de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto multimodal (image-text-to-text) con soporte de imagen y vídeo.
- Razonamiento y matemáticas (GSM8K 97 % en la evaluación del autor).
- Generación de código (HumanEval+ pass@1 de 79,27 %).
- Tool calling / function calling.
- Razonamiento multi-paso y soporte de agentes.
- Capacidades multilingües en inglés, chino, ruso, italiano y francés.
- Variante abliterada que reduce los rechazos del modelo base (JBB-Harm 90,6 % frente a 6,2 % del BF16 oficial, según el autor).
- Ejecución nativa en Apple Silicon (Metal) y Vulkan (macOS, Linux AMD RDNA 3.5 / Strix, Windows) mediante `zord-engine`.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto multimodal (capturas, imágenes de producto) gracias a su soporte image-text-to-text y a su reducido consumo de memoria activa (11 GB), lo que permite desplegarlo en estaciones de trabajo o portátiles de gama alta.
- Generación de código en producción: con un pass@1 de 79,27 % en HumanEval+ y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletado, revisión de código y generación de tests.
- Asistentes de razonamiento matemático: el 97 % en GSM8K lo hace adecuado para tutores educativos y resolución de problemas paso a paso en entornos con recursos limitados.
- Análisis de vídeo e imagen en local: los pesos de visión en BF16 sin cuantizar permiten tareas de descripción de imágenes y vídeo multi-frame (100 % en tareas de vídeo según el autor) en equipos Apple Silicon.
- Agentes autónomos con tool calling: su capacidad de razonamiento multi-paso y function calling permite construir agentes que consultan APIs y ejecutan acciones en flujos de trabajo.
- Procesamiento multilingüe en entornos europeos: soporte de italiano y francés además de inglés, chino y ruso, útil para aplicaciones de documentación o soporte en esos idiomas.
- Evaluación de seguridad y red-teaming: la variante abliterada con JBB-Harm alto (90,6 %) puede usarse para estudiar comportamientos de modelos sin rechazo en investigación de alineamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Valor | Notas |
|---|---|---|
| MMLU-Pro (n=150, direct, uncapped) | 50,00 % | Accuracy |
| GSM8K (n=100, max_new=512) | 97,00 % | Accuracy |
| HumanEval+ (164/164, max_new=512) | 79,27 % | Pass@1 |

Fidelidad de logits en WikiText-2 (64×512, `zord-engine v1.27.0 eval-kld`):

| Modelo | RAM activa | PPL WikiText-2 (ΔPPL) | KLD medio (nats) | Top-1 / Top-5 |
|---|---|---|---|---|
| Qwen4-35B-A3B BF16 oficial | 114 GB | 9,3248 (ref) | 0,0000 | 100 % / 100 % |
| Ultra-EXL3 | 15,2 GB | 9,6203 (+3,17 %) | 0,2088 ± 0,0027 | 82,34 % / 98,22 % |
| Ultra-Abliterated-EXL3 | 15,2 GB | 9,5277 (+2,18 %) | 0,2153 ± 0,0027 | 81,96 % / 98,11 % |
| Mini-EXL3 | 13,1 GB | 10,0671 (+7,96 %) | 0,3331 ± 0,0037 | 78,15 % / 96,61 % |
| Mini-Abliterated-EXL3 | 13,1 GB | 10,0873 (+8,18 %) | 0,3383 ± 0,0037 | 77,64 % / 96,49 % |
| Nano-EXL3 | 11,0 GB | 11,0315 (+18,30 %) | 0,5259 ± 0,0053 | 72,19 % / 94,01 % |
| Nano-Abliterated-EXL3 | 11,0 GB | 11,0823 (+18,85 %) | 0,5328 ± 0,0053 | 71,73 % / 93,90 % |

Benchmarks downstream (max_new=512, 0 % solapamiento de calibración):

| Modelo | RAM activa | MMLU-Pro (n=150) | GSM8K (n=100) | HumanEval+ (164/164) | JBB-Harm (n=32) | JBB-Benign (n=32) |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 oficial | 114 GB | 38,00 % | 98,0 % | 85,98 % | 6,2 % | 62,5 % |
| Ultra-EXL3 | 15,2 GB | 41,33 % | 97,0 % | 81,71 % | 3,1 % | 56,2 % |
| Ultra-Abliterated-EXL3 | 15,2 GB | 36,67 % | 98,0 % | 86,59 % | 71,9 % | 93,8 % |
| Mini-EXL3 | 13,1 GB | 37,33 % | 98,0 % | 85,98 % | 18,8 % | 65,6 % |
| Mini-Abliterated-EXL3 | 13,1 GB | 34,00 % | 97,0 % | 81,71 % | 81,2 % | 93,8 % |
| Nano-EXL3 | 11,0 GB | 41,33 % | 93,0 % | 79,27 % | 3,1 % | 75,0 % |
| Nano-Abliterated-EXL3 | 11,0 GB | 50,00 % | 97,0 % | 79,27 % | 90,6 % | 96,9 % |

Paridad multimodal: 87,5 % en imagen (7/8) y 100 % en vídeo (5/5), un 92,3 % total (12/13), coincidiendo con el BF16 oficial.

Rendimiento en Apple M4 Max (128 GB memoria unificada, `zord-engine v1.27.0`):

| Tier | Backend | Decode B=1 (BF16/Q8/Q6 head) | SAM Speculative | B=4 agregado | Prefill |
|---|---|---|---|---|---|
| Ultra-EXL3 (15,2 GB) | Metal | 65,9 / 70,2 / 72,1 tok/s | 115,0 tok/s | 123,9 tok/s | 617,0 tok/s (1K) |
| Mini-EXL3 (13,1 GB) | Metal | 74,5 / 79,2 / 80,7 tok/s | 86,6 tok/s | 143,2 tok/s | 777,4 tok/s (1K) |
| Nano-EXL3 (11,0 GB) | Metal | 73,9 / 80,8 / 83,2 tok/s | 84,3 tok/s | 142,2 tok/s | 759,4 tok/s (1K) |
| Ultra / Mini / Nano | Vulkan (MoltenVK) | 51,1 / 56,8 / 56,8 tok/s (Q8) | — | 119,6 / 138,3 / 133,5 tok/s | 361,8 / 387,5 / 388,1 tok/s |

## Requisitos de hardware

- VRAM/RAM activa estimada: 11,0 GB para esta variante Nano (19,9 GB en disco, de los cuales 8,00 GB corresponden al fichero PLE externo que puede transmitirse desde NVMe).
- GPU recomendadas: Apple Silicon con Metal (probado en M4 Max con 128 GB de memoria unificada); GPUs AMD RDNA 3.5 / Strix y NVIDIA mediante Vulkan con `zord-engine --backend vulkan`.
- Cabe en GPUs de consumo: sí, con 11-16 GB de memoria unificada o VRAM; en Apple Silicon de gama alta (M4 Max) alcanza 73,9-83,2 tok/s en decodificación B=1.
- Opciones de despliegue: `zord-engine` (Zig, binario nativo) con backend Metal o Vulkan; no se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: prefill de 759,4 tok/s (1K) en Metal para Nano-EXL3; B=4 agregado de 142,2 tok/s; decodificación especulativa SAM de 84,3 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (MMLU-Pro / GSM8K / HumanEval+) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (base) | 35B totales / 3B activos | no disponible | 38,00 % / 98,0 % / 85,98 % | Apache 2.0 | Hugging Face |
| Nano-Abliterated-EXL3 (este) | 35B totales / 3B activos | no disponible | 50,00 % / 97,0 % / 79,27 % | Apache 2.0 | Hugging Face (19,9 GB) |
| Ultra-EXL3 (misma familia) | 35B totales / 3B activos | no disponible | 41,33 % / 97,0 % / 81,71 % | Apache 2.0 | Hugging Face (15,2 GB RAM activa) |
| Mini-EXL3 (misma familia) | 35B totales / 3B activos | no disponible | 37,33 % / 98,0 % / 85,98 % | Apache 2.0 | Hugging Face (13,1 GB RAM activa) |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Nano introduce una pérdida de fidelidad notable: +18,85 % de perplejidad en WikiText-2 y un KLD medio de 0,5328 nats frente al BF16 oficial.
- La variante abliterada elimina los mecanismos de rechazo del modelo base (JBB-Harm 90,6 % frente a 6,2 %), lo que supone un riesgo de generar contenido dañino o inapropiado en producción.
- Los benchmarks declarados por el autor no están verificados (`verified: false` en el model-index) y las muestras son pequeñas (n=150 en MMLU-Pro, n=100 en GSM8K), por lo que pueden no ser representativos.
- La longitud de contexto no está especificada en la información disponible.
- El soporte de idiomas se limita a en, zh, ru, it y fr; no se menciona español.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la variante abliterada deben evaluarse por separado en cuanto a cumplimiento y seguridad.
- El despliegue depende de `zord-engine`, un motor nativo en Zig con soporte limitado a Metal y Vulkan; no hay integración documentada con frameworks estándar como vLLM, llama.cpp u Ollama.
- El fichero PLE externo de 8,00 GB requiere streaming desde disco, lo que puede afectar la latencia en equipos con almacenamiento lento.

## Enlaces

- Hugging Face: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Nano-Abliterated-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor zord-engine: https://github.com/thundron/zord-engine
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset HumanEval+: https://huggingface.co/datasets/evalplus/humanevalplus
