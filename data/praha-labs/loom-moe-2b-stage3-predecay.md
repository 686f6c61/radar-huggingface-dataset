# Praha-Labs/Loom-MOE-2B-Stage3-PreDecay

## Resumen

Loom-MOE-2B-Stage3-PreDecay es un checkpoint intermedio de la serie Loom-MOE-2B, desarrollada por Praha-Labs. Se trata de una conversion de denso a mixtura de expertos (MoE) del modelo Qwen3.5-2B-Base, un decodificador de texto hibrido que alterna capas de atencion lineal Gated-DeltaNet con capas de atencion completa. El checkpoint corresponde al paso 17.928 (18,8B de los 23,5B tokens del Stage-3), capturado al final de la fase de learning rate constante e inmediatamente antes del decaimiento, con el objetivo declarado de mostrar que aporta dicha fase de decaimiento.

El modelo mantiene 24 capas, de las cuales 20 (capas 2 a 21) son capas MoE con 32 expertos enrutados de dimension 384, top-4 mas un experto compartido de dimension 768. El total de parametros es de aproximadamente 2,8B, con unos 0,78B activos no-embedding por token. El vocabulario es de 248.320 tokens con embeddings atados y la longitud de contexto alcanza los 262.144 tokens.

La relevancia de esta publicacion es fundamentalmente de investigacion: documenta el proceso de conversion denso-MoE y el efecto del entrenamiento de mid-training en un modelo pequeno. No es un checkpoint para produccion: el propio autor advierte que el conocimiento y las matematicas quedan por debajo del Qwen3.5-2B denso original y que el modelo no esta alineado ni ajustado en seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Gated-DeltaNet / atencion completa con capas MoE (conversion denso-MoE de Qwen3.5-2B-Base) |
| Parametros totales | ~2,8B (texto) |
| Parametros activos | ~0,78B no-embedding por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (solo pesos bf16 en el checkpoint publicado) |
| Idiomas soportados | Ingles (entrenamiento con sesgo hacia ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pt` (dict con `state_dict`, `route_scale`, `args`); no cargable directamente con transformers |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen3.5-2B-Base: 24 capas con patron repetido de 3 capas de atencion lineal Gated-DeltaNet por cada capa de atencion completa, hidden size 2048, dimension de cabeza 256, 8 cabezas de atencion y 2 cabezas KV. Las capas 0-1 y 22-23 permanecen densas; las capas 2-21 se convierten en MoE mediante una conversion estilo CMoE: las neuronas se agrupan en clusters equilibrados por patron de activacion, los expertos se generan por copias simples, el router se ajusta por regresion ridge y la salida enrutada se escala por top_k. El enrutamiento es dropless, con router en FP32, gating sigmoide con normalizacion top-k, balanceo por sesgo aux-loss-free y escala enrutada de 4,0.

El entrenamiento del Stage-3 se inicializa desde Loom-MOE-2B-Stage2 y consume 23,5B tokens (este checkpoint: 18,8B), cada documento usado como maximo una vez, con deduplicacion exacta y decontaminacion de 13-gramas. La mezcla incluye replay del stage-2 (26,5%), datos agenticos y de uso de herramientas (28,0%), chat e instrucciones (14,4%), codigo (11,7%), QA de Ultra-FineWeb-L3 (8,5%), matematicas (8,5%) y ciencia (2,5%). Se uso AdamW con LR pico 6e-5, warmup de 40 pasos y schedule WSD con decaimiento en el ultimo 20% de los tokens. No hubo destilacion de conocimiento. El entrenamiento se ejecuto en 4 GPU B200 durante los primeros ~9B tokens y luego en 3-4 GPU.

## Capacidades

- Generacion de texto en ingles con contexto largo de hasta 262.144 tokens.
- Razonamiento basico y respuesta a preguntas, aunque con rendimiento claramente inferior al modelo denso de origen.
- Matematicas elementales y de competicion (entrenado con AoPS y FineMath), con resultados limitados.
- Generacion de codigo (entrenado con opc-fineweb-code-corpus, commitpack y commitpackft), aunque HumanEval y MBPP caen respecto al denso.
- Tool calling y function calling: entrenado explicitamente con trazas agenticas y de herramientas (Nemotron-SFT-Agentic-v4, Nemotron-Agentic-v1), pero con sobre-rechazo (no-call) todavia presente.
- Seguimiento de instrucciones y conversacion multi-turno (IFEval por encima del denso original).
- Razonamiento multi-paso en escenarios agenticos, aunque la fiabilidad es limitada.
- Sin capacidades de vision: el codificador visual de Qwen3.5 no esta incluido.
- Sin modo thinking explicito ni soporte de audio.

## Casos de uso

- Investigacion sobre conversion denso-MoE: el checkpoint permite reproducir y analizar el efecto del decaimiento de learning rate comparando con Loom-MOE-2B-Stage3, ya que ambos comparten inicializacion y mezcla de datos.
- Estudio del enrutamiento de expertos: al ser un checkpoint intermedio con router en FP32 y balanceo aux-loss-free, es util para analizar la distribucion de carga entre expertos y la evolucion del sesgo de enrutamiento durante el entrenamiento.
- Experimentos de mid-training en modelos pequenos: la mezcla documentada (agentico, codigo, matematicas, ciencia) y el schedule WSD sirven como referencia para disenar recetas de entrenamiento en modelos de ~2-3B parametros.
- Evaluacion de tool calling en modelos no alineados: el sobre-rechazo medido en BFCL (31,5% de no-call en este checkpoint frente a 9,6% en el final) lo convierte en un caso de estudio util para analizar el fallo de llamada a herramientas.
- Generacion de texto en ingles con contexto largo en entornos de investigacion: los 262.144 tokens de ventana permiten probar tareas de recuperacion y resumen sobre documentos extensos, siempre con validacion manual.
- Base para experimentos de alineacion y seguridad: al no estar ajustado en seguridad, sirve como punto de partida controlado para estudiar tecnicas de RLHF/DPO y medir su impacto en un modelo MoE pequeno.

## Benchmarks y rendimiento

Resultados publicados en la model card, ejecutados en el harness propio del proyecto (subconjuntos de 500 items, bf16, una slice MIG). No estan verificados por leaderboards.

| Eval | Qwen3.5-2B denso | Stage-3 @ 18,8B (pre-decay) | Stage-3 final (23,5B) |
|---|---|---|---|
| MMLU | 55,7 | 47,2 | 48,6 |
| HellaSwag | 59,2 | 54,6 | 54,2 |
| ARC-Easy | 70,8 | 64,6 | 67,4 |
| GSM8K | 63,4 | 35,8 | 38,2 |
| MATH-500 | 34,6 | 17,4 | 21,4 |
| IFEval | 45,3 | 51,9 | 52,5 |
| HumanEval | 32,3 | 20,7 | 19,5 |
| MBPP | 34,0 | 24,2 | 24,2 |
| BFCL (v3 non-live AST) | 76,9 | 47,5 | 72,1 |
| Tool-call exact match (held-out) | 46,3 | 55,3 | 56,5 |
| Held-out val loss | 1,412 | 1,288 | 1,2505 |

## Requisitos de hardware

- VRAM estimada para inferencia: al menos ~6 GB en bf16 para los ~2,8B parametros totales mas overhead de activaciones y contexto; el repo ocupa 5,5 GB. No se han publicado mediciones de VRAM reales.
- GPU recomendadas: el entrenamiento se realizo en NVIDIA B200; para inferencia son suficientes GPU con 8-16 GB de VRAM en bf16, como RTX 4090, RTX 3090, A10 o L4.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16; en cuantizaciones de 4 bits cabria en 6 GB, aunque no se distribuyen pesos cuantizados oficiales.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa, ya que el checkpoint `.pt` requiere el codigo de entrenamiento del repositorio (moe_model.py, train.py) para construir el modelo y cargar el state_dict. No hay version GGUF ni safetensors publicada.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|---|
| Loom-MOE-2B-Stage3-PreDecay (este) | ~2,8B totales / ~0,78B activos | 262.144 | 47,2 | 35,8 | Apache-2.0 | PyTorch `.pt` |
| Loom-MOE-2B-Stage3 (final) | ~2,8B totales / ~0,78B activos | 262.144 | 48,6 | 38,2 | Apache-2.0 | PyTorch `.pt` |
| Qwen3.5-2B-Base (denso) | ~2B | 262.144 | 55,7 | 63,4 | Apache-2.0 | safetensors (transformers) |
| Loom-MOE-2B-Stage2 | ~2,8B totales / ~0,78B activos | 262.144 | no disponible | no disponible | Apache-2.0 | PyTorch `.pt` |

## Limitaciones y advertencias

- Checkpoint de investigacion, no de produccion; el propio autor lo desaconseja para uso real.
- Conocimiento y matematicas claramente por debajo del Qwen3.5-2B denso (MMLU 47,2 frente a 55,7; GSM8K 35,8 frente a 63,4).
- Entrenado solo con texto y con datos mayoritariamente en ingles; sin codificador visual y sin soporte multilingue declarado.
- No ajustado en seguridad ni alineado: puede generar texto incorrecto, sesgado o inseguro.
- Tool calling poco fiable: sobre-rechazo (no-call) del 31,5% en BFCL en este checkpoint.
- El checkpoint no es cargable con transformers; requiere el codigo del repositorio de entrenamiento y construir el modelo manualmente.
- Resultados de evaluacion del harness propio del proyecto, no verificados por leaderboards externos.
- Licencia Apache-2.0 heredada de Qwen3.5-2B, pero los datasets de entrenamiento tienen sus propias licencias (ODC-BY, CC-BY-4.0, MIT, Apache-2.0, OpenMDW-1.1) y varios contienen texto generado por otros modelos abiertos; conviene revisar los terminos upstream antes de un uso comercial.
- No se distribuyen pesos cuantizados ni version GGUF, lo que limita el despliegue en entornos de bajos recursos.

## Enlaces

- Hugging Face: https://huggingface.co/Praha-Labs/Loom-MOE-2B-Stage3-PreDecay
- Repositorio de codigo, logs y project log: https://github.com/Pranavharshans/Loom-MOE
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Version final de la serie: Loom-MOE-2B-Stage3 (referenciada en la model card, sin URL directa disponible)
- Checkpoint previo: Loom-MOE-2B-Stage2 (referenciado en la model card, sin URL directa disponible)
