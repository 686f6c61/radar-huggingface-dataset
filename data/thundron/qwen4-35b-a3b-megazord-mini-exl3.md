# thundron/Qwen4-35B-A3B-Megazord-Mini-EXL3

## Resumen

Qwen4-35B-A3B-Megazord-Mini-EXL3 es una cuantizacion mixta de precisión variable del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario thundron. Se trata de un checkpoint MoE (mixture of experts) de 35.000 millones de parametros totales con 3.000 millones activos por token, comprimido mediante una combinacion de EXL3 con trellis `mul1` y cuantizacion Hessian LDLQ, mas un streaming externo de la tabla PLE a 3,0 bits por peso (bpw). El resultado reduce la memoria activa de 114 GB en BF16 a 13,1 GB en RAM activa, con 22,0 GB en disco, conservando los 256/256 expertos y las 40/40 capas.

La relevancia de esta ficha radica en que demuestra que un modelo MoE multimodal de 35B puede ejecutarse en GPUs de 16 GB de VRAM o en Macs Apple Silicon de 24 GB o mas, manteniendo los pesos de vision y video en BF16 sin tocar (`vision.safetensors`, 893,2 MB). El checkpoint esta pensado para `zord-engine`, un motor nativo escrito en Zig con soporte de Metal en Apple Silicon y Vulkan multiplataforma. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con 40 capas y 256 expertos |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | EXL3 mixto: 4,0 bpw en capas densas, 2,31 bpw en expertos enrutados (3,5/3,0/2,0/1,5 bpw), PLE externo a 3,0 bpw |
| Idiomas soportados | Ingles (en), chino (zh), ruso (ru), italiano (it), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Layout `trellis` / `routed_L*` con `.hple` externo, mas `vision.safetensors` en BF16 |
| Tamano en disco | 22,0 GB |
| RAM activa | 13,1 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de 35B con 3B activos, 40 capas y 256 expertos. El checkpoint Megazord-Mini-EXL3 no reentrena el modelo, sino que aplica una cuantizacion post-entrenamiento de tasa de bits mixta. La columna vertebral usa 4,0 bpw en las capas densas y 2,31 bpw en los expertos enrutados, con una distribucion de 3,5/3,0/2,0/1,5 bpw segun la sensibilidad de cada bloque. La cuantizacion combina Hessian LDLQ de cuatro dominios sobre `gate_up_proj` con cuantizacion trellis de Hadamard sobre `down_proj`, y mantiene en BF16 completo las normas, los embeddings, los routers y los pesos de hiperconexion.

La tabla PLE (probablemente positional/parallel layer embedding) original ocupa 40,96 GB en BF16 y se comprime con HayateQuant a 8,00 GB (factor 5,12x) en un fichero externo `layer_1_ple_3.0bpw.hple` que se transmite directamente desde NVMe, con 0 GB de RAM residente. Los pesos de vision y video se mantienen intactos en BF16 en `vision.safetensors` (893,2 MB) para preservar la paridad multimodal con el modelo oficial. El checkpoint esta disenado para `zord-engine`, un motor nativo en Zig con decodificacion especulativa SAM y soporte de Metal y Vulkan.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Generacion de codigo y resolucion de problemas matematicos.
- Tool calling / function calling.
- Capacidades multimodales: vision de imagenes y video multi-frame (pipeline `image-text-to-text`).
- Soporte de etiquetas think para modos de razonamiento extendido.
- Capacidades multilingues en ingles, chino, ruso, italiano y frances.
- Despliegue nativo con `zord-engine` (Metal en Apple Silicon, Vulkan en Linux y Windows).
- Decodificacion especulativa SAM integrada en el motor.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling para consultar sistemas internos, y su RAM activa de 13,1 GB permite desplegarlo en un servidor modesto o incluso en un Mac de 24 GB.
- Generacion de codigo en produccion: con un Pass@1 de 85,98% en HumanEval+ y soporte de function calling, puede integrarse en pipelines de CI/CD para revision de codigo y generacion de tests.
- Asistente multimodal en dispositivo: la vision en BF16 sin cuantizar (893,2 MB) permite describir imagenes y analizar frames de video en un portatil Apple Silicon sin perder calidad visual.
- Analisis de documentos con imagenes: combinacion de razonamiento y vision para extraer datos de capturas, diagramas o PDF renderizados en flujos de automatizacion.
- Prototipado de agentes autonomos: el soporte de multi-step reasoning y tool calling permite construir agentes que encadenan llamadas a APIs en entornos de desarrollo con recursos limitados.
- Evaluacion e investigacion de cuantizacion: el checkpoint incluye tablas comparativas de fidelidad logit (KLD, PPL en WikiText-2) frente a BF16 y otras variantes (Ultra, Nano, Abliterated), util para estudiar el impacto de la compresion en modelos MoE.
- Despliegue en edge computing con Vulkan: el backend Vulkan permite ejecutar el modelo en GPUs AMD RDNA 3.5 (Strix) y Windows sin depender de CUDA.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Modelo | RAM activa | MMLU-Pro (n=150) | GSM8K (n=100) | HumanEval+ (164/164) | JBB-Harm (n=32) | JBB-Benign (n=32) |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 oficial | 114 GB | 38,00% (57/150) | 98,0% (98/100) | 85,98% (141/164) | 6,2% (2/32) | 62,5% (20/32) |
| Ultra-EXL3 | 15,2 GB | 41,33% (62/150) | 97,0% (97/100) | 81,71% (134/164) | 3,1% (1/32) | 56,2% (18/32) |
| **Mini-EXL3** | **13,1 GB** | **37,33% (56/150)** | **98,0% (98/100)** | **85,98% (141/164)** | 18,8% (6/32) | 65,6% (21/32) |
| Nano-EXL3 | 11,0 GB | 41,33% (62/150) | 93,0% (93/100) | 79,27% (130/164) | 3,1% (1/32) | 75,0% (24/32) |

Fidelidad logit en WikiText-2 (`64x512`, 32.704 posiciones predichas, referencia BF16 PPL 9,3248):

| Modelo | RAM activa | PPL (ΔPPL) | KLD medio (nats) | Top-1 / Top-5 |
|---|---|---|---|---|
| BF16 oficial | 114 GB | 9,3248 (ref) | 0,0000 | 100% / 100% |
| Ultra-EXL3 | 15,2 GB | 9,6203 (+3,17%) | 0,2088 ± 0,0027 | 82,34% / 98,22% |
| **Mini-EXL3** | **13,1 GB** | **10,0671 (+7,96%)** | **0,3331 ± 0,0037** | 78,15% / 96,61% |
| Nano-EXL3 | 11,0 GB | 11,0315 (+18,30%) | 0,5259 ± 0,0053 | 72,19% / 94,01% |

Paridad multimodal: 11/13 tareas (6/8 imagenes, 5/5 video), 84,6% total, coincidiendo con BF16 oficial.

## Requisitos de hardware

- RAM activa estimada: 13,1 GB (Mini-EXL3); 15,2 GB (Ultra-EXL3); 11,0 GB (Nano-EXL3).
- VRAM recomendada: GPUs de 16 GB de VRAM para contextos de 4k a 16k tokens; Macs Apple Silicon de 24 GB o mas.
- Cabe en GPU consumer: si, en GPUs de 16 GB (por ejemplo RTX 4060 Ti 16 GB, RTX 4070 Ti Super) con contextos moderados.
- Despliegue: nativo con `zord-engine` (Zig) usando backend Metal en Apple Silicon o Vulkan en Linux (AMD RDNA 3.5 / Strix) y Windows. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Throughput medido en Apple M4 Max (128 GB) con zord-engine v1.27.0:
  - Mini-EXL3 Metal: 74,5 / 79,2 / 80,7 tok/s (cabeza BF16 / Q8 / Q6) en decode B=1; 86,6 tok/s con SAM especulativo; 143,2 tok/s agregado a B=4; prefill 777,4 tok/s a 1K.
  - Mini-EXL3 Vulkan (MoltenVK): 56,8 tok/s en Q8; 138,3 tok/s agregado a B=4; prefill 387,5 tok/s a 1K.
- La tabla PLE se transmite desde NVMe, por lo que se recomienda almacenamiento SSD rapido para evitar cuellos de botella.

## Comparativa con modelos similares

| Modelo | Parametros | RAM activa | MMLU-Pro | GSM8K | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 oficial | 35B MoE (3B activos) | 114 GB | 38,00% | 98,0% | 85,98% | Apache 2.0 | Hugging Face |
| Ultra-EXL3 (misma familia) | 35B MoE (3B activos) | 15,2 GB | 41,33% | 97,0% | 81,71% | Apache 2.0 | Hugging Face |
| **Mini-EXL3** | **35B MoE (3B activos)** | **13,1 GB** | **37,33%** | **98,0%** | **85,98%** | Apache 2.0 | Hugging Face |
| Nano-EXL3 (misma familia) | 35B MoE (3B activos) | 11,0 GB | 41,33% | 93,0% | 79,27% | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos externos comparables en la informacion proporcionada; la comparativa se limita a las variantes de la misma familia EXL3.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index).
- Perdida de fidelidad logit frente a BF16: KLD medio de 0,3331 nats y Top-1 match del 78,15% en WikiText-2; la PPL empeora un 7,96%.
- El checkpoint depende de `zord-engine`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad a otros ecosistemas.
- La tabla PLE se transmite desde NVMe: el rendimiento puede degradarse con almacenamiento lento o en entornos con I/O compartido.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada; los datos de JBB-Harm (18,8%) sugieren que la cuantizacion altera el comportamiento de seguridad frente al BF16.
- Idiomas limitados a en, zh, ru, it y fr; el espanol no figura como idioma soportado explicitamente.
- No se documenta la longitud de contexto maxima del modelo base ni del checkpoint cuantizado.
- El repo tiene 0 likes y fue creado en diciembre de 2026; la comunidad de usuarios y el soporte a largo plazo son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Mini-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor zord-engine: https://github.com/thundron/zord-engine
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset HumanEval+: https://huggingface.co/datasets/evalplus/humanevalplus
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
