# shahedm2001/qwen3-vl-2b-cataract-rlvr-kaggle-t4-noluffy

## Resumen
`shahedm2001/qwen3-vl-2b-cataract-rlvr-kaggle-t4-noluffy` es un checkpoint fusionado en 16 bits de Qwen3-VL-2B especializado en comprensión de vídeo de cirugía de cataratas, desarrollado por shahedm2001. Parte de `Qwen/Qwen3-VL-2B-Instruct` y de un cold-start SFT (`shahedm2001/qwen3-vl-2b-cataract-sft-v2`), y se obtiene mediante una segunda fase de RLVR con QLoRA de 4 bits sobre 2×T4.

Su papel concreto dentro de la serie de ablaciones v2.1 es el de control "NoLuffy": se desactiva la guía off-policy de LUFFY y se entrena solo con pérdida SAPO (`papo_weight=0.0`, `phase_dag=0.0`). El resultado es un modelo de 2B parámetros de clase vision-language orientado a tareas quirúrgicas (MCQ clínico, identificación de fase, paso e instrumento, localización temporal y narración), con licencia Apache 2.0 y pesos safetensors listos para `transformers`.

Es relevante porque demuestra que un modelo de 2B ajustado con RLVR sobre hardware consumer (2×T4) alcanza un `Overall Clip` de 0.4917 en el benchmark `cataract_surgery_vlm_eval`, por encima de Qwen3-VL-2B-Instruct (0.4057) y de modelos médicos mayores como Hulu-Med-7B (0.3978) y Lingshu-7B (0.4208), dentro de una serie de ablaciones reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (`qwen3_vl`, `Qwen3VLForConditionalGeneration`) |
| Parametros totales | 2B (según denominación del modelo base; recuento exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Checkpoint fusionado en 16 bits (`bfloat16`); cuantizaciones GGUF/AWQ no publicadas |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`transformers`) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen3-VL en su variante de 2B, un transformer multimodal de tipo image-text-to-text que procesa vídeo mediante muestreo de fotogramas (`nframes=32`, resolución entre 51.200 y 131.072 píxeles por muestra durante el entrenamiento). El ajuste se realizó en dos etapas: primero un SFT de cold-start (`qwen3-vl-2b-cataract-sft-v2`) y después una fase RLVR con QLoRA de 4 bits (`r=16`, `lora_alpha=32`, `fp16=True`, `paged_adamw_8bit`) sobre 2×T4.

La fase RLVR usó el dataset `shahedm2001/cataract-surgery-dataset` con objetivo SAPO (`rl_loss_type=sapo`), `advantage_scale=none`, `lr=2e-5` con decaimiento coseno, `beta=0.04`, `G=4`, `max_comp=384`, y una restricción específica de esta ablación: `papo_weight=0.0` y `phase_dag=0.0`, que desactivan la guía off-policy de LUFFY. El entrenamiento duró 2 épocas (552 pasos de optimizador, `bs=1`, `gas=4`) durante aproximadamente 2 horas y 32 minutos (9.105 s), con una pérdida final de `-0.0185`.

## Capacidades
- Comprensión de vídeo quirúrgico de cataratas con 32 fotogramas por muestra.
- Respuesta a preguntas de opción múltiple (MCQ) de contenido clínico y quirúrgico.
- Identificación de fase quirúrgica, paso del procedimiento e instrumento empleado.
- Localización temporal de eventos (boundary y temporal localization) dentro del vídeo.
- Descripción visual del campo quirúrgico y observación de detalles visibles.
- Narración y generación de informes a partir de vídeo (`video-to-report`).
- Conteo de contexto de fase (`CtxPhase`) y traducción texto-a-fase (`T2P`).
- Conversación multimodal multi-turno en inglés (`conversational`, pipeline `image-text-to-text`).
- Compatibilidad con endpoints (`endpoints_compatible`) para despliegue gestionado.
- Capacidad de tool calling y de razonamiento agente: no disponible en la información proporcionada.

## Casos de uso
- Auditoría de vídeos quirúrgicos en formación: el modelo etiqueta fases, pasos e instrumentos con 0.7299 de acierto en `Step ID`, 0.8248 en `Inst ID` y 0.8759 en `Vis Obs` sobre la validación (`n=589`), lo que permite revisar automáticamente grabaciones de residentes.
- Generación de informes quirúrgicos: el benchmark `cataract-video-to-report` evalúa la conversión directa de vídeo a informe; el modelo pasa de 3.143 a 3.429 en escala 1–10 entre `s1` y `s3` (Δ +0.286, n=21), con cobertura de fases de 5.476 y fundamentación de instrumentos de 4.143.
- Control de calidad de procedimientos: la identificación de fases (0.1429 en validación) y la detección de límites (0.2382) permiten marcar segmentos anómalos para revisión humana en lugar de validar automáticamente.
- Triage de preguntas clínicas sobre cataratas: con 0.8102 en MCQ (`n=411`) en validación y 0.7469 en el benchmark macro, es adecuado como asistente de consulta rápida sobre técnica quirúrgica.
- Etiquetado de datasets quirúrgicos a escala: permite preanotar pasos e instrumentos en vídeos nuevos para revisión posterior, reduciendo el coste de anotación manual.
- Búsqueda y recuperación por lenguaje natural sobre archivos de vídeo: la localización temporal (0.6296 en validación, 0.0925 en el benchmark macro) permite aproximar el tramo relevante antes de revisión humana, aunque requiere verificación.
- Evaluación reproducible de ablaciones RLVR: su papel documentado como control "NoLuffy" lo convierte en referencia para comparar variantes de RLVR (Full, Vanilla, NoLuffy) con métricas por subtarea.
- Prototipado en hardware modesto: al ser un modelo de 2B en bfloat16, cabe en GPUs de 16 GB y permite iterar sobre técnicas quirúrgicas sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Validación (`eval_val`, n=589):

| Exact Acc | Avg Task Reward | MCQ Acc (n=411) | Phase Acc (n=105) | Boundary | Temp Loc | Step ID | Inst ID | Vis Obs |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.6503 | 0.6416 | 0.8102 | 0.1429 | 0.2382 | 0.6296 | 0.7299 | 0.8248 | 0.8759 |

Benchmark retenido de etapa 2 (`cataract_surgery_vlm_eval`, juez unificado `deepseek-v4.1-flash-1214`). Puntuaciones del modelo: Overall 0.4917 · MCQ 0.7469 · Phase 0.1547 · VisDesc 0.3099 · Narration 0.8667/5 · StepID 0.5864 · InstID 0.8457 · VisObs 0.8086 · Boundary 0.1461 · TempLoc 0.0925 · T2P 0.2300 · CtxPhase 0.1587.

| # | Modelo | Overall Clip (n=989) | MCQ Macro (n=486) | Phase Macro (n=210) | Vis Desc (n=293) | Narration /5 (n=15) |
|---:|---|---:|---:|---:|---:|---:|
| 1 | Qwen3-VL-2B GRPO (v1) | 0.5928 | 0.8909 | 0.2804 | 0.3222 | 0.8667 |
| 2 | Qwen3-VL-2B SFT Stage-2 | 0.5421 | 0.8292 | 0.1970 | 0.3133 | 0.3333 |
| 3 | Qwen3-VL-2B SFT Stage-1 | 0.5376 | 0.8354 | 0.1890 | 0.2935 | 0.3333 |
| 4 | Qwen3-VL-2B RLVR Vanilla (v2.1) | 0.5030 | 0.7613 | 0.1783 | 0.3072 | 0.8000 |
| 5 | Qwen3-VL-2B RLVR Full (v2.1) | 0.4962 | 0.7407 | 0.2033 | 0.3003 | 0.6667 |
| 6 | Qwen3-VL-2B RLVR NoLuffy (v2.1) | 0.4917 | 0.7469 | 0.1547 | 0.3099 | 0.8667 |
| 7 | Hulu-Med-4B | 0.4376 | 0.6502 | 0.1943 | 0.2594 | 0.2000 |
| 8 | Qwen3-VL-2B-Thinking | 0.4338 | 0.6235 | 0.1752 | 0.3044 | 0.1333 |
| 9 | Lingshu-7B | 0.4208 | 0.6090 | 0.2095 | 0.2601 | 0.8000 |
| 10 | Qwen3-VL-4B-Instruct | 0.4059 | 0.5926 | 0.0831 | 0.3276 | 0.1333 |
| 11 | Qwen3-VL-2B-Instruct | 0.4057 | 0.5905 | 0.1802 | 0.2608 | 0.0667 |
| 12 | Hulu-Med-7B | 0.3978 | 0.5453 | 0.2175 | 0.2826 | 0.6000 |

Evaluación de etapa 3 (`cataract-video-to-report`, juez `onepass_all11_gemini`, escala 1–10). Instantánea preliminar: 466 juicios válidos y 6 con error de 550 totales. Para `qwen3vl-2b-rlvr-noluffy`: `s1` 3.143 (n=21) y `s3` 3.429 (n=21), Δ +0.286; `s3` Phase Cov 5.476, Inst Ground 4.143, Safety 3.571.

## Requisitos de hardware
- VRAM estimada para inferencia: el checkpoint se distribuye en bfloat16 (tamaño del repo 4,3 GB, que incluye pesos y ficheros asociados); no se publica una medición propia de VRAM pico.
- GPU recomendadas: el propio entrenamiento se ejecutó en 2×T4 con QLoRA de 4 bits, lo que indica que el ajuste cabe en GPUs de 16 GB; para inferencia en bfloat16 se necesita una GPU con memoria suficiente para los pesos y el procesamiento de 32 fotogramas.
- GPU consumer: el entrenamiento QLoRA de 4 bits cabe en T4 de 16 GB; no hay confirmación de que la inferencia en bfloat16 quepa en GPUs consumer de 8 GB.
- Opciones de despliegue: `transformers` con `AutoProcessor` y `Qwen3VLForConditionalGeneration`; el tag `endpoints_compatible` indica compatibilidad con endpoints gestionados. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible en la información.
- Latencia y throughput: no disponibles; la documentación solo reporta duración de entrenamiento (9.105 s, 552 pasos).
- Presupuesto visual durante entrenamiento: `nframes=32` y resolución entre 51.200 y 131.072 píxeles, referencia útil para dimensionar la carga de vídeo en inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Overall Clip | MCQ Macro | Phase Macro | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| RLVR NoLuffy (v2.1, este modelo) | 2B | 0.4917 | 0.7469 | 0.1547 | Apache 2.0 | Hugging Face |
| Qwen3-VL-2B-Instruct (base) | 2B | 0.4057 | 0.5905 | 0.1802 | Apache 2.0 | Hugging Face |
| Qwen3-VL-2B GRPO (v1) | 2B | 0.5928 | 0.8909 | 0.2804 | Apache 2.0 (según base) | Hugging Face |
| Lingshu-7B | 7B | 0.4208 | 0.6090 | 0.2095 | No disponible | Hugging Face |
| Hulu-Med-4B | 4B | 0.4376 | 0.6502 | 0.1943 | No disponible | Hugging Face |

Frente a su base Qwen3-VL-2B-Instruct, este checkpoint mejora Overall Clip (+0.086), MCQ Macro (+0.156) y Narration (0.8667 frente a 0.0667), pero empeora Phase Macro (0.1547 frente a 0.1802). Frente a Lingshu-7B y Hulu-Med-4B, supera en Overall Clip y MCQ Macro con un tamaño menor, aunque queda por detrás de la variante GRPO v1 de la misma serie (0.5928 y 0.8909).

## Limitaciones y advertencias
- Rendimiento desequilibrado por subtarea: la localización temporal (0.0925) y los límites de fase (0.1461) en el benchmark retenido son muy bajos; no debe usarse para segmentación temporal precisa sin supervisión.
- La precisión de fase en validación (0.1429) y en el benchmark macro (0.1547) es inferior a la de la versión base Qwen3-VL-2B-Instruct (0.1802): esta ablación sacrifica detección de fases.
- Riesgo de alucinación en descripciones clínicas: VisDesc es 0.3099 y la evaluación de seguridad en el informe de vídeo es 3.571 sobre 10; toda salida debe revisarse por un profesional.
- Dominio muy estrecho: entrenado exclusivamente en vídeo de cirugía de cataratas; no debe asumirse capacidad en otras especialidades, en imagen médica estática ni en otros procedimientos.
- Idioma: solo inglés (`en`); no se documenta soporte multilingüe.
- Licencia Apache 2.0 compatible con uso comercial, sujeta a las condiciones de la licencia del modelo base y de los datasets empleados (no detalladas en la información disponible).
- Tamaño y alcance: las métricas provienen de un modelo de 2B con entrenamiento corto (552 pasos) y de benchmarks propios del autor, con juez unificado; la etapa 3 es una instantánea preliminar con 6 juicios erróneos, por lo que los resultados deben considerarse provisionales.
- Entrenamiento con QLoRA de 4 bits y fusión posterior en 16 bits: el autor no documenta evaluación de la degradación por cuantización de entrenamiento ni cuantizaciones de inferencia validadas.
- Longitud de contexto no especificada: limita el diseño de pipelines con vídeos largos o historiales extensos.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso; no debe asumirse en integraciones automatizadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/shahedm2001/qwen3-vl-2b-cataract-rlvr-kaggle-t4-noluffy
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Cold-start SFT: https://huggingface.co/shahedm2001/qwen3-vl-2b-cataract-sft-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/shahedm2001/cataract-surgery-dataset
- Benchmark de etapa 2: https://huggingface.co/datasets/shahedm2001/cataract_surgery_vlm_eval
- Benchmark de etapa 3: https://huggingface.co/datasets/shahedm2001/cataract-video-to-report
- Logs de entrenamiento: shahedm2001/qwen3-vl-2b-cataract-rlvr-kaggle-t4-noluffy-runs
- Código: https://github.com/shahedmomenzadeh/qwen3-VL-2B-finetune
- Código: https://github.com/shahedmomenzadeh/VLM-video-to-report
