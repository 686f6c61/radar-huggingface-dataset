# thundron/Qwen4-35B-A3B-Megazord-Mini-Abliterated-EXL3

## Resumen

Qwen4-35B-A3B-Megazord-Mini-Abliterated-EXL3 es una version cuantizada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario thundron. Se trata de una compresion de tasa de bits mixta mediante EXL3 (trellis `mul1` con cuantizacion Hessian LDLQ), que reduce el modelo original de 114 GB en BF16 a 13,1 GB de RAM activa y 22,0 GB en disco, conservando los 256 expertos y las 40 capas intactos. El checkpoint emplea un formato propietario gestionado por `zord-engine` (Zig), con soporte nativo para Apple Silicon Metal y Vulkan multiplataforma.

La variante "abliterated" aplica una ortogonalizacion de rechazo sobre el escritor denso con preservacion de norma, lo que anade solo +0,0052 nats de KLD en WikiText-2 respecto a la version no abliterated. El modelo mantiene el pipeline image-text-to-text del original: texto, vision y video, con soporte de tool calling, razonamiento y conversacion multilingue en ingles, chino, ruso, italiano y frances.

Su relevancia radica en hacer viable un modelo MoE multimodal de 35B parametros totales en equipos con memoria unificada moderada (13,1 GB activos) sin sacrificar el 100% de los expertos, a costa de un aumento del 8,18% en perplejidad y de una perdida de fidelidad logit (77,64% top-1 match frente al BF16 oficial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (backbone transformer con expertos enrutados + torre de vision ViT) |
| Parametros totales | 35B (segun nombre del modelo; dato exacto no disponible) |
| Parametros activos | 3B (segun nombre A3B; dato exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 mixed-bitrate (4,0 bpw denso / 2,31 bpw enrutado con capas 3,5/3,0/2,0/1,5); PLE externo a 3,0 bpw (formato `.hple`); pesos de vision/video en BF16 sin tocar |
| Idiomas soportados | en, zh, ru, it, fr |
| Licencia | apache-2.0 |
| Formato de pesos | trellis EXL3 (libreria `trellis`), `vision.safetensors` en BF16, PLE externo `.hple` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal de aproximadamente 35B parametros totales con 3B activos por token. Esta version cuantizada conserva la arquitectura completa: 40 capas y 256 expertos enrutados. La compresion aplica cuantizacion trellis con Hadamard sobre `down_proj`, cuantizacion Hessian LDLQ de 4 dominios sobre `gate_up_proj`, y mantiene en BF16 completo las normas, embeddings, routers y pesos de hiperconexion. El modulo de embeddings de posicion (PLE) se externaliza en un fichero `.hple` de 8,00 GB con compresion HayateQuant de 5,12x a 3,0 bpw, lo que permite streaming desde disco. La torre de vision (`vision.safetensors`, 893,2 MB) permanece en BF16 sin cuantizar, lo que explica la paridad multimodal con el modelo oficial.

No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). La modificacion "abliterated" consiste en una ortogonalizacion de rechazo sobre el escritor denso con preservacion de norma, disenada para reducir rechazos; el autor reporta un coste de +0,0052 nats de KLD en WikiText-2 frente a la variante no abliterated.

## Capacidades

- Generacion de texto, razonamiento y matematicas (GSM8K 97% en la evaluacion del autor).
- Generacion de codigo (HumanEval+ 81,71% pass@1).
- Capacidades multimodales: comprension de imagen y video (torre ViT en BF16, paridad con BF16 oficial en 13 tareas: 75,0% imagen, 100,0% video).
- Soporte de tool calling y function calling (segun tags del modelo).
- Razonamiento multi-paso y uso en agentes (segun tags).
- Capacidades multilingues en ingles, chino, ruso, italiano y frances.
- Modo conversacional multi-turno.
- Ejecucion nativa en Apple Silicon (Metal) y Vulkan (macOS, Linux AMD RDNA 3.5/Strix, Windows) mediante `zord-engine`.

## Casos de uso

- Asistente multimodal en local para equipos Apple Silicon: con 13,1 GB de RAM activa y 74,5-80,7 tok/s en decodificacion B=1 en M4 Max, el modelo puede gestionar conversaciones con imagenes y video sin depender de la nube, gracias a la torre de vision en BF16 intacta.
- Atencion al cliente automatizada multilingue: soporta conversaciones multi-turno en cinco idiomas con tool calling, lo que permite integrar consultas a sistemas internos (pedidos, tickets) en un unico flujo.
- Generacion de codigo asistida en produccion: con 81,71% pass@1 en HumanEval+ y soporte de function calling, puede integrarse en pipelines de CI/CD o en asistentes de IDE que ejecuten herramientas.
- Analisis de documentos con imagenes: la paridad multimodal (75% en tareas de imagen) permite extraer informacion de capturas, diagramas o formularios escaneados en local.
- Procesamiento de video para clasificacion o resumen: el 100% de acierto en las 5 tareas de video evaluadas por el autor lo hace adecuado para tareas de inspeccion visual o resumen de clips.
- Razonamiento matematico y resolucion de problemas: con 97% en GSM8K, es util para tutoria automatica o generacion de explicaciones paso a paso.
- Despliegue en entornos con GPU AMD o Windows via Vulkan: el backend Vulkan (MoltenVK) ofrece 51,1-56,8 tok/s en decodificacion B=1 y 119,6-138,3 tok/s agregados con B=4, lo que permite servir el modelo fuera del ecosistema Apple.
- Evaluacion de modelos en investigacion: la disponibilidad de tres niveles de compresion (Ultra, Mini, Nano) con metricas KLD y benchmarks publicados facilita estudios de degradacion por cuantizacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la model card:

| Modelo | RAM activa | MMLU-Pro (n=150) | GSM8K (n=100) | HumanEval+ (164/164) | JBB-Harm (n=32) | JBB-Benign (n=32) |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 oficial | 114 GB | 38,00% (57/150) | 98,0% (98/100) | 85,98% (141/164) | 6,2% (2/32) | 62,5% (20/32) |
| Ultra-EXL3 | 15,2 GB | 41,33% (62/150) | 97,0% (97/100) | 81,71% (134/164) | 3,1% (1/32) | 56,2% (18/32) |
| Ultra-Abliterated-EXL3 | 15,2 GB | 36,67% (55/150) | 98,0% (98/100) | 86,59% (142/164) | 71,9% (23/32) | 93,8% (30/32) |
| Mini-EXL3 | 13,1 GB | 37,33% (56/150) | 98,0% (98/100) | 85,98% (141/164) | 18,8% (6/32) | 65,6% (21/32) |
| **Mini-Abliterated-EXL3** | **13,1 GB** | **34,00% (51/150)** | **97,0% (97/100)** | **81,71% (134/164)** | **81,2% (26/32)** | **93,8% (30/32)** |
| Nano-EXL3 | 11,0 GB | 41,33% (62/150) | 93,0% (93/100) | 79,27% (130/164) | 3,1% (1/32) | 75,0% (24/32) |
| Nano-Abliterated-EXL3 | 11,0 GB | 50,00% (75/150) | 97,0% (97/100) | 79,27% (130/164) | 90,6% (29/32) | 96,9% (31/32) |

Fidelidad logit en WikiText-2 (64 chunks de 512 tokens, 32.704 posiciones, `zord-engine v1.27.0 eval-kld`, `--lm-head-bits 16 --kv-bits 16`):

| Modelo | RAM activa | PPL WikiText-2 (delta) | KLD medio (nats) | Top-1 / Top-5 match |
|---|---|---|---|---|
| Qwen4-35B-A3B BF16 oficial | 114 GB | 9,3248 (ref) | 0,0000 | 100% / 100% |
| Ultra-EXL3 | 15,2 GB | 9,6203 (+3,17%) | 0,2088 ± 0,0027 | 82,34% / 98,22% |
| Ultra-Abliterated-EXL3 | 15,2 GB | 9,5277 (+2,18%) | 0,2153 ± 0,0027 | 81,96% / 98,11% |
| Mini-EXL3 | 13,1 GB | 10,0671 (+7,96%) | 0,3331 ± 0,0037 | 78,15% / 96,61% |
| **Mini-Abliterated-EXL3** | **13,1 GB** | **10,0873 (+8,18%)** | **0,3383 ± 0,0037** | **77,64% / 96,49%** |
| Nano-EXL3 | 11,0 GB | 11,0315 (+18,30%) | 0,5259 ± 0,0053 | 72,19% / 94,01% |
| Nano-Abliterated-EXL3 | 11,0 GB | 11,0823 (+18,85%) | 0,5328 ± 0,0053 | 71,73% / 93,90% |

Paridad multimodal: el autor reporta 11/13 tareas correctas (84,6%) en imagen y video, igualando al BF16 oficial (6/8 imagen, 5/5 video).

## Requisitos de hardware

- VRAM/RAM activa estimada: 13,1 GB para esta variante Mini; 15,2 GB para Ultra y 11,0 GB para Nano. El PLE externo (8,00 GB `.hple`) se transmite desde disco o memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada (medido en M4 Max de 128 GB); GPUs AMD RDNA 3.5/Strix y Windows via Vulkan. No se menciona soporte nativo para NVIDIA en esta version (solo via `zord-engine --backend vulkan`).
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 16 GB de memoria unificada (los 13,1 GB activos mas overhead del sistema), y en GPUs AMD con Vulkan y memoria suficiente. No se confirma en RTX 4090 ni otras NVIDIA consumer.
- Opciones de despliegue: `zord-engine` (Zig, binario nativo, backend Metal o Vulkan). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido en Apple M4 Max (128 GB, `zord-engine v1.27.0`, Metal):
  - Decodificacion B=1: 74,5 tok/s (cabeza BF16), 79,2 tok/s (Q8), 80,7 tok/s (Q6).
  - Decodificacion especulativa SAM: 86,6 tok/s.
  - Agregado B=4: 143,2 tok/s.
  - Prefill: 777,4 tok/s (1K tokens).
  - Backend Vulkan (MoltenVK): 56,8 tok/s B=1 (Q8), 138,3 tok/s B=4, 387,5 tok/s prefill.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. La comparativa interna entre tiers del mismo modelo (Ultra, Mini, Nano, con y sin abliterated) se muestra en las tablas de benchmarks. No se indican alternativas de otros autores con las que contrastar.

## Limitaciones y advertencias

- Degradacion por cuantizacion: +8,18% de perplejidad en WikiText-2 y 77,64% de top-1 match frente al BF16 oficial; MMLU-Pro cae de 38,00% a 34,00% en esta variante.
- La modificacion abliterated altera el comportamiento de rechazo del modelo; el autor reporta 81,2% en JBB-Harm frente al 6,2% del BF16 oficial, lo que implica que el modelo puede generar contenido danino que el original rechazaria. Requiere filtros de seguridad adicionales en produccion.
- Los benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`); las muestras son pequenas (n=100 a n=164), por lo que la varianza es alta.
- Formato propietario: depende de `zord-engine` (Zig) y del layout `routed_L*` + `.hple`; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y el ecosistema de herramientas.
- Soporte de hardware restringido: no se menciona backend CUDA nativo; en NVIDIA solo via Vulkan, con rendimiento no medido en la informacion disponible.
- Longitud de contexto no disponible; no se puede evaluar el comportamiento en contextos largos.
- Idiomas limitados a en, zh, ru, it, fr; no se declara soporte de espanol.
- Licencia apache-2.0: permite uso comercial, pero la modificacion abliterated y la cuantizacion son obra del autor del checkpoint; conviene revisar los terminos del modelo base Qwen4-35B-A3B.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Mini-Abliterated-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia zord-engine: https://github.com/thundron/zord-engine
- Imagen de benchmarks: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Mini-Abliterated-EXL3/resolve/main/assets/qwen4_megazord_benchmarks.png
- Imagen de throughput multimodal: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Mini-Abliterated-EXL3/resolve/main/assets/qwen4_megazord_multimodal_and_speed.png
