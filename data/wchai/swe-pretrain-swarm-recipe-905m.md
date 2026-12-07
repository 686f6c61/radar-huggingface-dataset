# wchai/swe-pretrain-swarm-recipe-905m

## Resumen

`wchai/swe-pretrain-swarm-recipe-905m` es un checkpoint de 905,4 millones de parámetros no de embedding (1.039,6M totales) perteneciente a la escalera de modelos "swarm recipe" del proyecto SWE-PreTrain, orientado al entrenamiento previo de agentes de codificación para ingeniería de software. Lo desarrolla el autor independiente `wchai` y se publica bajo licencia MIT, con pesos en formato PyTorch (`model.pt` en float32) y un tokenizador propio de 32.768 tokens.

El modelo emplea una arquitectura causal "Inkling 2 Mini" de una sola pasada (`loop_num_passes = 1`), con atención híbrida deslizante/completa en proporción 5:1, convoluciones cortas causales de 4 taps, Block Attention Residuals y MLPs SwiGLU con softcap. Todo el entrenamiento se hizo desde cero sobre una única época del mix SWE-PreTrain (59.971 pasos, 62.884.151.296 tokens), con una ventana de contexto de 32.768 tokens.

Su relevancia reside en que forma parte de una familia escalonada (desde 22,8M hasta 905,4M de parámetros no de embedding) que documenta métricas específicas para tareas de agente de código, como AgenticBPB (bits por byte en argumentos JSON de llamadas a herramientas) y SWE-bench Verified. Es un modelo de investigación sobre entrenamiento previo especializado en flujos de agente, no un asistente conversacional generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling 2 Mini causal de una pasada (atención híbrida deslizante/completa 5:1, convoluciones cortas de 4 taps, Block Attention Residuals) |
| Parametros totales | 1.039.571.457 (1.039,6M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible (solo se publica `model.pt` en float32; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` en float32 (`model.pt`, cargable con `torch.load(..., weights_only=True)`); existe una variante en `safetensors` para `transformers` en `wchai/swe-pretrain-swarm-recipe-905m-hf` |

## Arquitectura y entrenamiento

El modelo es un transformer causal con 18 capas, dimensión oculta 2.048 y MLP intermedio de 5.696. La atención usa 16 cabezas de consulta y 4 cabezas KV con dimensión de cabeza 128, combinando atención deslizante y completa en proporción 5:1 con ventana y `rel_extent` de 1.024, attention sinks por cabeza, proyecciones de retardo relativo y Q/K/rel con recorte L2. Incorpora convoluciones cortas causales de 4 taps (`static_sconv` y `dynamic_sconv`), un SmearGate aislado por `<eos>`, Block Attention Residuals con `block_size = 3`, SublayerScale(2,0; 0,5), MLPs SwiGLU con softcap (`gate_cap = 4.0`, `up_cap = 25.0`) y embeddings DualSurface plegados.

El tokenizador es propio: `CopyTikTok`, un BPE a nivel de byte con vocabulario de 32.768 y esquema `SystemBodyMacro`, descrito como sin pérdida. El entrenamiento consistió en una única época sobre el mix SWE-PreTrain, con 59.971 pasos y 62.884.151.296 tokens procesados. La model card no documenta fases de RLHF, DPO ni ajuste por preferencias; se trata de un checkpoint de entrenamiento previo. La inferencia puede acelerarse con kernels FlashAttention-3 de Hopper o kernels Triton en GPUs CUDA Linux compatibles, y también funciona en PyTorch puro sobre CPU.

## Capacidades

- Generación de texto causal en inglés con ventana de 32.768 tokens.
- Entrenamiento previo especializado en flujos de agente de codificación: inspección de repositorios, resolución de issues y ejecución de tests.
- Emisión de llamadas a herramientas en formato JSON estructurado (spans `<tool_call>...</tool_call>`), evaluadas mediante la métrica AgenticBPB.
- Soporte de razonamiento multi-paso con bloques de pensamiento delimitados por etiquetas think.
- Manejo de conversaciones multi-turno con roles system, user, assistant y respuestas de herramientas, usando tokens especiales como `<|start_header_id|>`, `<|end_header_id|>` y `<|eot_id|>`.
- Capacidad de agentes con contexto de sesión completo (system, user, thinking, tool calls y tool responses).
- No se documentan capacidades de visión, audio ni multimodalidad.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Investigación en entrenamiento previo para agentes de código: sirve como escalón intermedio de la escalera swarm recipe para estudiar cómo escala el rendimiento en tareas de agente (AgenticBPB y SWE-bench Verified) con el tamaño del modelo.
- Resolución automatizada de issues en repositorios: el modelo puede recibir el contexto de un fallo y generar una secuencia de inspección, llamadas a herramientas y parches, aprovechando su ventana de 32.768 tokens para incluir archivos y trazas relevantes.
- Generación de llamadas a herramientas estructuradas: su entrenamiento específico en JSON de argumentos de tool calls lo hace adecuado para prototipos de pipelines donde el modelo debe emitir invocaciones de funciones con formato estricto.
- Evaluación comparativa de arquitecturas: al compartir receta y tokenizador con los modelos de 22,8M, 102,6M y 341,1M, permite experimentos controlados sobre el efecto del tamaño en tareas agénticas.
- Base para ajuste fino supervisado en dominios de ingeniería de software concretos: al ser un checkpoint de preentrenamiento con licencia MIT, puede adaptarse a flujos internos de revisión de código o generación de tests.
- Reproducción de resultados de la escalera: la model card incluye comandos para puntuar el modelo sobre el split público de desarrollo de SWE-PreTrain (`python -m swe_pretrain.models score`), útil para validar infraestructura de evaluación.
- Docencia y experimentación con arquitecturas híbridas de atención: su combinación de atención deslizante/completa, convoluciones cortas y Block Attention Residuals lo convierte en un caso de estudio reproducible en PyTorch puro.

## Benchmarks y rendimiento

Resultados publicados en la model card para la escalera swarm recipe. AgenticBPB (`bpb_tool_args`, menor es mejor) mide bits por byte UTF-8 en argumentos JSON de llamadas a herramientas sobre el split público de desarrollo de 495 sesiones. SWE-bench Verified pass@1 se mide a temperatura 0,7 sobre el arnés offline alineado (subconjunto de solubilidad `subset91` y las 484 tareas Verified evaluables offline).

| Modelo | No embedding | Total | Dev AgenticBPB | SWE-bench Verified subset91 | SWE-bench Verified (484 tareas) |
|---|---:|---:|---|---|---|
| `swe-pretrain-swarm-recipe-22.8m` | 22,8M | 56,3M | 0,13159 | 3,30% (3/91, K=1); 1,32% pass@1 / 6,59% pass@5 (K=5) | no evaluado |
| `swe-pretrain-swarm-recipe-103m` | 102,6M | 152,9M | 0,10609 | 8,79% (8/91, K=1); 7,91% pass@1 / 25,27% pass@5 (K=5) | no evaluado |
| `swe-pretrain-swarm-recipe-341m` | 341,1M | 408,2M | 0,08638 | 25,27% (23/91) | 5,58% (27/484) |
| `swe-pretrain-swarm-recipe-905m` | 905,4M | 1.039,6M | 0,07955 | 37,36% (34/91) | 8,88% (43/484) |

Desglose del split de desarrollo (495 sesiones) para el modelo de 905M:

| Métrica | Valor | Descripción |
|---|---:|---|
| `bpb_tool_args` (AgenticBPB) | 0,07955 | Bits por byte UTF-8 en argumentos JSON de tool calls |
| `bpb_tool_call` | 0,07266 | Spans completos de tool call |
| `bpb` | 0,08324 | Todos los tokens de salida del asistente excluyendo el bloque think inicial |
| `bpb_reply` | 0,16022 | Texto de respuesta sin tool call y token de cierre |
| `bpb_all` | 0,20791 | Todos los tokens de sesión (system, user, thinking, tool calls, respuestas de herramientas) |

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 4,2 GB solo para pesos (el repositorio ocupa 4,2 GB), más overhead de activaciones y caché KV; con 32.768 tokens de contexto la caché KV añade varios GB según lote y precisión.
- GPU recomendadas: A100 o H100 para evaluación a escala con kernels FlashAttention-3 de Hopper; GPUs consumer de gama alta (RTX 4090 con 24 GB) deberían acomodar el modelo en float32 con contexto moderado, aunque no se documentan cifras oficiales.
- Cabe en GPU consumer: sí, en tarjetas con al menos 8-12 GB para contexto corto en float32; no se publican variantes cuantizadas que reduzcan el requisito.
- Opciones de despliegue: paquete `swe_pretrain` (PyTorch puro, CPU o GPU, con `use_fast_kernels=False` o `SWE_PRETRAIN_NO_FAST_KERNELS=1` para desactivar kernels rápidos), kernels Triton/FlashAttention-3 en CUDA Linux, y la variante `transformers` en `wchai/swe-pretrain-swarm-recipe-905m-hf` con `trust_remote_code=True`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | No embedding | Contexto | SWE-bench Verified subset91 | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| `wchai/swe-pretrain-swarm-recipe-905m` | 905,4M | 32.768 | 37,36% (34/91) | MIT | Hugging Face (PyTorch y transformers) |
| `wchai/swe-pretrain-swarm-recipe-341m` | 341,1M | 32.768 | 25,27% (23/91) | MIT | Hugging Face |
| `wchai/swe-pretrain-swarm-recipe-103m` | 102,6M | 32.768 | 8,79% (8/91) | MIT | Hugging Face |
| `wchai/swe-pretrain-swarm-recipe-22.8m` | 22,8M | 32.768 | 3,30% (3/91) | MIT | Hugging Face |

No se dispone en la información proporcionada de comparaciones con modelos de otros autores de tamaño o tarea equivalente.

## Limitaciones y advertencias

- Es un checkpoint de entrenamiento previo, no un modelo ajustado por instrucciones ni por preferencias; su comportamiento conversacional puede ser limitado sin ajuste posterior.
- Solo soporta inglés según la model card; el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación inherente a modelos de lenguaje de este tamaño; en tareas de código puede generar parches o llamadas a herramientas sintácticamente válidas pero semánticamente incorrectas.
- Los resultados de SWE-bench Verified son bajos en términos absolutos (8,88% en las 484 tareas), por lo que no es adecuado como agente autónomo de producción sin supervisión.
- No se publican datos sobre sesgos; al entrenarse sobre un mix específico de ingeniería de software, puede reflejar sesgos de ese corpus.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la procedencia del mix de entrenamiento para usos sensibles.
- Requiere el paquete `swe_pretrain` o `trust_remote_code=True` para la variante transformers, lo que implica ejecutar código del autor.
- No hay variantes cuantizadas oficiales, lo que limita el despliegue en hardware modesto.
- El tokenizador es personalizado (`CopyTikTok`), lo que puede complicar la integración con herramientas estándar del ecosistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wchai/swe-pretrain-swarm-recipe-905m
- Variante en formato transformers: https://huggingface.co/wchai/swe-pretrain-swarm-recipe-905m-hf
- Repositorio del proyecto SWE-PreTrain: https://github.com/wenhaochai/swe-pretrain
- Modelos de la escalera: https://huggingface.co/wchai/swe-pretrain-swarm-recipe-22.8m, https://huggingface.co/wchai/swe-pretrain-swarm-recipe-103m, https://huggingface.co/wchai/swe-pretrain-swarm-recipe-341m
- Paper, blog o demo: no disponibles en la información proporcionada.
