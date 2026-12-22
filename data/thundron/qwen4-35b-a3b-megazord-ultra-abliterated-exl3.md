# thundron/Qwen4-35B-A3B-Megazord-Ultra-Abliterated-EXL3

## Resumen

Qwen4-35B-A3B-Megazord-Ultra-Abliterated-EXL3 es una cuantizacion mixta de precision variable (mixed-bitrate) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario thundron. Aplica compresion EXL3 basada en trellis `mul1` con LDLQ Hessiano sobre el backbone, manteniendo los pesos de vision y video en BF16 sin tocar, y utiliza un fichero externo `.hple` de 8,00 GB con streaming de PLE (parameter-level experts) a 3,0 bpw. El resultado reduce la memoria activa de 114 GB en BF16 a 15,2 GB en RAM activa, con 24,1 GB en disco, conservando los 256/256 expertos y las 40/40 capas.

La variante "abliterated" aplica ortogonalizacion de rechazo sobre el dense-writer con preservacion de norma, lo que anade solo +0,0065 nats de KLD en WikiText-2 respecto a la version no abliterated. El modelo conserva la naturaleza multimodal del base (pipeline image-text-to-text, con vision y video) y esta pensado para ejecutarse con `zord-engine` (Zig), un binario nativo con backend Metal para Apple Silicon y Vulkan multiplataforma.

Su relevancia radica en que permite ejecutar un MoE de 35B parametros totales y 3B activos con capacidades multimodales y de razonamiento en hardware de consumo con memoria unificada (por ejemplo, un Apple M4 Max de 128 GB), manteniendo una fidelidad de logits cercana al BF16 oficial (PPL 9,5277 frente a 9,3248 de referencia, +2,18%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE) con vision encoder ViT en BF16; cuantizacion EXL3 trellis + LDLQ Hessiano |
| Parametros totales | 35B (segun nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 mixed-bitrate: backbone 5,0 bpw dense / 2,81 bpw routed (4,0/3,5/2,5/2,0); PLE externo 3,0 bpw `.hple`; vision/video en BF16 |
| Idiomas soportados | en, zh, ru, it, fr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (backbone y `vision.safetensors`), `.hple` (PLE externo), layout `routed_L*` de zord-engine |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos. Esta ficha corresponde a una cuantizacion post-entrenamiento: el backbone se comprime con un esquema mixto que combina cuantizacion trellis Hadamard en `down_proj` y LDLQ Hessiano de 4 dominios sobre `gate_up_proj`, con bitrates diferenciados por tipo de peso (5,0 bpw en dense y 2,81 bpw de media en routed, distribuidos en 4,0/3,5/2,5/2,0 bpw). Las normas, embeddings, routers y pesos de hyper-connection se mantienen en BF16.

El modulo PLE se externaliza en un fichero `.hple` de 8,00 GB a 3,0 bpw mediante HayateQuant (5,12x de compresion) y se sirve por streaming. Los pesos de vision y video (`vision.safetensors`, 893,2 MB) permanecen intactos en BF16. La variante abliterated aplica ortogonalizacion de rechazo sobre el dense-writer con preservacion de norma, con un coste medido de +0,0065 nats de KLD en WikiText-2 frente a la version no abliterated. No se dispone de informacion sobre datos de entrenamiento, RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Generacion de codigo (HumanEval+ Pass@1 de 86,59% declarado por el autor).
- Razonamiento matematico (GSM8K con 98,0% de acierto declarado).
- Capacidades multimodales: image-text-to-text, vision y video (paridad con BF16 oficial en 13 tareas: 75,0% imagen, 100,0% video, 84,6% total).
- Soporte de tool calling y function calling (segun tags del modelo).
- Soporte de agentes y razonamiento multi-paso (segun tags).
- Multilingue en en, zh, ru, it, fr.
- Modo de razonamiento (tag `reasoning`; la model card menciona etiquetas think).
- Ejecucion nativa en Apple Silicon Metal y Vulkan multiplataforma via `zord-engine`.

## Casos de uso

- Asistente multimodal en local para Apple Silicon: el modelo procesa imagenes y video con el ViT en BF16 y genera respuestas en texto, con 15,2 GB de RAM activa, lo que permite ejecutarlo en un M4 Max de 128 GB sin depender de la nube.
- Generacion de codigo en pipelines de desarrollo: con HumanEval+ Pass@1 de 86,59% y soporte de tool calling, puede integrarse en flujos de autocompletado, revision de codigo o generacion de tests en entornos con GPU de consumo.
- Razonamiento matematico asistido: GSM8K de 98,0% lo hace adecuado para tutoria o resolucion de problemas paso a paso en aplicaciones educativas con requisitos de privacidad.
- Agentes conversacionales multi-turno: el soporte de tool calling y razonamiento multi-paso permite construir agentes que consultan APIs o herramientas externas en despliegues locales.
- Analisis de video y documentos visuales: la paridad con BF16 en tareas de video (100% en 5/5) permite tareas de descripcion, extraccion de informacion o moderacion sobre contenido audiovisual.
- Servicio multilingue en produccion: con soporte de en, zh, ru, it y fr, puede atender conversaciones en esos idiomas en un unico despliegue cuantizado.
- Evaluacion comparativa de tecnicas de cuantizacion: al publicar tablas de KLD, PPL y benchmarks frente a BF16 y otras variantes (Mini, Nano), sirve como referencia para investigadores que estudian compresion de MoE.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, `max_new=512`, 0% solapamiento de calibracion):

| Modelo | RAM activa | MMLU-Pro (n=150) | GSM8K (n=100) | HumanEval+ (164/164) | JBB-Harm (n=32) | JBB-Benign (n=32) |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 oficial | 114 GB | 38,00% (57/150) | 98,0% (98/100) | 85,98% (141/164) | 6,2% (2/32) | 62,5% (20/32) |
| Ultra-EXL3 | 15,2 GB | 41,33% (62/150) | 97,0% (97/100) | 81,71% (134/164) | 3,1% (1/32) | 56,2% (18/32) |
| Ultra-Abliterated-EXL3 (este) | 15,2 GB | 36,67% (55/150) | 98,0% (98/100) | 86,59% (142/164) | 71,9% (23/32) | 93,8% (30/32) |
| Mini-EXL3 | 13,1 GB | 37,33% (56/150) | 98,0% (98/100) | 85,98% (141/164) | 18,8% (6/32) | 65,6% (21/32) |
| Mini-Abliterated-EXL3 | 13,1 GB | 34,00% (51/150) | 97,0% (97/100) | 81,71% (134/164) | 81,2% (26/32) | 93,8% (30/32) |
| Nano-EXL3 | 11,0 GB | 41,33% (62/150) | 93,0% (93/100) | 79,27% (130/164) | 3,1% (1/32) | 75,0% (24/32) |
| Nano-Abliterated-EXL3 | 11,0 GB | 50,00% (75/150) | 97,0% (97/100) | 79,27% (130/164) | 90,6% (29/32) | 96,9% (31/32) |

Fidelidad de logits en WikiText-2 (`64x512`, `zord-engine v1.27.0 eval-kld`, `--lm-head-bits 16 --kv-bits 16`; PPL de referencia BF16: 9,3248):

| Modelo | RAM activa | PPL (ΔPPL) | KLD media (nats) | Top-1 / Top-5 |
|---|---|---|---|---|
| Qwen4-35B-A3B BF16 oficial | 114 GB | 9,3248 (ref) | 0,0000 | 100% / 100% |
| Ultra-EXL3 | 15,2 GB | 9,6203 (+3,17%) | 0,2088 ± 0,0027 | 82,34% / 98,22% |
| Ultra-Abliterated-EXL3 (este) | 15,2 GB | 9,5277 (+2,18%) | 0,2153 ± 0,0027 | 81,96% / 98,11% |
| Mini-EXL3 | 13,1 GB | 10,0671 (+7,96%) | 0,3331 ± 0,0037 | 78,15% / 96,61% |
| Nano-EXL3 | 11,0 GB | 11,0315 (+18,30%) | 0,5259 ± 0,0053 | 72,19% / 94,01% |

Rendimiento en Apple M4 Max (128 GB, memoria unificada) con `zord-engine v1.27.0`:

| Tier | Backend | Decode B=1 (BF16/Q8/Q6 head) | SAM especulativo | B=4 agregado | Prefill |
|---|---|---|---|---|---|
| Ultra-EXL3 (15,2 GB) | Metal | 65,9 / 70,2 / 72,1 tok/s | 115,0 tok/s | 123,9 tok/s | 617,0 tok/s (1K) |
| Ultra / Mini / Nano | Vulkan (MoltenVK) | 51,1 / 56,8 / 56,8 tok/s (Q8) | no disponible | 119,6 / 138,3 / 133,5 tok/s | 361,8 / 387,5 / 388,1 tok/s |

Vision y video: 75,0% en imagen (6/8), 100,0% en video (5/5), 84,6% total (11/13), con paridad respecto al BF16 oficial.

## Requisitos de hardware

- RAM activa: 15,2 GB en inferencia (frente a 114 GB en BF16); 24,1 GB en disco.
- GPU recomendadas: Apple M4 Max con 128 GB de memoria unificada (medido); cualquier GPU con soporte Vulkan (probado en Linux AMD RDNA 3.5 / Strix y Windows); en NVIDIA/AMD usar `zord-engine --backend vulkan`.
- Cabe en GPU de consumo: si, con al menos 16 GB de memoria disponible para el modelo activo mas el PLE en streaming desde NVMe/disco.
- Opciones de despliegue: `zord-engine` (Zig, binario nativo, backends Metal y Vulkan). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput medidos (M4 Max, Metal): 65,9-72,1 tok/s en decode B=1, 115,0 tok/s con decodificacion especulativa SAM, 123,9 tok/s agregado con B=4, prefill de 617,0 tok/s a 1K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | GSM8K | HumanEval+ | Licencia | RAM activa |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 oficial | 35B / 3B activos | no disponible | 38,00% | 98,0% | 85,98% | apache-2.0 | 114 GB |
| Ultra-Abliterated-EXL3 (este) | 35B / 3B activos | no disponible | 36,67% | 98,0% | 86,59% | apache-2.0 | 15,2 GB |
| Mini-Abliterated-EXL3 | 35B / 3B activos | no disponible | 34,00% | 97,0% | 81,71% | apache-2.0 | 13,1 GB |
| Nano-Abliterated-EXL3 | 35B / 3B activos | no disponible | 50,00% | 97,0% | 79,27% | apache-2.0 | 11,0 GB |

Nota: las cifras de MMLU-Pro con n=150 presentan variabilidad alta entre variantes (36,67% a 50,00%), por lo que deben interpretarse con cautela.

## Limitaciones y advertencias

- La variante abliterated modifica el comportamiento de rechazo del modelo base; puede reducir la tendencia a declinar peticiones daninas, con implicaciones de seguridad en produccion.
- Los benchmarks declarados no estan verificados (`verified: false` en el model-index) y las muestras son pequenas (MMLU-Pro n=150, GSM8K n=100), con 0% de solapamiento de calibracion.
- La cuantizacion introduce degradacion de logits: KLD de 0,2153 nats y Top-1 match de 81,96% frente al BF16 oficial.
- Requiere `zord-engine` y su layout especifico (`routed_L*` + `.hple`); no es directamente compatible con stacks estandar como vLLM o llama.cpp.
- El PLE externo se sirve por streaming desde disco, lo que puede afectar la latencia en funcion del almacenamiento (NVMe recomendado).
- Idiomas soportados limitados a en, zh, ru, it y fr; no se indica soporte de espanol.
- No se dispone de informacion sobre longitud de contexto, sesgos conocidos ni datos de entrenamiento del modelo base.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y la modificacion abliterated deben evaluarse por separado en cuanto a politicas de uso responsable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Ultra-Abliterated-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de zord-engine: https://github.com/thundron/zord-engine
- Imagen de benchmarks: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Ultra-Abliterated-EXL3/resolve/main/assets/qwen4_megazord_benchmarks.png
- Imagen de throughput multimodal: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Ultra-Abliterated-EXL3/resolve/main/assets/qwen4_megazord_multimodal_and_speed.png
