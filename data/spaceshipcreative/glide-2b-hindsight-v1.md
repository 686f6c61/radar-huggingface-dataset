# SpaceshipCreative/GLiDE-2B-hindsight-v1

## Resumen

GLiDE-2B-hindsight-v1 es un ajuste fino mediante LoRA del modelo fastino/GLiDE-2B, desarrollado por SpaceshipCreative, especializado en la carga de trabajo del "System One" de memoria de agentes del sistema Hindsight (endpoint `/v1/systemone`). No es un modelo generativo de propósito general: es un modelo de decisión que clasifica y puntúa operaciones discretas sobre una memoria de agente (refresco de páginas, suficiencia de evidencia, triaje de consolidación y corte adaptativo de recuperación). Su relevancia radica en que aborda cuellos de botella concretos de decisión detectados al desplegar el modelo base en producción.

El modelo parte de la arquitectura híbrida de GLiDE-2B (etiquetada como `qwen3_5`), que combina atención completa bidireccional no causal en 6 capas con Gated DeltaNet recurrente en 18 capas de atención lineal, sobre un backbone de aproximadamente 24 capas. Cuenta con 1.881.825.088 parámetros totales (unos 1,88 mil millones) y un cabezal de lectura fijo de 255 vías que garantiza la invariancia al orden de opciones en llamadas de ranking con muchas alternativas.

El ajuste se distribuye como checkpoint fusionado en bfloat16 listo para usar con `Glide.from_pretrained(...)`, además de un adaptador PEFT LoRA ligero (~34 MB) en la subcarpeta `lora/`. El autor lo marca como superado por versiones posteriores (hindsight-v2 y la familia AMMiE-2B), por lo que este repositorio se conserva principalmente por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (backbone Qwen3.5): 6 capas de atención completa no causal bidireccional + 18 capas de atención lineal Gated DeltaNet recurrente; cabezal de lectura de 255 vías |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | No aplica (no es MoE); 16,8 M parámetros entrenables en el adaptador LoRA (0,89 %) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El repositorio publica pesos en bfloat16; el adaptador LoRA se distribuye en safetensors. No se documentan cuantizaciones GGUF/FP8 para esta versión |
| Idiomas soportados | en, zh, es, fr, de, pt, ja, ko |
| Licencia | fastino-community (licencia "other", enlazada en el repositorio) |
| Formato de pesos | safetensors (checkpoint fusionado bfloat16 + `readout.safetensors` + adaptador PEFT en `lora/adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura no estándar de GLiDE-2B, lo que el autor señala como crítico durante el entrenamiento LoRA. El envoltorio de entrenamiento actúa directamente sobre `glide.model._Network`, manteniendo `attention_mode: noncausal_full_attention` en las capas 3, 7, 11, 15, 19 y 23, y la Gated DeltaNet recurrente en las 18 capas `linear_attn`. El cabezal de lectura de 255 vías (`readout.safetensors`) se mantiene congelado en el token `"("` final con relleno a la izquierda, preservando la invariancia de opción en llamadas de ranking listwise con muchas alternativas.

El ajuste LoRA usa `r=16`, `lora_alpha=32`, `dropout=0.05` y 16,8 M parámetros entrenables (0,89 % del total), aplicados sobre las 12 proyecciones lineales sin fusionar del backbone: `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj` en las 18 capas de atención lineal; `q_proj`, `k_proj`, `v_proj` y `o_proj` en las 6 capas de atención completa; y `gate_proj`, `up_proj`, `down_proj` en las 24 capas MLP. La función de pérdida es compuesta: destilación KL con objetivos suaves sobre ejemplos de repetición general anclados al GLiDE base (`replay_general`) para evitar deriva; KL con suavizado ordinal más MSE sobre el nivel esperado en tareas de puntuación (`sufficient`, `depth`); entropía cruzada con suavizado de etiquetas (0,02) y permutación del orden de opciones en tareas de elección; y un término auxiliar de puerta `0,25 × BCE(1 - P(no), y_keep)` en la tarea `impact`. El objetivo declarado es corregir el sesgo de falsos negativos del modelo base en refresco de páginas (que saltaba 82 de 82 llamadas en un caso de servicio renombrado) y mejorar la precisión en evidencia parcial multi-salto, triaje de consolidación y predicción de cortes de relevancia.

## Capacidades

- Clasificación y decisión sobre operaciones de memoria de agente: refresco de páginas (`impact`), suficiencia de evidencia en tres niveles (`sufficient`: not / partly / fully), triaje de consolidación (`relation`, `touches`, NLI de cambio de hecho) y corte adaptativo de recuperación (`depth`).
- Puntuación ordinal y ranking listwise con invariancia al orden de opciones gracias al cabezal de lectura congelado de 255 vías.
- Entrada multimodal imagen-texto según el pipeline declarado (`image-text-to-text`), heredada del modelo base.
- Capacidades multilingües en inglés, chino, español, francés, alemán, portugués, japonés y coreano.
- Integración con el stack Hindsight: endpoint `/v1/systemone`, recetas de servicio, Dockerfiles y código de entrenamiento en el repositorio del autor.
- Adaptador PEFT LoRA ligero (~34 MB) para ajustes posteriores o despliegue con menor huella de almacenamiento.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso generativo ni modo de pensamiento explícito; el modelo está orientado a decisión, no a generación abierta.

## Casos de uso

- Gestión de memoria de agentes en producción: el modelo actúa como System One de Hindsight para decidir si una nueva memoria justifica refrescar una página existente, resolviendo el sesgo de falsos negativos ante servicios renombrados o dependencias ascendentes que el modelo base no detectaba.
- Triaje de consolidación de recuerdos: clasifica si una nueva entrada contradice, actualiza o resuelve una referencia vaga respecto a memorias previas, adecuado por su entrenamiento específico en NLI de cambio de hecho y relaciones.
- Recuperación adaptativa en pipelines RAG: predice el corte exacto de relevancia sobre listas rankeadas, lo que permite truncar resultados y reducir coste de contexto en sistemas de recuperación multi-salto.
- Evaluación de suficiencia de evidencia: en flujos de pregunta-respuesta con evidencia parcial, clasifica si la evidencia reunida es insuficiente, parcial o completa, útil en pipelines de verificación antes de generar una respuesta.
- Despliegue en estaciones de trabajo con GPU profesional: el autor lo validó en una NVIDIA RTX PRO 6000 Blackwell junto a otros modelos pequeños (Inkling-2-Mini, Harrier-0.6B, Jina Reranker v3.5), lo que indica que cabe en un único acelerador de gama profesional.
- Servicio de decisión de baja latencia: al ser un modelo de ~1,88 mil millones de parámetros con checkpoint fusionado bfloat16, es adecuado para llamadas síncronas dentro de bucles de agente donde la latencia de decisión es crítica.
- Reproducción de experimentos: el repositorio conserva el adaptador LoRA y el historial de evaluación completo (`eval_history.json`), útil para investigadores que quieran replicar o extender el ajuste sobre GLiDE-2B.

## Benchmarks y rendimiento

La información disponible incluye métricas de evaluación del autor sobre las tareas de Hindsight, pero no una tabla completa de benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos citados en la model card son:

| Metrica | Valor reportado |
|---|---|
| Decision Index 0.3 (GLiDE-2B base) | 60,65 |
| Decision Index 0.3 (hs-decide-1-flash, referencia) | 42,6 |
| Refresco de páginas (`refresh_pages`, base) | 75,0 % |
| Precisión en evidencia parcial multi-salto (base) | ~60 % medio |
| Triaje de consolidación (base) | ~79–80 % |
| Corte adaptativo de recuperación (`depth`, base) | 65,1 % |
| Techo en Reflect benchmark SQuAD 2.0 y HotpotQA (base) | 67,8 % |

No se han publicado en la información disponible los resultados finales del ajuste v1 sobre estas mismas métricas; la model card remite a la versión v2 para las cifras actualizadas (99,5 % en revisiones de Wikipedia, 99,5 % en hechos nuevos detectados, 98,9 % en refrescos omitidos, 96,2 % de media en Hindsight de 7 columnas y 91,8–92,8 de media global en 8 columnas con calibración `T=0.95`).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint fusionado en bfloat16 ocupa 3,9 GB en disco; en memoria, los ~1,88 mil millones de parámetros en bf16 requieren en torno a 3,8 GB solo para pesos, más overhead de activaciones y del cabezal de lectura.
- GPU recomendadas: el autor lo desplegó en una NVIDIA RTX PRO 6000 Blackwell; por tamaño, cabe holgadamente en A100, H100, L40S y GPUs consumer de gama alta con 8 GB o más de VRAM.
- Cabe en GPU consumer: sí, en tarjetas con al menos 8 GB de VRAM en bf16; con cuantización a 8 o 4 bits (no publicada para esta versión) cabría en GPUs de 4–6 GB.
- Opciones de despliegue: `Glide.from_pretrained(...)` con la librería `glide/` incluida, el stack Docker de Hindsight y el adaptador PEFT para despliegues con `transformers` + `peft`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en esta versión.
- Latencia y throughput: no disponibles para v1. La familia sucesora AMMiE-2B reporta hasta 147,1 K tok/s y 3,62 ms con su motor Triton/CUDA propio, pero esos datos no son aplicables a este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiDE-2B-hindsight-v1 | ~1,88 B | No disponible | Decisión sobre memoria de agente (fine-tune LoRA) | fastino-community | Hugging Face (este repo) |
| fastino/GLiDE-2B (base) | ~1,88 B | No disponible | Modelo de decisión general | fastino-community | Hugging Face |
| GLiDE-2B-hindsight-v2 | ~1,88 B | No disponible | Decisión sobre memoria de agente, métricas mejoradas | fastino-community | Hugging Face |
| AMMiE-2B | ~2 B (familia) | No disponible | Decisión para memoria de agente con motor de inferencia propio | No disponible | Hugging Face (BF16, FP8, NVFP4-QAD) |

La comparación con modelos de propósito general de tamaño similar no es directa, ya que GLiDE-2B y sus variantes están diseñados para clasificación y decisión estructurada, no para generación abierta. El propio autor sitúa el modelo base por delante de `hs-decide-1-flash` en Decision Index 0.3 (60,65 frente a 42,6).

## Limitaciones y advertencias

- Modelo superado: el autor declara explícitamente que esta versión queda reemplazada por hindsight-v2 y por la familia AMMiE-2B; se conserva por reproducibilidad, no como opción recomendada para nuevos despliegues.
- Especialización estrecha: está entrenado para las operaciones concretas de Hindsight (`impact`, `sufficient`, `relation`/`touches`, `depth`); su uso fuera de ese dominio no está validado y el rendimiento en decisiones generales depende del anclaje al modelo base, no de entrenamiento específico.
- Riesgo de deriva y olvido catastrófico: aunque el autor usa repetición anclada al GLiDE base para minimizar la deriva, un ajuste LoRA sobre un subconjunto estrecho de tareas puede degradar comportamientos fuera de distribución.
- Licencia restrictiva: la licencia `fastino-community` es de tipo "other" y puede imponer condiciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- Sesgos conocidos: el autor documenta un sesgo de falsos negativos del modelo base hacia la respuesta "no" en refresco de páginas ante renombrados y dependencias; aunque el ajuste lo mitiga, no se reportan métricas finales de v1 que confirmen la corrección completa.
- Alucinación: al ser un modelo de clasificación y puntuación, el riesgo se manifiesta como decisiones erróneas (falsos positivos o negativos) más que como texto inventado; no obstante, no se documentan tasas de error calibradas para v1.
- Contexto e idioma: la longitud de contexto no está disponible y las capacidades multilingües se heredan del modelo base sin evaluación específica en las tareas de Hindsight para idiomas distintos del inglés.
- Dependencia de infraestructura: el despliegue óptimo asume el stack Hindsight y sus utilidades; fuera de él, la integración requiere trabajo adicional.
- Datos de benchmarks incompletos: no se publican resultados finales de v1 en la información disponible, solo métricas del modelo base y de la versión v2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SpaceshipCreative/GLiDE-2B-hindsight-v1
- Modelo base: https://huggingface.co/fastino/GLiDE-2B
- Versión sucesora v2: https://huggingface.co/SpaceshipCreative/GLiDE-2B-hindsight-v2
- Familia AMMiE-2B (BF16): https://huggingface.co/SpaceshipCreative/AMMiE-2B
- AMMiE-2B FP8: https://huggingface.co/SpaceshipCreative/AMMiE-2B-FP8
- AMMiE-2B NVFP4-QAD: https://huggingface.co/SpaceshipCreative/AMMiE-2B-NVFP4-QAD
- Motor de inferencia AMMiE-2B: https://github.com/SpaceshipCreative/AMMiE-2B-Inference-Engine
- Repositorio de recetas, Dockerfiles, benchmarks y entrenamiento: https://github.com/SpaceshipCreative/hindsight-models
- Modelo de embedding complementario (harrier): https://huggingface.co/SpaceshipCreative/harrier-oss-v1-0.6b-hindsight-v1
- Modelo de embedding Spaceship-Embed: https://huggingface.co/SpaceshipCreative/Spaceship-Embed
- Modelo de reranking Vetti-Rerank-1.5B: https://huggingface.co/SpaceshipCreative/Vetti-Rerank-1.5B
- Hindsight (sitio): https://hindsight.ai
- Hindsight (repositorio): https://github.com/hindsightai/hindsight
- Honcho (repositorio): https://github.com/plastic-labs/honcho
- Honcho (sitio): https://honcho.dev
- Benchmarks de Hindsight: https://benchmarks.hindsight.ai/models
- Licencia: https://huggingface.co/SpaceshipCreative/GLiDE-2B-hindsight-v1/blob/main/LICENSE
- Paper de referencia: arXiv:2611.26509
