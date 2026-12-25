# tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF es una compilacion GGUF cuantizada y podada del modelo MoE Qwen/Qwen4-35B-A3B (licencia Apache-2.0), publicada por tenet-lab. El autor aplica una reduccion de expertos de 256 a 112 mediante una combinacion de REAP (expert pruning) y destilacion por forward-KL con top-64 del profesor, guiada por calibracion de activaciones, hasta obtener un modelo compacto de aproximadamente 16B parametros totales con 3B activos por token.

El paquete usa una disposicion hibrida de memoria: un primer shard MoE puro en VRAM de GPU (10,10 GiB, Q4_K_M) y un segundo shard con la tabla dispersa de embeddings por capa (PLE/Engram) en RAM del host (10,73 GiB, IQ4_NL), ejecutable con `-ot per_layer_token_embd=CPU`. El total CKA-Q4_K_M ocupa 20,83 GiB e incluye un shard CKA-IQ3_M y el proyector multimodal `mmproj`, lo que habilita la entrada de imagen y texto.

Es relevante ahora porque permite desplegar un MoE con vision y razonamiento en equipos de consumo (GPU de 4-16 GB de VRAM y Mac) y en entornos air-gapped, con enfasis declarado en aplicaciones de seguridad (appsec/devsecops), baja sobrerrechazo y reduccion de respuestas verbosas. El modelo se distribuye exclusivamente en formato GGUF para llama.cpp/Ollama/LM Studio, no en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con mecanismo PLE (per-layer embeddings/Engram) y shard de vision; derivado de Qwen4-35B-A3B |
| Parametros totales | 37.792.221.056 (~37,8B, segun metadatos del Hub); el nombre comercial indica 16B tras poda de expertos, discrepancia atribuible a los pesos almacenados |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | No declarada en la model card; el ejemplo de arranque usa `-c 16384` |
| Tipos de cuantizacion | CKA-Q4_K_M (20,83 GiB total), CKA-IQ3_M y IQ4_NL para el shard PLE/Engram |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Q4_K_M`, `IQ4_NL`, `Q8_0` en MTP), con `mmproj` para vision |

## Arquitectura y entrenamiento

Arquitectura Mixture-of-Experts heredada de Qwen4-35B-A3B: 256 expertos enrutados de origen, reducidos a 112 expertos por capa. El podado combina REAP (pruning de expertos guiado por activaciones) con destilacion teacher top-64 forward-KL, es decir, la salida del profesor se calcula solo sobre la probabilidad acumulada de sus 64 expertos mas probables para coste de entrenamiento manejable. La compilacion integra ademas PLE (per-layer token embeddings) como tabla dispersa en RAM y un shard de proyector multimodal (vision) aparte.

Los datos concretos de entrenamiento (tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. Si se declaran dos innovaciones de empaquetado: cuantizacion CKA calibrada por activaciones con imatrix y la particion GPU/host (`-ot per_layer_token_embd=CPU`) para que el MoE puro residua en VRAM y la tabla de embeddings residua en RAM. El paquete incluye asimismo un MTP (multi-token prediction) en `blk.40` cuantizado Q8_0.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Razonamiento aritmetico y matematico (GSM8K 95% declarado).
- Generacion de codigo con evaluacion de pass@1 (HumanEval 88,33% declarado).
- Entrada multimodal imagen-texto (`image-text-to-text`, shard `mmproj`).
- Capacidades orientadas a appsec y devsecops: ajuste declarado de baja sobrerrechazo y calibracion de falsos rechazos (`false-refusal-calibration`, `low-overrefusal`).
- Estilo de salida "terse" (conciso) para reducir verbosidad en produccion.
- Despliegue local compatible con llama.cpp, Ollama y LM Studio.
- No se confirma explicitamente soporte de tool calling ni de agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Analisis de seguridad de codigo en pipelines CI/CD: el modelo revisa diffs y fragmentos de codigo con HumanEval ~88% y estilo terse para emitir comentarios cortos de revision; su enfoque devsecops reduce rechazos innecesarios ante preguntas legitimas de hacking etico o analisis de vulnerabilidades.
- Auditoria air-gapped en entornos sin red: la division VRAM+RAM y el empaquetado GGUF permiten ejecutar en portatiles o equipos de 16 GB sin conexion, util en cumplimiento y respuesta a incidentes.
- Asistente de atencion al cliente con bajo rechazo: el ajuste de falsos rechazos y la salida concisa encajan en flujos de soporte donde frases evasivas ("no puedo ayudar con eso") degradan la experiencia; se usaria con un contexto de 16k configurado con `-c 16384`.
- Revision de imagenes en documentacion tecnica: el shard de vision permite describir capturas, diagramas de red o interfaces en el contexto de auditoria de sistemas; se procesa junto al texto via `image-text-to-text`.
- Evaluacion de calidad de codigo en pre-commit local: con 3B activos y 10 GiB en VRAM (shard 1) mas RAM del host, se puede lanzar en una RTX 4080/4090 o equipo de gama alta para validar fragmentos antes de enviar a revision.
- Agente de calculo asistido en notebooks: su GSM8K de 95% permite resolver problemas aritmeticos intermedios (estimaciones de coste cloud, presupuesto de recursos) sin llamadas externas.
- Prototipado rapido de asistentes tecnicos en Mac: al ser GGUF y con split CPU/GPU, funciona con llama.cpp y Ollama en Apple Silicon sin CUDA.

## Benchmarks y rendimiento

Datos declarados por el autor (`verified: false`), evaluados con la cuantizacion CKA-Q4_K_M en llama-server con CUDA:

| Benchmark | Metrica | Resultado |
|---|---|---|
| GSM8K | Accuracy (0-shot) | 95,00% |
| HumanEval | Pass@1 | 88,33% |
| WikiText-2 | Perplexity | 2,6922 |

No hay resultados publicados en la informacion disponible para MMLU, MMLU-Pro, GPQA u otros conjuntos, ni comparativas oficiales frente a modelos similares.

## Requisitos de hardware

- Shard 1 (`Q4_K_M`, MoE puro + MTP `blk.40`): 10,10 GiB en VRAM de GPU.
- Shard 2 (tabla PLE/Engram, `IQ4_NL`): 10,73 GiB en RAM del host (`-ot per_layer_token_embd=CPU`).
- Total CKA-Q4_K_M: 20,83 GiB sumando ambas partes, incluyendo CKA-IQ3_M y `mmproj`.
- Se mencionan tambien variantes cuantizadas mas pequenas (CKA-IQ3_M) para GPUs de menor VRAM, sin cifra exacta declarada.
- GPU recomendadas: no especificadas; para ~10 GiB en VRAM caben en RTX 4080 (16 GB), RTX 4090 (24 GB), A100 y H100. En GPU de 12 GB (RTX 3060/4070) el shard 1 entra pero el margen para KV cache con contexto 16k es ajustado.
- En equipos de consumo: el requisito combinado es ~10 GiB VRAM + ~11 GiB RAM; es viable en portatiles de 32 GB RAM y Apple Silicon con GPU unificada.
- Requiere llama.cpp a partir del build #33626; tambien compatible con Ollama y LM Studio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-Qwen4-16B-A3B-Compact-v4-GGUF (este) | ~37,8B totales / ~3B activos (nombrado 16B) | 16k en ejemplo | Apache-2.0 | MoE podado 256→112 expertos, vision, PLE split |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible | Apache-2.0 | Base original sin podar, solo safetensors |
| Tenet-Qwen4-12B-A3B-UltraCompact-v4-GGUF | 12B (nombrados) | No disponible | Apache-2.0 | Variante mas pequeña del mismo autor, 7,8 GiB |
| Tenet-Qwen3.6-16B-A3B-Compact-v4-GGUF | 16B (nombrados) | No disponible | Apache-2.0 | Misma receta sobre Qwen3.6 |

No se dispone de comparaciones de benchmarks frente a modelos de terceros del mismo tamano (Llama, Mistral, Gemma) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo podado: la reduccion de 256 a 112 expertos puede degradar tareas de razonamiento especializado no cubiertas por los benchmarks declarados (GSM8K/HumanEval).
- Los benchmarks (95% GSM8K, 88,33% HumanEval) estan marcados como `verified: false` por el autor y evaluados sobre una cuantizacion Q4_K_M, no sobre pesos completos; no son comparables directamente con cifras de safetensors de la base.
- Discrepancia entre el nombre comercial (16B) y los parametros en metadatos del Hub (37,79B): conviene verificar la variante real antes de dimensionar infraestructura.
- La cuantizacion Q4_K_M y la poda pueden introducir alucinaciones o errores en tareas de codigo de frontera; se recomienda evaluar en el dominio concreto.
- El shard 2 (PLE/Engram) exige RAM del host y el flag `-ot per_layer_token_embd=CPU`; ignorarlo provoca errores de memoria.
- Requiere llama.cpp #33626 o superior; versiones antiguas no cargaran el split.
- Licencia Apache-2.0 permite uso comercial, pero el modelo hereda las obligaciones de atribucion del base Qwen4-35B-A3B.
- El enfasis en baja sobrerrechazo puede implicar respuestas menos conservadoras en dominios sensibles (seguridad ofensiva); no se han publicado tasas de error o sesgo.
- Los idiomas soportados no se declaran; no asumir capacidades multilingues.
- No hay informacion sobre tool calling, agentes o decodificacion especulativa; no asumir soporte en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub (CLI y fuente): https://github.com/mrAndreyIsachenko/tenet-lab
- Paper Tenet v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Edere PR Gate: https://tenet-lab.org/edere.html
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Benchmark SecGym-Eval (dataset): https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Benchmark SecGym-Eval (repo): https://github.com/tenet-lab/SecGym-Eval
- Notebook Colab (T4): https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Herramienta de dificultad 7: https://linear.app/linear/issue/ENG-7/revisar-issue-de-prueba
- Variantes relacionadas:
  - https://huggingface.co/tenet-lab/Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF
  - https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
  - https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
  - https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
  - https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
