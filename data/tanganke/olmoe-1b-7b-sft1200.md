# tanganke/olmoe-1b-7b-sft1200

## Resumen

`tanganke/olmoe-1b-7b-sft1200` es un repositorio de tres checkpoints especializados obtenidos mediante fine-tuning supervisado (SFT) de parámetro completo sobre el modelo base `allenai/OLMoE-1B-7B-0924`, un transformer de mezcla de expertos (MoE) con 16 capas, 64 expertos y enrutamiento Top-8. Lo publica el usuario tanganke con el objetivo de facilitar investigación reproducible sobre fusión de modelos MoE, en particular la técnica Elastic-MoE.

Cada subcarpeta (`math`, `code`, `if`) contiene un especialista entrenado de forma independiente durante 1200 pasos con el mismo seed y la misma configuración, partiendo del checkpoint preentrenado original. Esto permite estudiar el desplazamiento de pesos entre expertos, routers y capas de atención, y validar metodologías de merging de expertos sin confundir el efecto con diferencias de base.

El interés actual radica en que proporciona artefactos controlados y trazables (mismo base, mismo número de pasos, mismos hiperparámetros) para experimentos de elasticidad y mezcla de expertos en arquitecturas MoE abiertas, junto con métricas de dominio (GSM8K, MBPP, IFEval) y NLL en conjuntos reservados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (OLMoE): 16 capas, 64 expertos, Top-8 |
| Parametros totales | 7B (según nomenclatura del base OLMoE-1B-7B) |
| Parametros activos | 1B (según nomenclatura del base OLMoE-1B-7B) |
| Longitud de contexto | 1024 tokens en entrenamiento (contexto nativo del base no indicado en la información) |
| Tipos de cuantizacion | no disponible (pesos exportados en bfloat16; compatible con cuantización posterior en vLLM/SGLang según la model card) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (por experto, estándar HuggingFace), bfloat16 |

## Arquitectura y entrenamiento

Los tres especialistas parten del checkpoint `allenai/OLMoE-1B-7B-0924` (revisión `6d84c48581ece794365f2b8e9cfb043c68ade9c5`), una arquitectura MoE de 16 capas con 64 expertos y selección Top-8 por token. El fine-tuning es de parámetro completo con FSDP2 (`full_shard auto_wrap` sobre `OlmoeDecoderLayer`, `world_size=2`, checkpointing de activaciones), precisión mixta BF16 con pesos maestros en FP32, optimizador `adamw_torch_fused` con `weight_decay=0.0`, scheduler `constant_with_warmup` con `lr=3e-5` y 30 pasos de warmup, batch global de 64 y `max_steps=1200` con `seed=0`. La pérdida es cross-entropy solo sobre la completion (tokens de prompt enmascarados con -100, EOS añadido) y se mantiene activa la pérdida auxiliar de balanceo del router (`router_aux_loss_coef=0.01`).

Los datos se dividen por dominio: `math` usa `hkust-nlp/dart-math-hard` sin filtrar (78.804 filas de pool); `code` usa los seis primeros shards de `nvidia/OpenCodeInstruct` con filtro `average_test_score >= 0.5` (78.841 filas); `if` usa siete subconjuntos de chat/instrucciones de `allenai/tulu-3-sft-mixture` (65.699 filas). En cada caso se reservan las primeras 512 filas como evaluación y el entrenamiento usa el resto, con 1200 pasos equivalentes a unos 76.800 ejemplos (≤1,17 épocas). Los pesos exportados se reconstruyen como `(W_base.float() + delta.float()).to(bfloat16)` en safetensors por experto, compatibles con `transformers` 4.x/5.x, vLLM y SGLang.

## Capacidades

- Generación de texto autoregresiva en tres dominios especializados: razonamiento matemático (`math`), generación de código (`code`) e instrucciones/chat (`if`).
- Razonamiento matemático: el especialista `math` eleva GSM8K del 5,08% del base al 37,83%.
- Generación de código: el especialista `code` mejora MBPP pass@1 del 18,40% al 21,20%.
- Seguimiento de instrucciones: el especialista `if` sube IFEval Prompt-Strict del 15,34% al 44,55% y Inst-Strict del 24,70% al 57,31%.
- Enrutamiento MoE con 64 expertos y Top-8, con logits de router exportables para análisis de carga.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en fusión de modelos MoE: usar los tres checkpoints para medir desplazamientos de pesos (ΔL2 en expertos, router y atención) y reproducir experimentos de Elastic-MoE con base e hiperparámetros idénticos.
- Evaluación de especialización por dominio: comparar NLL en conjuntos reservados (math, code, IF) para cuantificar cuánto se degrada cada dominio al especializar en otro.
- Estudio de catastrophic forgetting en MoE: analizar cómo el SFT de 1200 pasos afecta a capacidades fuera de dominio (por ejemplo, caída de MBPP en el especialista `math` del 18,40% al 9,60%).
- Benchmarking interno de pipelines de entrenamiento FSDP2: usar la receta documentada (lr 3e-5, batch 64, 1200 pasos, seed 0) como referencia reproducible.
- Experimentos de merging selectivo de expertos: combinar expertos de `math`, `code` e `if` y medir el efecto en GSM8K, MBPP e IFEval con los mismos conjuntos de evaluación.
- Análisis de balanceo del router: exportar `output_router_logits` y estudiar la distribución de carga tras el fine-tuning por dominio.
- Validación de despliegue en servidores de inferencia: verificar compatibilidad de los safetensors por experto con vLLM y SGLang en entornos BF16.

## Benchmarks y rendimiento

| Checkpoint | Experts ΔL2 | Router ΔL2 | Attn ΔL2 | GSM8K (1319) | MBPP pass@1 (500) | IFEval Prompt-Strict (541) | IFEval Inst-Strict |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base `allenai/OLMoE-1B-7B-0924` | — | — | — | 5,08% | 18,40% | 15,34% | 24,70% |
| `math` | 70,96 | 1,916 | 13,44 | 37,83% | 9,60% | 15,16% | 24,70% |
| `code` | 63,16 | 1,517 | 12,22 | 3,26% | 21,20% | 16,08% | 26,74% |
| `if` | 79,26 | 1,426 | 14,87 | 11,52% | 10,00% | 44,55% | 57,31% |

NLL en conjuntos reservados (128 ejemplos por dominio, `seq_len=512`, pérdida solo en completion):

| Checkpoint | Math NLL | Code NLL | IF NLL |
|---|---:|---:|---:|
| Base | 0,8716 | 0,4362 | 1,5741 |
| `math` | 0,5445 | 0,5548 | 1,7188 |
| `code` | 1,1572 | 0,1276 | 1,8338 |
| `if` | 1,0631 | 0,4858 | 1,4028 |

## Requisitos de hardware

- VRAM estimada: ~14 GB en bfloat16 para los pesos completos (tamaño de repo 13,8 GB para los tres especialistas, aproximadamente 4,6 GB por checkpoint); en FP8/INT8 se reduciría a la mitad y en 4 bits a un cuarto, aunque la model card no especifica cuantizaciones soportadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 sin cuantizar con margen para el KV cache de 1024 tokens.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) e incluso en GPUs de 16 GB con cuantización, siempre que se use un backend compatible con MoE OLMoE.
- Opciones de despliegue: `transformers` 4.x y 5.x (con `device_map="auto"`), vLLM y SGLang según la model card.
- Latencia y throughput: no disponibles; el entrenamiento usó FSDP2 con `world_size=2` y batch global 64, sin métricas de inferencia publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `tanganke/olmoe-1b-7b-sft1200` | 7B totales / 1B activos (MoE, 64 expertos, Top-8) | 1024 en entrenamiento | no disponible | Hugging Face, safetensors, vLLM/SGLang/transformers |
| `allenai/OLMoE-1B-7B-0924` (base) | 7B totales / 1B activos (MoE, 64 expertos, Top-8) | no indicado | no disponible | Hugging Face |
| OLMoE-1B-7B SFT completos alternativos | no disponible | no disponible | no disponible | no disponible |

El único comparable directo documentado en la información disponible es el modelo base, cuyos resultados se incluyen en las tablas de benchmarks (GSM8K 5,08%, MBPP pass@1 18,40%, IFEval Prompt-Strict 15,34%). No se dispone de datos sobre otros checkpoints SFT o merges de OLMoE para comparar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de OLMoE y de datasets públicos (dart-math-hard, OpenCodeInstruct, tulu-3-sft-mixture) heredará los sesgos de esas fuentes.
- Riesgo de alucinación: no evaluado; los modelos se entrenaron solo 1200 pasos con pérdida únicamente en completion y sin RLHF/DPO documentado.
- Degradación fuera de dominio marcada: el especialista `math` cae de 18,40% a 9,60% en MBPP; `code` cae de 5,08% a 3,26% en GSM8K; `if` cae en GSM8K al 11,52% y en MBPP al 10,00%.
- Ventana de contexto limitada: 1024 tokens en entrenamiento, lo que restringe casos de uso con prompts o conversaciones largas.
- Licencia no disponible en el repositorio: verificar la licencia del base `allenai/OLMoE-1B-7B-0924` antes de cualquier uso comercial.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad; el pipeline y los idiomas están sin declarar.
- Orientado a investigación: los checkpoints están pensados para reproducibilidad de merging (Elastic-MoE) y no se presentan como modelos listos para producción.

## Enlaces

- Hugging Face: https://huggingface.co/tanganke/olmoe-1b-7b-sft1200
- Modelo base: https://huggingface.co/allenai/OLMoE-1B-7B-0924
- Repositorio de entrenamiento (Elastic-MoE): https://code.tanganke.com/tanganke/elastic-moe-merge
- Dataset math: https://huggingface.co/datasets/hkust-nlp/dart-math-hard
- Dataset code: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset IF: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
