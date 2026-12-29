# ragilispec/Sekhmet-0.3-beta-Unified-VL-MTP-BF16

## Resumen

Sekhmet-0.3-beta-Unified-VL-MTP-BF16 es un checkpoint en precision BF16 de un modelo multimodal de 9B parametros desarrollado por ragilispec, derivado mediante fine-tuning del modelo base `ornith-ai/Ornith-1.5-9B` (de arquitectura hibrida Qwen3.5). El modelo combina generacion de codigo, instrucciones conversacionales y comprension de imagenes ("image-text-to-text"), con especial atencion a C++17 y Python, y anade un modulo de prediccion multi-token nativa ("Native MTP") integrado en la propia arquitectura.

La relevancia de esta ficha concreta es que se trata del checkpoint BF16 completo con 775 tensores (427 de texto, 333 de imagen y 15 de Native MTP) en formato safetensors, pensado para validacion en Transformers y vLLM, investigacion del procesamiento de imagen y de MTP, y conversion a otros formatos como GGUF, MLX o cuantizaciones. No es el artefacto recomendado para ejecucion en produccion con poca VRAM; para ello el autor publica variantes GGUF y LoRA.

La version 0.3-beta integra los deltas de cinco semillas de LoRA entrenadas con rejection fine-tuning sobre soluciones que pasan tests de ejecucion, combinando diffs de especialidad. Los idiomas declarados son japones e ingles, y la licencia es personalizada ("ornith-openfrontier-beta-notice"), no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida tipo Qwen3.5 con atencion lineal Gated DeltaNet y modulo Native MTP (prediccion multi-token), con proyector de vision |
| Parametros totales | 9.653.104.368 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); el autor publica ademas variantes Q8_0, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M y Q2_K en GGUF, con proyector F16 |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | "other" - ornith-openfrontier-beta-notice (licencia personalizada, ver LICENSE del repositorio) |
| Formato de pesos | safetensors dividido en 4 shards (mas ~19,3 GB de repo), con config, tokenizer, chat template y processor config para Transformers |

## Arquitectura y entrenamiento

El backbone es `ornith-ai/Ornith-1.5-9B`, de arquitectura hibrida Qwen3.5 que combina atencion lineal (Gated DeltaNet) con atencion completa, mas un tower de vision que aporta 333 tensores al total. Como novedad estructural, el modelo incorpora un modulo Native MTP (prediccion multi-token) de 15 tensores (`mtp.*` en BF16, `blk.32.nextn.*` en GGUF), destinado a decodificacion especulativa nativa y ahorro de pasos de generacion. En GGUF, la parte de vision se separa en un proyector F16 y los tensores de imagen quedan intactos respecto al BF16.

El post-entrenamiento se organiza en dos fases documentadas. La fase 0.3-beta (texto) aplica rejection fine-tuning (RFT) sobre soluciones que superan tests de ejecucion (P325a) mas un delta de especialidad (P295a-s42), promediando cinco semillas de LoRA (s42-s46) con `α=0.7` y `β=1.5` tras normalizar cada delta por `lora_alpha / r` y sumar en FP32; los pesos de imagen y MTP se preservan sin cambios. La fase 0.4-beta (solo para el linaje Code) amplia el rango de adaptadores de las 72 proyecciones lineales de atencion (r=8) hasta 168 proyecciones que incluyen MLP (r=32, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `out_proj`, `q_proj`, `v_proj`, `o_proj`, 336 tensores A/B), y anade una etapa de preferencias (SimPO con `β=2.0`, `γ=0.5`) combinada con SFT sobre respuestas correctas del profesor, a partir de 154 pares de pares estudiante-profesor (C++17 75, Python 44, STEM 35), entrenados 20 pasos (lr=8e-6) tras descartar 5 pares con mas de 1.408 tokens. El ensamblaje final documentado es `0.3 Code Q8_0 + 0.50×RC344 + 0.25×RC356` para el 0.4-beta Code; las matrices Q8_0 objetivo se descompone a FP32, se suman y se recomputan a 32 elementos. Los coeficientes y hashes se publican en el `BUILD_RECIPES.json` del repositorio LoRA.

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Generacion y edicion de codigo, con enfasis en C++17 y Python: la comparativa del autor en tareas C++17 pasa de 0/128 a 82/128 resoluciones conjuntas y de 78,1% por problema tras la fase 0.3-beta.
- Razonamiento matematico y problemas de sentido comun (GSM8K, MMLU-Pro CS).
- Seguimiento de instrucciones verificables (IFEval en el benchmark del autor).
- Comprension de imagenes: el modelo recibe imagen + texto y responde; el tower de vision se conserva en BF16.
- Tool calling / function calling en formato XML; el autor reporta 6/6 coincidencias semanticas en los argumentos tras el unificado.
- Prediccion multi-token nativa (Native MTP) para acelerar la generacion.
- Modo de razonamiento opcional: el tokenizer y `chat_template.jinja` exponen el interruptor `enable_thinking` (etiquetas think). Las etiquetas de razonamiento pueden desactivarse para respuestas directas.
- Multimodal con soporte de video preprocessor en configuracion, aunque no se documenta validacion de video.
- No declara soporte de audio ni salida de codigo ejecutandose automaticamente.

## Casos de uso

- **Asistente de codigo C++17 en local**: el modelo fue afinado con rejection fine-tuning sobre tests de ejecucion, por lo que puede usarse para completar funciones o arreglar errores C++ con suficiente calidad en entornos sin internet. Es adecuado porque el post-entrenamiento penaliza explicitamente soluciones que no pasan tests.
- **Generacion de scripts Python**: el modelo conserva al menos 43/100 del benchmark GenCode tras la fase 0.4-beta y un rendimiento Python estable (la fusion 2:1 de RC344 y RC356 pierde solo un problema Python). Sirve para generar utilidades CLI, parsers y tareas de automatizacion.
- **Chat de atencion al cliente en japones e ingles**: soporta conversacion multi-turno via `chat_template.jinja`. El limite de ventana no esta documentado, por lo que debe verificarse con `config.json` antes de desplegar.
- **Asistente con vision para soporte tecnico**: permite adjuntar capturas, diagramas o logs en imagen y obtener explicaciones o codigo correctivo. El tower de vision conserva los 333 tensores originales, lo que reduce regresiones respecto al base.
- **Agentes con tool calling XML**: adecuado para integraciones donde el cliente consome etiquetas XML para lanzar funciones (por ejemplo, consultar una base de datos o ejecutar una tool de navegacion). Requiere clientes que parseen XML; no es un modelo orientado a JSON nativo segun la documentacion.
- **Aceleracion de generacion con decodificacion especulativa nativa**: al incluir 15 tensores MTP, es apto para pipelines que quieren experimentar con decodificacion multi-token sin modelos drafter externos, particularmente con vLLM.
- **Validacion e investigacion en formato Transformers**: el BF16 es el punto de partida para convertir a MLX, GGUF o FP8. Es util para investigadores que quieran reproducir la fusion de semillas LoRA usando `BUILD_RECIPES.json`.
- **Ajuste sobre dominio financiero o STEM**: el modelo base ya viene preentrenado y afinado en problemas matematicos y de sentido comun; sirve como punto de partida para LoRA adicionales de nicho, siempre que la licencia lo permita.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan su modelo con `Ornith-1.5-9B` principalmente en Q8_0; el checkpoint BF16 de esta ficha **no tiene mediciones propias**. La tabla siguiente recoge los datos disponibles de la model card (0.3-beta y 0.4-beta, en Q8_0 y, cuando se indica, en F16):

| Benchmark | Ornith-1.5-9B | Sekhmet 0.3-beta | Mejora | Nota |
|---|---|---|---|---|
| IFEval estricto (N=541) | 67,84% | 71,90% | +4,07 pp | Q8_0 |
| GSM8K strict-match (N=1.319) | 84,91% | 91,58% | +6,67 pp | Q8_0 |
| GSM8K flexible-extract | 88,10% | 91,81% | +3,71 pp | Q8_0 |
| MMLU-Pro CS (N=410) | 68,54% | 72,44% | +3,90 pp | Q8_0 |
| GenCode (0.3-beta) | 58/100 | 63/100 | +5 | evaluacion publica |
| GenCode RC341 (r=32) | - | 66/100 | - | 0.4-beta, comparacion r=32 vs r=8 (64/100) |
| Tareas C++17 internas (128 problemas) | 0/128 | 82/128 resueltos conjuntos | +82 | 200/256 (78,1%) por problema |
| Vision (4 preguntas, Q8_0 + proyector F16) | - | 3/4 correctas | - | validacion manual |
| Tool calling XML (6 argumentos) | - | 6/6 coincidencia semantica | - | validacion manual |
| GSM8K RC337 (5-shot, N=50, 203 updates) | - | 78,00% | - | fase experimental 0.4-beta |
| GSM8K RC344 (8-shot, N=200, 166 updates) | - | 91,00% | - | fase experimental 0.4-beta |

Los propios autores advierten de que las comparativas entre fases cambian condiciones de entrenamiento y evaluacion, por lo que los últimos valores no son estrictamente comparables entre si.

## Requisitos de hardware

- VRAM estimada en BF16: los 4 shards suman unos **19,3 GB** de pesos; se necesita aproximadamente 20-24 GB libres para inferencia con KV cache moderado.
- VRAM en cuantizaciones GGUF (variantes publicadas por el autor): Q8_0 en torno a **10-11 GB**, Q5_K_M ~7,5 GB, Q4_K_M ~6,5 GB, Q4_K_S ~6 GB, Q3_K_M ~5,5 GB y Q2_K ~4,5 GB, con proyector F16 adicional.
- GPU recomendadas:
  - BF16 completo: NVIDIA A100 40/80 GB, H100 80 GB, L40S 48 GB; tambien una RTX 4090 24 GB con KV cache ajustado.
  - GGUF Q8_0: RTX 4090 24 GB o A6000 48 GB con holgura.
  - GGUF Q4_K_M / Q5_K_M: RTX 3090/4080 16 GB, RTX 4070 Ti 12 GB (Q4 con contexto corto) y Apple Silicon M2/M3 Pro de 16-32 GB.
- GPU de consumo: cabe en RTX 4090 (24 GB) con BF16 si se limita el contexto; en RTX 3090 y 4080 16 GB conviene usar GGUF Q5/Q4. El autor muestra ejecucion en GPU de 16 GB con llama.cpp.
- Opciones de despliegue:
  - Transformers + PyTorch (requiere version con soporte Qwen3.5): `Qwen3_5ForConditionalGeneration` y `AutoProcessor`.
  - vLLM: `vllm serve . --served-model-name sekhmet` (ejecutado desde la carpeta del modelo).
  - llama.cpp/GGUF: usar variantes Q8_0/Q5_K_M/Q4_K_M/Q3_K_M/Q2_K del repo hermano `Sekhmet-0.3-beta-Unified-GGUF` (17 GiB totales).
  - MLX (Apple Silicon): via `mlx_vlm.convert` sobre el BF16; la card advierte de revisar los pesos excluidos en la conversion.
  - Ollama: utilizable con GGUF, aunque no hay receta oficial publicada.
- Latencia y throughput: **no disponibles**; el autor solo reporta aceleracion cualitativa con Native MTP y recomienda medir en el caso de uso.
- Notas de memoria: ademas de pesos se requiere KV cache y memoria de trabajo; con 16 GB o menos, el autor recomienda offloading a CPU. Las reducciones de contexto pueden ser necesarias en consumer cards.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Sekhmet-0.3-beta-Unified-VL-MTP-BF16 (este) | 9,65B | no disponible | ja, en | ornith-openfrontier-beta-notice | Hugging Face (0 descargas, 0 likes, modelo nuevo) | Multimodal + MTP nativo, foco en C++17/Python |
| ornith-ai/Ornith-1.5-9B (base) | ~9B | no disponible | no disponible | no disponible | Hugging Face | Base de la arquitectura Qwen3.5 hibrida; comparativa directa Q8_0 en benchmarks del autor |
| Qwen3.5 (familia) | 8-9B en su variante | no disponible | chino, ingles y otros | segun variante (Apache 2.0 en Qwen publicos) | Hugging Face, Alibaba | Referencia natural de arquitectura; no hay comparativa directa publicada |
| Sekhmet-0.4-beta-Code-GGUF | hereda 9,65B | no disponible | ja, en | ornith-openfrontier-beta-notice | Hugging Face (repo hermano) | Solo codigo, mejor GenCode (66/100) y C++17 (24/24), sin vision |
| Sekhmet-0.3-beta-Unified-GGUF | 9,65B cuantizado | no disponible | ja, en | ornith-openfrontier-beta-notice | Hugging Face (repo hermano) | Misma familia en GGUF, para usuarios con poca VRAM |

Comparativa cuantitativa frente a modelos frontera de la misma talla (Llama 4, Qwen3-VL, Gemma 3, Phi-4 multimodal) **no disponible** en la informacion proporcionada.

## Limitaciones y advertencias

- **Estado beta**: la propia etiqueta indica 0.3-beta; el autor no garantiza estabilidad en produccion y recomienda validar tras conversiones.
- **Licencia personalizada**: "ornith-openfrontier-beta-notice" no es una licencia abierta estandar. Antes de uso comercial o distribucion derivada hay que leer `LICENSE`; no se puede asumir el uso comercial libre.
- **Cobertura linguistica limitada**: solo japones e ingles. Un uso en castellano puede dar resultados degradados, no disponibles como benchmark.
- **Ventana de contexto no documentada**: la model card no publica `max_position_embeddings`; para chat multi-turno largo hay que leer `config.json` o probar empiricamente.
- **Riesgo de alucinacion**: el modelo se ha afinado con datos sinteticos y en parte con verificacion por tests; fuera de dominios STEM y codigo no hay garantia de fidelidad factual. La evaluacion IFEval al ~72% indica que aun incumple instrucciones con frecuencia.
- **Sesgos**: no se documentan estudios de sesgo, toxicidad ni red-teaming. Procede desplegar con filtros y evaluacion propia.
- **Licencia de dependencias**: requiere PyTorch en una version que soporte Qwen3.5; puede no estar disponible en versiones LTS.
- **MTP y validacion**: el modulo Native MTP ocupa 15 tensores y no todos los backends lo soportan (vLLM y llama.cpp estan parcialmente validados; Ollama y MLX no). Al convertirlo a MLX hay que revisar manualmente los pesos excluidos.
- **Proyector de vision**: las metricas de imagen se reportan sobre solo 4 preguntas, sin benchmark publico. Para tareas visuales sensibles, conviene evaluar aparte.
- **Checkpoint BF16 pesado para consumo**: no cabe comodamente en GPUs de 8-12 GB; los usuarios deberan recurrir a las variantes GGUF o cuantizaciones adicionales con perdida de calidad no medida.
- **Reproducibilidad**: los propios autores avisan de que los benchmarks entre fases no son estrictamente comparables y que solo el Q8_0 ha sido evaluado; el BF16 de esta ficha no tiene mediciones publicadas.

## Enlaces

- Repositorio principal (esta ficha): https://huggingface.co/ragilispec/Sekhmet-0.3-beta-Unified-VL-MTP-BF16
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repo hermano GGUF unificado: https://huggingface.co/ragilispec/Sekhmet-0.3-beta-Unified-GGUF
- Repo hermano GGUF Code 0.4-beta: https://huggingface.co/ragilispec/Sekhmet-0.4-beta-Code-GGUF
- LoRA con recetas de fusion: https://huggingface.co/ragilispec/Sekhmet-0.4-beta-LoRA
- Checkpoint Code BF16: https://huggingface.co/ragilispec/Sekhmet-0.3-beta-Code-VL-MTP-BF16
- Assets incluidos en el repo: `assets/01_overview.jpg`, `assets/02_benchmarks.jpg`, `assets/03_architecture.jpg`, `assets/04_showcase.jpg`
- Documentacion vLLM: https://docs.vllm.ai
- Documentacion llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion MLX-VLM: https://github.com/Blaizzy/mlx-vlm
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
