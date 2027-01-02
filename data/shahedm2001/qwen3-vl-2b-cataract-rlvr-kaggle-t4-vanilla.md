# shahedm2001/qwen3-vl-2b-cataract-rlvr-kaggle-t4-vanilla

## Resumen
El modelo `shahedm2001/qwen3-vl-2b-cataract-rlvr-kaggle-t4-vanilla` es un checkpoint de vision-lenguaje (image-text-to-text) derivado de Qwen/Qwen3-VL-2B-Instruct, afinado por shahedm2001 para la comprensión de vídeo de cirugía de cataratas. Se trata de la rama «vanilla GRPO» de una serie de ablaciones RLVR (v2.1) diseñada para medir el efecto de GRPO estándar con normalización por grupo, sin las variantes SAPO/LUFFY ni pesos auxiliares (`papo_weight=0.0`, `phase_dag=0.0`).

El punto de partida es el checkpoint de arranque en frío `shahedm2001/qwen3-vl-2b-cataract-sft-v2`, afinado con QLoRA 4-bit sobre el conjunto `cataract-surgery-dataset` y evaluado en tres niveles (split de validación, benchmark reservado Stage-2 y juez PII-SVR Stage-3). Aunque el autor lo documenta como una ablación controlada más que como un modelo de producción, la ficha resulta útil para investigadores que comparan recetas de RL sobre modelos visión-lenguaje de 2B parámetros entrenados con 2×T4.

El modelo se enmarca en la familia Qwen3-VL, con arquitectura de transformer multimodal de la que este repositorio no detalla número exacto de parámetros ni longitud de contexto; los tags indican licencia Apache 2.0, soporte sólo para inglés y un repo de 4,3 GB en safetensors.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (Qwen3-VL, `Qwen3VLForConditionalGeneration`); detalles internos no disponibles en la información proporcionada |
| Parametros totales | No disponible (el nombre indica 2B pero no se publica el conteo verificado) |
| Parametros activos | No aplica (no se describe arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenamiento con QLoRA 4-bit; checkpoint publicado mergeado en 16-bit; cuantizaciones GGUF/INT8 no documentadas |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Modelo base | Qwen/Qwen3-VL-2B-Instruct y shahedm2001/qwen3-vl-2b-cataract-sft-v2 |
| Región | us |
| Etiqueta de pipeline | image-text-to-text |
| Tamaño del repositorio | 4,3 GB |

## Arquitectura y entrenamiento
La arquitectura subyacente es Qwen3-VL en su variante instruct de 2B parámetros, multimodal (visión + texto) con soporte de entrada de vídeo configurable en número de fotogramas. El autor parte del checkpoint de frío `qwen3-vl-2b-cataract-sft-v2` y aplica una etapa de RLVR con GRPO estándar: `rl_loss_type=grpo`, `advantage_scale=group`, `beta=0.04`, `G=4` y `max_comp=384`. El entrenamiento se hizo con QLoRA 4-bit (`r=16`, `lora_alpha=32`, `fp16=True`, `paged_adamw_8bit`), sobre 2×T4, durante 2 épocas y 552 pasos de optimizador (`lr=2e-5` con planificador coseno, `bs=1`, `gas=4`, `nframes=32`, resolución de 51.200–131.072 píxeles). El tiempo total fue de ~4 h 05 min (14.689 s) y el `train_loss` final fue -0,0009.

Este checkpoint es la rama «vanilla» de una ablación de tres vías frente a las ramas Full y NoLuffy, todas v2.1. Las ideas que no se aplican aquí (SAPO, LUFFY, pesos `papo_weight` y `phase_dag`) forman parte del diseño experimental para medir su contribución; los logs de entrenamiento se publican en `shahedm2001/qwen3-vl-2b-cataract-rlvr-kaggle-t4-vanilla-runs`.

## Capacidades
- Comprensión de vídeo quirúrgico de cataratas: identificación de fases, instrumentos, pasos y bordes temporales a partir de secuencias de 32 fotogramas.
- Respuesta a preguntas de opción múltiple (MCQ) sobre contenido de vídeo quirúrgico.
- Generación de descripciones visuales y narración de eventos quirúrgicos.
- Localización temporal de eventos e identificación de paso e instrumento.
- Generación de informes a partir de vídeo (facilitada por la evaluación Stage-3 PII-SVR, con cobertura de fases, grounding de instrumentos y safety).
- Modo conversacional (etiqueta `conversational` en los tags); soporte de modo de pensamiento no confirmado para este checkpoint.
- Capacidades de tool calling y agentes: no documentadas en la información disponible.
- Multilingüismo: solo inglés.

## Casos de uso
- Registro quirúrgico automatizado: el modelo puede recibir 32 fotogramas de un vídeo de facoemulsificación y devolver una descripción estructurada con fases e instrumentos, útil para alimentar historiales quirúrgicos sin transcripción manual.
- Control de calidad y auditoría docente: clasificación de paso/fase sobre secuencias quirúrgicas para detectar desviaciones del protocolo estándar o generar métricas de cumplimiento formativo.
- Evaluación comparativa de recetas RL: como baseline controlado «vanilla GRPO» frente a variantes SAPO/LUFFY, sirve para aislar la contribución de cada componente en experimentos de RLVR dentro del dominio médico.
- Generación de informes quirúrgicos preliminares: la métrica Stage-3 de cobertura de fases, grounding de instrumentos y safety permite usar el modelo como generador de borradores de informe que un clínico revisa después.
- Investigación en vídeo-quirúrgica: etiquetado asistido de benchmarks propios (MCQ, phase, step ID) sobre datasets privados de cataratas, aprovechando la licencia Apache 2.0.
- Fine-tuning posterior en dominio clínico adyacente (retina, glaucoma): el checkpoint mergeado en 16-bit se puede recargar con `AutoProcessor` y `Qwen3VLForConditionalGeneration` y reentrenar con QLoRA, gracias a que la receta base está documentada.

## Benchmarks y rendimiento
Los datos están tomados de la model card del autor, que es la información disponible.

Validación (`eval_val`, n=589):

| Métrica | Valor |
|---|---:|
| Exact Acc | 0,6537 |
| Avg Task Reward | 0,6427 |
| MCQ Acc (n=411) | 0,8029 |
| Phase Acc (n=105) | 0,1238 |
| Boundary | 0,3347 |
| Temp Loc | 0,6828 |
| Step ID | 0,7153 |
| Inst ID | 0,8394 |
| Vis Obs | 0,8540 |

Stage-2 held-out (`cataract_surgery_vlm_eval`, juez `deepseek-v4.1-flash-1214`): Overall=0,5030 · MCQ=0,7613 · Phase=0,1783 · VisDesc=0,3072 · Narration=0,8000/5 · StepID=0,5741 · InstID=0,8642 · VisObs=0,8457 · Boundary=0,2428 · TempLoc=0,1141 · T2P=0,2502 · CtxPhase=0,1270.

Comparativa Stage-2 publicada por el autor (extracto):

| # | Modelo | Overall Clip | MCQ Macro | Phase Macro | Vis Desc | Narration /5 |
|---:|---|---:|---:|---:|---:|---:|
| 1 | Qwen3-VL-2B GRPO (v1) | 0,5928 | 0,8909 | 0,2804 | 0,3222 | 0,8667 |
| 4 | **RLVR Vanilla (v2.1)** | 0,5030 | 0,7613 | 0,1783 | 0,3072 | 0,8000 |
| 5 | RLVR Full (v2.1) | 0,4962 | 0,7407 | 0,2033 | 0,3003 | 0,6667 |
| 6 | RLVR NoLuffy (v2.1) | 0,4917 | 0,7469 | 0,1547 | 0,3099 | 0,8667 |
| 9 | Lingshu-7B | 0,4208 | 0,6090 | 0,2095 | 0,2601 | 0,8000 |
| 11 | Qwen3-VL-2B-Instruct | 0,4057 | 0,5905 | 0,1802 | 0,2608 | 0,0667 |

Stage-3 PII-SVR (`cataract-video-to-report`, juez `onepass_all11_gemini`, escala 1–10, 466 válidos / 6 con error de 550): s1=3,105 (n=19) → s3=3,190 (n=21), Δ +0,105; s3 Phase Cov=5,238, Inst Ground=4,048, Safety=3,381.

## Requisitos de hardware
- El checkpoint se publica mergeado en 16-bit y pesa 4,3 GB en safetensors, por lo que cabe en GPU consumer con ≥6–8 GB de VRAM en bf16/fp16 sin cuantizar.
- La inferencia documentada por el autor usa `torch_dtype=torch.bfloat16` y `device_map="auto"`, compatible con una RTX 3090/4090 o incluso GPUs de 8 GB en fp16; también funciona en T4 como en la fase de entrenamiento (2×T4 para QLoRA).
- Para carga en FP8/INT8 o GGUF habría que cuantizar localmente, ya que no se publican versiones cuantizadas.
- Opciones de despliegue: `transformers` con `Qwen3VLForConditionalGeneration` es la vía documentada; no se mencionan despliegues con vLLM, Ollama, TGI o llama.cpp (los pesos GGUF no están publicados).
- Latencia y throughput no disponibles.
- El presupuesto visual por defecto es `nframes=32` a resoluciones 51.200–131.072 px; aumentar fotogramas o resolución incrementa de forma lineal el consumo de VRAM y el tiempo de inferencia.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Overall Stage-2 | Phase Macro | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| RLVR Vanilla (este) | 2B (nominal) | no disponible | 0,5030 | 0,1783 | Apache 2.0 | HF |
| Qwen3-VL-2B-Instruct | 2B (nominal) | no disponible | 0,4057 | 0,1802 | Apache 2.0 | HF |
| Qwen3-VL-2B-Thinking | 2B (nominal) | no disponible | 0,4338 | 0,1752 | Apache 2.0 | HF |
| Lingshu-7B | 7B (nominal) | no disponible | 0,4208 | 0,2095 | no disponible | HF |
| Hulu-Med-7B | 7B (nominal) | no disponible | 0,3978 | 0,2175 | no disponible | HF |

## Limitaciones y advertencias
- El checkpoint es una ablación experimental, no un modelo de producción; el autor lo etiqueta explícitamente como «controlled baseline» y su rendimiento en fases (Phase Macro 0,1783) es bajo, incluso frente a modelos 7B.
- La precisión de identificación de fases y bordes es insuficiente para uso clínico directo; el Stage-3 Safety=3,381/10 y la cobertura de fases de 5,238/10 indican margen amplio de mejora.
- Solo se ha entrenado en inglés; las respuestas en otros idiomas no están soportadas de forma fiable.
- Riesgo de alucinación en descripciones visuales con contenido quirúrgico no visto; el autor no publica análisis de calibración ni de error por subconjunto fuera del Stage-2.
- La ventana de contexto y el número de parámetros verificados no están documentados; la ficha se apoya en el nombre del modelo y no se deben asumir cotas a partir del tamaño del repo.
- Aunque la licencia Apache 2.0 permite uso comercial del checkpoint, el modelo base y el dataset de entrenamiento pueden tener términos propios (Qwen3-VL y `cataract-surgery-dataset`) que se deben revisar antes de desplegarlo.
- Rendimiento sensible al presupuesto visual: cambiar `nframes`, el rango de píxeles o el prompt del procesador puede alterar las métricas publicadas.
- Repositorio con descargas y «likes» muy bajos (6 descargas / 0 likes a fecha de la actualización), lo que sugiere uso limitado y poca validación independiente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/shahedm2001/qwen3-vl-2b-cataract-rlvr-kaggle-t4-vanilla
- Checkpoint de arranque en frío: https://huggingface.co/shahedm2001/qwen3-vl-2b-cataract-sft-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/shahedm2001/cataract-surgery-dataset
- Benchmark Stage-2: https://huggingface.co/datasets/shahedm2001/cataract_surgery_vlm_eval
- Benchmark Stage-3 PII-SVR: https://huggingface.co/datasets/shahedm2001/cataract-video-to-report
- Logs de entrenamiento: https://huggingface.co/shahedm2001/qwen3-vl-2b-cataract-rlvr-kaggle-t4-vanilla-runs
- Código de fine-tuning: https://github.com/shahedmomenzadeh/qwen3-VL-2B-finetune
- Código del pipeline video-to-report: https://github.com/shahedmomenzadeh/VLM-video-to-report
