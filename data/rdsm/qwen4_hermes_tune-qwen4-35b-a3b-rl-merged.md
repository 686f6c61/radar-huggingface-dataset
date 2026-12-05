# rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-merged

## Resumen

Qwen4-35B-A3B Hermes Agent Pure-RL Champion es un ajuste fino del checkpoint `Qwen/Qwen4-35B-A3B-FP8` de Qwen, publicado por el usuario rdsm. El modelo base es un MoE híbrido de 35B parámetros totales con 3,8B activos, más una tabla PLE de n-gramas de 20,5B y una capa MTP de 0,86B, con 40 capas que combinan 30 Gated DeltaNet y 10 Qwen Sparse Attention, y una ventana de contexto de 1M tokens. El ajuste se ha realizado mediante RL online multi-turno puro (GSPO) en sandboxes Docker aislados con recompensas verificables, sin demostraciones SFT ni jueces LLM externos.

El problema que aborda es el exceso de razonamiento del modelo base en flujos de agente interactivo tipo Hermes Agent: según la model card, el modelo original consume entre 60K y 150K tokens de razonamiento por suite y alcanza tasas de timeout del 25-33% en benchmarks interactivos de 10 minutos. Tras el RL, el autor reporta una reducción del 52-74% en tokens de razonamiento, cero timeouts en cinco suites Hermes y mejoras de pass rate de hasta +9,4 pp en Phase A y 120/120 en la suite sellada `blind_30` a k=4.

La relevancia actual radica en que el checkpoint se distribuye como pesos FP8 nativos fusionados sin sobrecarga de PEFT/LoRA en tiempo de inferencia, con los expertos MoE FP8, la tabla PLE, la capa MTP y el encoder de visión byte-idénticos al modelo base. El pipeline declarado es image-text-to-text, por lo que conserva capacidad multimodal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), con tabla PLE de n-gramas y capa MTP |
| Parámetros totales | 56.823.261.843 (≈56,8B, incluyendo tabla PLE de 20,5B y MTP de 0,86B; el backbone MoE es de 35B con 3,8B activos) |
| Parámetros activos | 3,8B (backbone MoE); 28.508.160 parámetros entrenables en el LoRA (0,050% del total almacenado) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | FP8 nativo (expertos MoE y tabla PLE), BF16 (atención, GDN, router, embeddings, lm_head); cuantización posterior posible a GGUF/llama.cpp, MLX, AWQ, NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 nativo, 33 shards upstream); existe release MLX `oQ4e-mtp` de 32,80 GiB |
| Tamaño del repo | 60,2 GB (≈56,0 GiB de pesos) |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 (derivado de Qwen/Qwen4-35B-A3B) |
| Pipeline | image-text-to-text |
| Librería | transformers |

## Arquitectura y entrenamiento

El backbone es un MoE híbrido de 40 capas que alterna 30 capas Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de Qwen Sparse Attention, lo que permite una ventana de 1M tokens con coste de atención reducido. Sobre el backbone se añaden una tabla PLE (probabilistic lookup embedding) de n-gramas de 20,5B parámetros y una capa MTP (multi-token prediction) de 0,86B. El checkpoint distribuido mantiene los expertos MoE y la tabla PLE en FP8, mientras que atención, GDN, router, indexer, hyper-connections, embeddings y lm_head permanecen en BF16.

El ajuste se realizó con RL online multi-turno mediante GSPO (sequence-level importance clipping con eps_low=0,004 y eps_high=0,006), en sandboxes Docker aislados con recompensas verificables (tests anti-manipulación con SHA-256, disciplina de shell, validez de esquema sin fugas, recuperación de errores y compresión de CoT con umbral de paso). El LoRA (r=32, alpha=64, 28.508.160 parámetros) se aplicó únicamente a las 130 proyecciones BF16 no cuantizadas: las tres proyecciones de `linear_attn` en las 30 capas GDN y las cuatro proyecciones de `self_attn` en las 10 capas de sparse attention. El entrenamiento usó currículo mixto de esfuerzo (high/low/off), 64 rollouts por paso, max_turns=10 y KL de referencia con beta=0,002. El checkpoint final `r2-soup-10-15` es un soup SVD Eckart-Young en float64 con r=32 al 50/50 de los checkpoints 10 y 15 de la etapa 2, fusionado de forma lossless en IEEE-754 RNE de FP32 a BF16 directamente en las proyecciones.

## Capacidades

- Generación de texto, razonamiento y código en flujos de agente multi-turno.
- Capacidad multimodal image-text-to-text heredada del modelo base (encoder de visión preservado byte a byte).
- Tool calling y uso de shell dentro de entornos Docker, con disciplina de herramientas reforzada por RL (+21,5 pp en tool discipline de Hermes según el autor).
- Razonamiento multi-paso con modos de esfuerzo configurables (`high`, `low`, `off`), incluyendo ejecución sin thinking.
- Recuperación de errores en ejecución de herramientas (95,7% reportado en `hard_dev_16` con `effort=off`).
- Compresión de cadena de pensamiento: reducción del 52-74% en tokens de razonamiento respecto al base.
- Capacidades multilingües: no disponible en la información proporcionada.
- Contexto largo de hasta 1M tokens para tareas de agente con historial extenso.

## Casos de uso

- Agentes de código autónomos en CI/CD: el modelo puede ejecutar tareas de reparación de bugs y generación de parches dentro de contenedores, con tool calling y disciplina de shell reforzada, integrándose en pipelines que validan el resultado con tests.
- Resolución de issues tipo SWE-bench: con `effort=off` mantiene pass rate competitivo (40/51 en la porción evaluada de SWE-bench Pro según el autor), adecuado para agents que priorizan latencia sobre profundidad de razonamiento.
- Asistencia interactiva con límite de tiempo: al eliminar los timeouts de 10 minutos en las suites Hermes, encaja en interfaces de chat o IDE donde el usuario espera respuesta en segundos o pocos minutos.
- Procesamiento de documentación multimodal: al conservar el encoder de visión y el pipeline image-text-to-text, puede extraer información de capturas, diagramas o PDFs renderizados junto con texto.
- Análisis de repositorios grandes: la ventana de 1M tokens permite cargar múltiples ficheros y el historial completo de una sesión de agente sin truncar.
- Despliegue en Apple Silicon: la release MLX `oQ4e-mtp` (32,80 GiB) permite ejecución local en equipos con memoria unificada alta, con mejoras reportadas de +15 a +41,6 pp a 3× velocidad.
- Automatización de tareas de sistema en sandbox: el entrenamiento con recompensas de disciplina de shell y anti-manipulación lo hace adecuado para entornos donde el agente ejecuta comandos y debe respetar restricciones.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Configuración | Resultado | Respecto al base |
|---|---|---|---|
| Phase A (Hermes) | interactivo | 90,6% pass | +9,4 pp |
| blind_30 (sellada) | k=4 | 100,0% (120/120) | no disponible |
| frontier_20 | k=4 | mejora | +6,3 pp / +10,0 pp pass^4 |
| hard_dev_16 | effort=off | 87,5% | +12,5 pp (desde 75,0%) |
| Hermes tool discipline | effort=off | 50,4% | +21,5 pp (desde 28,9%) |
| SWE-bench Pro (porción 40/51) | effort=off | +5,0 pp pass rate pareado | no disponible |
| Suites Hermes (5) | interactivo 10 min | 0 timeouts | desde 25-33% de timeouts |
| MLX Apple Silicon | 3× velocidad | +15,0 a +41,6 pp | no disponible |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 nativos ocupan ≈56,0 GiB, por lo que se necesita al menos 64 GB de VRAM para cargar el checkpoint completo sin cuantizar más.
- GPU recomendadas: H100 80 GB, A100 80 GB o H200 para el checkpoint FP8 completo; múltiples RTX 4090 (24 GB) no bastan sin cuantización adicional.
- Consumer GPU: no cabe en una RTX 4090 ni en GPUs de 24-48 GB en formato FP8 nativo; requiere cuantización posterior (GGUF Q4, AWQ, NVFP4) o la release MLX para Apple Silicon con memoria unificada de al menos 32 GB.
- Opciones de despliegue: vLLM y SGLang para el checkpoint FP8 (drop-in, sin PEFT runtime); llama.cpp/GGUF, MLX y AWQ/NVFP4 tras cuantización downstream; transformers como librería declarada.
- Latencia y throughput: no disponibles de forma absoluta; el autor reporta mejoras de velocidad de 3× en MLX respecto al base y eliminación de timeouts en benchmarks de 10 minutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-merged | 56,8B totales / 3,8B activos | 1M | Apache 2.0 | HF (este repo) | RL puro para agente Hermes, FP8 nativo |
| Qwen/Qwen4-35B-A3B-FP8 | 35B MoE / 3,8B activos (+PLE y MTP) | 1M | Apache 2.0 | HF | Base sin ajuste; over-thinking y timeouts en agentes según el autor |
| rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-lora | 35B MoE + LoRA de 54,41 MiB | 1M | Apache 2.0 | HF | Mismo ajuste como adaptador PEFT, requiere runtime LoRA |
| rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-oQ4e-mlx | ≈32,80 GiB cuantizado | 1M | Apache 2.0 | HF | Versión MLX para Apple Silicon |

No se dispone de datos de benchmarks comparativos con otras familias de modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación autónoma: el autor advierte explícitamente que fue diseñado, entrenado y evaluado sin intervención humana y recomienda evaluar en tareas propias antes de producción.
- Tradeoff de horizonte largo: las ganancias en velocidad y pass rate a corto y medio plazo vienen acompañadas de un posible empeoramiento en tareas de horizonte de 30 minutos con `effort=high` (profundidad de CoT en PRs de GitHub), según la sección de tradeoffs de la model card.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser un modelo de agente con tool calling, los errores pueden propagarse a acciones reales en el entorno.
- Sesgos: no documentados en la información proporcionada.
- Idiomas: no se especifican los idiomas soportados; el modelo base Qwen suele ser multilingüe, pero este checkpoint no declara cobertura.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y recomienda revisar los tradeoffs antes de desplegar.
- El checkpoint FP8 nativo requiere hardware de 80 GB o cuantización adicional; la fusión lossless está garantizada solo en las 130 proyecciones BF16, no en los tensores FP8 (que son byte-idénticos al base, no reentrenados).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-merged
- Adaptador LoRA: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-lora
- Versión MLX: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-oQ4e-mlx
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo base BF16: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release hermana: https://huggingface.co/rdsm/inkling_hermes_tune-inkling-2-mini-rl-merged
