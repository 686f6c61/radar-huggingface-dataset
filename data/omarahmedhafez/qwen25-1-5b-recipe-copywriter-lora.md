# Omarahmedhafez/qwen25-1.5b-recipe-copywriter-lora

## Resumen

El modelo `Omarahmedhafez/qwen25-1.5b-recipe-copywriter-lora` es un adaptador LoRA entrenado sobre `Qwen/Qwen2.5-1.5B-Instruct` para la generación de páginas de recetas estructuradas en JSON con un estilo editorial concreto (HelloFresh). Lo desarrolla el usuario Omarahmedhafez y resuelve un problema muy específico: convertir briefs de producto culinario (SKU) en payloads JSON validables con esquema `GeneratedCopyPayload`, con pasos de preparación, escalado de raciones (2/4/6) y avisos de alérgenos.

Técnicamente es un adaptador PEFT de rango 16 (`r=16`, `lora_alpha=32`, `lora_dropout=0.05`) aplicado sobre las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) del transformer Qwen2.5 de 1.500 millones de parámetros. El entrenamiento es en dos etapas: SFT supervisado (100 ejemplos) seguido de DPO con 80 pares de preferencia, usando TRL y Hugging Face Jobs sobre una GPU NVIDIA A10G en bf16.

Su relevancia es acotada pero clara: demuestra un pipeline completo de post-entrenamiento (SFT + DPO) para una tarea vertical de copywriting culinario con salida JSON estricta, algo útil como referencia para equipos que quieran replicar la receta (nunca mejor dicho) en otros dominios verticales. No es un modelo generalista ni compite con LLMs de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parámetros totales | 1.500 millones (modelo base) + adaptador LoRA de rango 16 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen2.5) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen2.5-1.5B-Instruct |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.500 millones de parámetros. El LoRA se aplica únicamente a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de la atención, con `r=16`, `lora_alpha=32` y `lora_dropout=0.05`. No se modifican las capas MLP ni los embeddings.

El post-entrenamiento consta de dos etapas sobre el dataset `Omarahmedhafez/culinary-recipe-pages-sft-dpo`. La etapa 1 usa `trl.SFTTrainer` con 100 ejemplos curados (`sft_train.jsonl`) para imponer el esquema JSON `GeneratedCopyPayload`, formato de 6 pasos y escalado de raciones. La etapa 2 usa `trl.DPOTrainer` con `beta=0.25` sobre 80 pares de preferencia contrastivos (`dpo_train.jsonl`), incluyendo revisiones editoriales HITL, para alinear la voz de marca, ajustar longitudes SEO para SERP de Google, reforzar la fidelidad de ingredientes (cero alucinación) y afinar los avisos de alérgenos FDA. Todo el entrenamiento se ejecutó en una NVIDIA A10G en bf16 mediante Hugging Face Jobs.

## Capacidades

- Generación de texto estructurado en JSON conforme al esquema `GeneratedCopyPayload`.
- Redacción de páginas de receta estilo HelloFresh con formato de 6 pasos.
- Escalado de cantidades para 2, 4 y 6 raciones.
- Ajuste de longitudes de copy a límites SEO para resultados de búsqueda de Google.
- Generación de avisos de alérgenos con estilo FDA.
- Fidelidad a los ingredientes del brief de entrada (objetivo explícito del DPO).
- Capacidad conversacional heredada del base (pipeline `text-generation`, tag `conversational`).
- No se documenta soporte de tool calling, agentes, visión ni audio en la información disponible.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Generación automatizada de páginas de receta para e-commerce de kits de comida: el adaptador transforma un brief de SKU en un JSON con título, pasos, ingredientes escalados y alérgenos, listo para renderizar en la web del retailer.
- Enriquecimiento de catálogo a escala: dado un listado de SKUs, se generan fichas de receta consistentes en lote, aprovechando la validez de esquema (100% tras SFT, 91,7% tras DPO) para reducir revisiones manuales.
- Pipeline editorial con validación Pydantic: la salida se valida contra el esquema antes de publicar; los casos que fallan se enrutan a revisión humana (HITL), tal como se entrenó en la etapa DPO.
- Copywriting SEO para páginas de receta: el ajuste DPO impone límites de longitud de metadatos y descripciones para mejorar el snippet en Google SERP.
- Generación de avisos de alérgenos en fichas de producto: útil en entornos donde se requiere un formato de declaración de alérgenos consistente con la normativa FDA (mercado estadounidense).
- Base de referencia para post-entrenamiento vertical: sirve como plantilla reproducible (SFT + DPO con TRL) para equipos que quieran adaptar Qwen2.5 a otros dominios con salida JSON estricta.
- Prototipado rápido en local: al ser un adaptador sobre un modelo de 1,5B, se puede servir en una GPU consumer para demos internas de generación de recetas.

## Benchmarks y rendimiento

Evaluación held-out sobre `sft_eval.jsonl` (n=12), según la model card:

| Métrica | Base Qwen2.5-0.5B-Instruct | Tras SFT | Tras SFT + DPO |
|---|---:|---:|---:|
| Cross-entropy de evaluación | 1,5418 | 1,1750 | 1,1629 |
| Perplejidad de evaluación | 4,673 | 3,238 | 3,199 |
| Validez de esquema JSON (%) | 58,3% | 100,0% | 91,7% |
| JSON crudo sin fences (%) | 50,0% | 100,0% | 91,7% |
| Claves y pasos requeridos (%) | 50,0% | 66,7% | 66,7% |
| Cumplimiento de longitud SEO (%) | 0,0% | 83,3% | 58,3% |
| Pase completo de esquema Pydantic (%) | 0,0% | 66,7% | 50,0% |
| Latencia media de generación (ms) | 8012,8 | 9464,2 | 14416,8 |

Señales de alineamiento DPO: pérdida DPO 1,5204, precisión de recompensa 0,95, margen de recompensa (elegido − rechazado) 2,289.

Nota: la columna comparativa de la model card se etiqueta como "Qwen2.5-0.5B-Instruct", no como el base real de 1,5B; conviene tomarla con cautela. El tamaño de evaluación (n=12) es muy reducido.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa muy poco; el coste está en el modelo base Qwen2.5-1.5B-Instruct.
- VRAM estimada para inferencia en fp16/bf16: en torno a 3-4 GB para el base más overhead del adaptador; en cuantización de 4 bits, aproximadamente 1-2 GB.
- Cabe en GPUs consumer: RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090, entre otras.
- GPU de referencia del entrenamiento: NVIDIA A10G (24 GB) en bf16.
- Opciones de despliegue: `transformers` + `peft` (como en el snippet de la model card), y previsiblemente vLLM, TGI o llama.cpp tras fusionar el adaptador con el base y exportar a GGUF (no documentado explícitamente).
- Latencia media observada en evaluación: 8.012,8 ms (base), 9.464,2 ms (SFT) y 14.416,8 ms (SFT + DPO); el DPO incrementa notablemente la latencia, probablemente por respuestas más largas o mayor verbosidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-1.5b-recipe-copywriter-lora | 1,5B + LoRA | no disponible | Adaptador LoRA vertical (recetas JSON) | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | no disponible en esta ficha | LLM generalista base | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | no disponible en esta ficha | LLM generalista base (usado como referencia en la eval) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros adaptadores verticales de recetas en la información proporcionada.

## Limitaciones y advertencias

- Modelo muy especializado: su rendimiento fuera del dominio culinario/JSON será el del base Qwen2.5-1.5B-Instruct, sin ventajas.
- Solo inglés declarado; no se garantiza calidad en castellano u otros idiomas.
- Evaluación con n=12: los porcentajes de validez de esquema y longitud SEO tienen alta varianza y no deben extrapolarse sin una validación mayor.
- El DPO empeoró varias métricas respecto al SFT (validez JSON 100% → 91,7%, cumplimiento SEO 83,3% → 58,3%, pase Pydantic 66,7% → 50,0%) y aumentó la latencia (9.464 → 14.417 ms); conviene validar qué etapa usar en producción.
- La columna comparativa de la model card referencia Qwen2.5-0.5B-Instruct y no el base real de 1,5B, lo que dificulta interpretar la mejora real.
- Riesgo de alucinación de ingredientes mitigado por DPO pero no eliminado; requiere validación contra el brief de entrada.
- El adaptador exige cargar el modelo base Qwen2.5-1.5B-Instruct; no es un modelo autónomo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad editorial ni el cumplimiento normativo de los avisos de alérgenos generados.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- El título de la model card menciona "Qwen2.5-0.5B-Instruct" mientras que el `base_model` real es 1.5B; posible inconsistencia documental a tener en cuenta.

## Enlaces

- Hugging Face: https://huggingface.co/Omarahmedhafez/qwen25-1.5b-recipe-copywriter-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Omarahmedhafez/culinary-recipe-pages-sft-dpo
- Librería PEFT: https://github.com/huggingface/peft
- Librería TRL (SFTTrainer, DPOTrainer): https://github.com/huggingface/trl
- Hugging Face Jobs: https://huggingface.co/docs/huggingface_hub/guides/jobs
