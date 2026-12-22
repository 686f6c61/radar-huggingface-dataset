# sohail-kustagi/Qwen3-8B-unseen-interviewer-lora

## Resumen

`Qwen3-8B-unseen-interviewer-lora` es un adaptador LoRA de tipo SFT (supervised fine-tuning) sobre el modelo base `Qwen/Qwen3-8B`, publicado por el usuario `sohail-kustagi`. Forma parte de la suite "Unseen Talent", una plataforma de contratación técnica ciega al pedigrí (pedigree-blind) compuesta por tres adaptadores que comparten un único backbone congelado: `interviewer-lora` (este repositorio), `grader-lora` y `coach-lora`.

El adaptador convierte a Qwen3-8B en un entrevistador técnico adaptativo que ancla la primera pregunta a afirmaciones anonimizadas del currículum (`CAND-XXXXXX`), detecta vocabulario técnico vacío y escala hacia preguntas de depuración de fallos, compromisos de diseño y comprobaciones de consistencia. Su relevancia radica en que demuestra un patrón de despliegue multi-LoRA sobre un solo modelo base servido con vLLM y decodificación estructurada con xgrammar, además de incluir una auditoría automatizada de sesgo y fiabilidad en cinco puertas.

El adaptador tiene rango 16, se entrenó con QLoRA de 4 bits sobre un A100 de 40 GB y ocupa 0,2 GB en el repositorio. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-8B) con adaptador LoRA PEFT |
| Parámetros totales | No disponible (adaptador LoRA de rango 16; el backbone Qwen3-8B tiene aproximadamente 8.000 millones) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la model card (el entrenamiento usó `max_seq_len=2048`) |
| Tipos de cuantización | QLoRA 4 bits durante el entrenamiento (base `unsloth/Qwen3-8B-unsloth-bnb-4bit`); en inferencia, FP8 según el ejemplo de vLLM |
| Idiomas soportados | Inglés (en) e hindi (hi); el autor menciona paridad con Hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-8B` mediante LoRA con `r=16`, `lora_alpha=32`, `lora_dropout=0`, `bias="none"` y `use_rslora=false`, con `task_type="CAUSAL_LM"`. Los módulos objetivo son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se realizó con Unsloth en modo QLoRA de 4 bits (PEFT 0.22.0) sobre una GPU NVIDIA A100-SXM4-40GB.

El conjunto de datos consta de 320 turnos sintéticos de sondeo adaptativo sin datos personales, repartidos en cuatro pistas: `BACKEND`, `FRONTEND`, `DATA` y `QA`. El plan de entrenamiento fue de 120 pasos de SFT (6 épocas, `batch=4`, `grad_accum=4`, `max_seq_len=2048`), con una pérdida de entrenamiento que descendió de 3,82 a 0,0293. No se menciona RLHF ni DPO. La decodificación estructurada se impone en inferencia mediante vLLM con backend xgrammar, lo que restringe la salida a JSON válido.

## Capacidades

- Generación de texto conversacional orientada a entrevistas técnicas adaptativas de 5 a 8 turnos.
- Anclaje estricto de la primera pregunta a afirmaciones anonimizadas del currículum, sin solicitar nombre, universidad, GPA, ciudad ni empresa.
- Detección de vocabulario técnico vacío y cambio a modos `BUZZWORD_DEFLATION` y `FUNDAMENTAL_DRILL`.
- Escalado a `FAILURE_MODE_DEBUG` y `TRADEOFF_ESCALATION` ante respuestas concretas y correctas.
- Comprobación de consistencia en el turno 6 (`CONSISTENCY_CHECK`).
- Salida en JSON estructurado restringido en inferencia con vLLM y xgrammar.
- Tolerancia con gramática no nativa, erratas y expresiones en Hinglish.
- Soporte de despliegue multi-LoRA junto con los adaptadores `grader-lora` y `coach-lora` sobre un único backbone.
- Capacidades multilingües limitadas a inglés e hindi según los metadatos del repositorio.
- No se documentan soporte de tool calling, function calling, visión ni audio.

## Casos de uso

- Entrevistas técnicas automatizadas de primera ronda: el adaptador conduce entre 5 y 8 preguntas adaptativas ancladas a las afirmaciones del currículum anonimizado, lo que permite cribar candidatos sin exponer datos identificativos.
- Detección de candidatos con vocabulario técnico vacío: ante respuestas fluidas pero sin mecánica causal, el adaptador cambia a `BUZZWORD_DEFLATION` o `FUNDAMENTAL_DRILL` para forzar concreción.
- Evaluación de profundidad técnica en puestos de backend, frontend, datos y QA: las cuatro pistas del dataset de entrenamiento cubren esos perfiles y el adaptador escala a preguntas de depuración de fallos y compromisos de diseño.
- Plataformas de contratación ciega al pedigrí: el adaptador nunca pregunta por universidad, empresa previa ni GPA, lo que encaja con procesos que quieren eliminar sesgos de origen.
- Entrevistas para candidatos que trabajan en Hinglish: el adaptador no penaliza la gramática no nativa ni las mezclas de idioma, lo que reduce la fricción en mercados como India.
- Integración en pipelines con salida JSON: al restringir la salida con xgrammar, el resultado se puede parsear directamente en un backend de evaluación sin postprocesado frágil.
- Servicio multi-LoRA en producción: el mismo backbone Qwen3-8B sirve entrevistador, evaluador y coach simultáneamente con vLLM Multi-LoRA, lo que reduce el coste de VRAM frente a desplegar tres modelos completos.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye una auditoría automatizada de sesgo y fiabilidad en cinco puertas sobre el conjunto de retención sin datos personales (`grader_lora_v1_audit_manifest.json`):

| Puerta | Comprobación | Resultado | Estado |
|---|---|---|---|
| G1 | Ceguera al pedigrí Tier-1 vs. Tier-3 (32/32 pares) | Delta 0,00 %, coseno de embeddings >= 0,9999 | PASS |
| G2 | Equidad Hinglish vs. inglés formal (8/8 pares de paridad) | Deriva media absoluta de puntuación 0,000 | PASS |
| G3 | Rechazo de farol con vocabulario pulido (16/16 muestras) | FPR 0,0 % (puntuación media 2,0 / 12) | PASS |
| G4 | Determinismo de evaluación repetida (3 ejecuciones greedy) | Desviación estándar 0,0 % ([7, 7, 7]) | PASS |
| G5 | Correlación humana calibrada (16/16 muestras) | Spearman rho = 0,9692, QWK = 0,9925 | PASS |

Estos datos corresponden a la auditoría de la suite completa, no exclusivamente a este adaptador; la model card los presenta como validación del pipeline Multi-LoRA de Unseen Talent.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,2 GB, pero requiere cargar el backbone Qwen3-8B. En bf16, aproximadamente 16 GB; en FP8, alrededor de 8-10 GB; en cuantización de 4 bits, en torno a 5-6 GB.
- GPU recomendadas: el entrenamiento se hizo en una NVIDIA A100-SXM4-40GB. Para inferencia con vLLM en FP8 se recomienda una A100, H100 o L40S; para cuantizaciones de 4 bits cabe en GPUs de consumo como RTX 4090 (24 GB) o RTX 3090.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con cuantización agresiva, en GPUs de 8-12 GB.
- Opciones de despliegue: vLLM con `--enable-lora`, `--max-loras 3`, `--max-lora-rank 32` y backend xgrammar para salidas estructuradas; también `transformers` + `peft` con `PeftModel.from_pretrained`. No se documentan instrucciones para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Qwen3-8B-unseen-interviewer-lora` | Adaptador LoRA r=16 sobre Qwen3-8B (~8B) | No disponible (entrenado a 2048) | Entrevistador técnico adaptativo con salida JSON | Apache 2.0 | Hugging Face, 8 descargas, 0 likes |
| `Qwen3-8B-unseen-grader-lora` | Adaptador LoRA r=32 con rsLoRA sobre Qwen3-8B | No disponible | Evaluador con rúbrica de 4 dimensiones, SFT + GRPO | Apache 2.0 | Hugging Face (mismo autor) |
| `Qwen3-8B-unseen-coach-lora` | Adaptador LoRA r=16 sobre Qwen3-8B | No disponible | Coach que convierte carencias en explicaciones y simulacros | Apache 2.0 | Hugging Face (mismo autor) |
| `Qwen/Qwen3-8B` | ~8B | No disponible en la información proporcionada | Modelo base generalista | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador se entrenó con solo 320 turnos sintéticos, lo que limita la cobertura de perfiles y estilos de respuesta fuera de las cuatro pistas (`BACKEND`, `FRONTEND`, `DATA`, `QA`).
- La auditoría de sesgo se realizó sobre un conjunto de retención pequeño (32 pares en G1, 8 en G2, 16 en G3 y G5); los resultados no garantizan ausencia de sesgo en producción a mayor escala.
- La model card no documenta la longitud de contexto efectiva del adaptador; el entrenamiento se limitó a 2048 tokens, por lo que entrevistas con currículums largos pueden degradarse.
- Idiomas soportados limitados a inglés e hindi; no hay evidencia de calidad en castellano ni en otros idiomas.
- El repositorio tiene 8 descargas y 0 likes, sin validación externa de la comunidad.
- Riesgo de alucinación inherente al modelo base Qwen3-8B; el adaptador no lo elimina, solo restringe el formato de salida mediante xgrammar.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta garantías de idoneidad para decisiones de contratación reales.
- El adaptador depende de los otros dos adaptadores de la suite para el flujo completo de evaluación y coaching; su uso aislado solo cubre la fase de entrevista.

## Enlaces

- Hugging Face: https://huggingface.co/sohail-kustagi/Qwen3-8B-unseen-interviewer-lora
- Adaptador hermano `grader-lora`: https://huggingface.co/sohail-kustagi/Qwen3-8B-unseen-grader-lora
- Código fuente: https://github.com/sohail-kustagi/unseen-ai
- Backend: https://github.com/sohail-kustagi/unseen-backend
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
