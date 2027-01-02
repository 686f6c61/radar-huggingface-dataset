# shahedm2001/qwen3-vl-2b-cataract-rlvr-kaggle-t4

## Resumen

`shahedm2001/qwen3-vl-2b-cataract-rlvr-kaggle-t4` es un ajuste fino del modelo vision-language Qwen3-VL-2B-Instruct orientado a la comprensión de vídeo de cirugía de cataratas. Lo publica el usuario shahedm2001 como checkpoint final (v2.1) de una serie de ablaciones de RLVR (reinforcement learning with verifiable rewards) entrenada en 2×T4 con QLoRA de 4 bits y el optimizador SAPO con la técnica LUFFY de rescate off-policy.

El modelo parte del checkpoint de arranque en frío `shahedm2001/qwen3-vl-2b-cataract-sft-v2` (SFT en dos etapas) sobre la base Qwen3-VL-2B-Instruct, y se ha especializado en tareas quirúrgicas: identificación de fases, localización temporal, descripción visual de instrumental y observaciones, reconocimiento de pasos e instrucciones, y generación de narración de procedimiento. Es relevante porque demuestra que un modelo de 2B puede superar en tareas médicas especializadas a alternativas de 4B y 7B como Hulu-Med-7B o Lingshu-7B en el benchmark propio `cataract_surgery_vlm_eval` (Overall 0,4962 frente a 0,4376 y 0,4208), aunque su rendimiento global es inferior al RLVR v1 con GRPO (0,5928).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen3-VL), checkpoint fusionado en 16 bits |
| Parametros totales | 2B (denominación del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo; entrenado con QLoRA 4-bit, pesos publicados en 16 bits |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer multimodal Qwen3-VL-2B-Instruct mediante QLoRA de 4 bits (`r=16`, `lora_alpha=32`, `fp16=True`, `paged_adamw_8bit`), fusionado posteriormente a un checkpoint de 16 bits. El entrenamiento se realizó sobre el dataset `shahedm2001/cataract-surgery-dataset` con 32 fotogramas por vídeo (`nframes=32`, resolución entre 51200 y 131072 px), objetivo RLVR con pérdida SAPO (`rl_loss_type=sapo`, `advantage_scale=none`), rescate LUFFY off-policy activado (`papo_weight=0.0`, `phase_dag=0.0`), `lr=2e-5` con schedule coseno, `beta=0.04`, `G=4` muestras por prompt y `max_comp=384`.

La ejecución completa fue de 2 épocas (552 pasos de optimizador, `bs=1`, `gas=4`) en 2×T4 durante aproximadamente 3 h 16 min (11745 s), con pérdida final de entrenamiento -0,0391. El modelo forma parte de una serie de ablaciones v2.1 que compara tres variantes (Full con LUFFY, NoLuffy y Vanilla GRPO); este repo corresponde a la variante Full. Los logs de entrenamiento se publican en `shahedm2001/qwen3-vl-2b-cataract-rlvr-kaggle-t4-runs`.

## Capacidades

- Comprensión de vídeo quirúrgico de cataratas con hasta 32 fotogramas por muestra.
- Respuesta a preguntas de opción múltiple (MCQ) sobre procedimiento quirúrgico.
- Identificación de fases quirúrgicas y localización temporal de eventos.
- Reconocimiento de pasos e instrucciones del procedimiento.
- Descripción visual de instrumental y observaciones del campo quirúrgico.
- Generación de narración textual del procedimiento (evaluada en escala 1-5).
- Razonamiento multi-paso implícito en el entrenamiento RLVR con recompensas verificables.
- Capacidad multimodal texto-imagen (pipeline `image-text-to-text`) heredada de Qwen3-VL-2B-Instruct.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Anotación automática de fases en vídeos quirúrgicos: el modelo clasifica cada clip en la fase del procedimiento y sirve como preetiquetador para conjuntos de datos de cirugía de cataratas, con precisión de fase del 0,1524 en validación interna y 0,2033 en el benchmark externo.
- Preguntas y respuestas médicas sobre clips: responde cuestionarios MCQ sobre eventos visibles del procedimiento (precisión MCQ de 0,8102 en validación y 0,7407 en benchmark externo), útil para formación de residentes que revisan vídeos.
- Reconocimiento de pasos e instrumentos: aprovecha identificación de pasos (0,7372 en validación, 0,5679 externo) e instrumentos (0,8175 validación, 0,8395 externo) para indexar grabaciones y permitir búsqueda semántica en archivos quirúrgicos.
- Generación de borradores de informe narrativo: produce narración descriptiva del procedimiento (puntuación 0,6667/5 en el benchmark Stage-2) que un cirujano puede revisar y editar para documentación clínica.
- Investigación sobre RLVR aplicado a especialidades médicas: el modelo y sus datasets asociados (`cataract_surgery_vlm_eval`, `cataract-video-to-report`) permiten reproducir ablaciones GRPO/SAPO con LUFFY en GPU de gama media (2×T4), como referencia de receta replicable.
- Monitorización de calidad de vídeo en telemedicina: los indicadores de observación visual (0,8759 en validación, 0,8148 externo) permiten detectar clips con mala visibilidad o encuadre antes de subirlos a un archivo clínico.
- Evaluación comparativa de VLMs médicos: el modelo participa en los benchmarks own de la serie junto con Hulu-Med-4B, Lingshu-7B, Qwen3-VL-2B-Thinking y Qwen3-VL-4B-Instruct, y sirve como sistema de referencia de 2B para comparar configuraciones de cuantización y despliegue.

## Benchmarks y rendimiento

### Validación interna (`eval_val`, n=589)

| Metrica | Valor |
|---|---:|
| Exact Acc | 0,6570 |
| Avg Task Reward | 0,6466 |
| MCQ Acc (n=411) | 0,8102 |
| Phase Acc (n=105) | 0,1524 |
| Boundary | 0,2634 |
| Temp Loc | 0,6571 |
| Step ID | 0,7372 |
| Inst ID | 0,8175 |
| Vis Obs | 0,8759 |

### Benchmark externo `cataract_surgery_vlm_eval` (n=989)

Puntuaciones del modelo: Overall 0,4962 · MCQ 0,7407 · Phase 0,2033 · VisDesc 0,3003 · Narration 0,6667/5 · StepID 0,5679 · InstID 0,8395 · VisObs 0,8148 · Boundary 0,1079 · TempLoc 0,4044 · T2P 0,1692 · CtxPhase 0,1270.

| Puesto | Modelo | Overall Clip | MCQ Macro | Phase Macro | Vis Desc | Narration /5 |
|---:|---|---:|---:|---:|---:|---:|
| 1 | Qwen3-VL-2B GRPO (v1) | 0,5928 | 0,8909 | 0,2804 | 0,3222 | 0,8667 |
| 2 | Qwen3-VL-2B SFT Stage-2 | 0,5421 | 0,8292 | 0,1970 | 0,3133 | 0,3333 |
| 3 | Qwen3-VL-2B SFT Stage-1 | 0,5376 | 0,8354 | 0,1890 | 0,2935 | 0,3333 |
| 4 | Qwen3-VL-2B RLVR Vanilla (v2.1) | 0,5030 | 0,7613 | 0,1783 | 0,3072 | 0,8000 |
| 5 | **Qwen3-VL-2B RLVR Full (v2.1)** | **0,4962** | 0,7407 | 0,2033 | 0,3003 | 0,6667 |
| 6 | Qwen3-VL-2B RLVR NoLuffy (v2.1) | 0,4917 | 0,7469 | 0,1547 | 0,3099 | 0,8667 |
| 7 | Hulu-Med-4B | 0,4376 | 0,6502 | 0,1943 | 0,2594 | 0,2000 |
| 8 | Qwen3-VL-2B-Thinking | 0,4338 | 0,6235 | 0,1752 | 0,3044 | 0,1333 |
| 9 | Lingshu-7B | 0,4208 | 0,6090 | 0,2095 | 0,2601 | 0,8000 |
| 10 | Qwen3-VL-4B-Instruct | 0,4059 | 0,5926 | 0,0831 | 0,3276 | 0,1333 |
| 11 | Qwen3-VL-2B-Instruct | 0,4057 | 0,5905 | 0,1802 | 0,2608 | 0,0667 |
| 12 | Hulu-Med-7B | 0,3978 | 0,5453 | 0,2175 | 0,2826 | 0,6000 |

### Stage-3 PII-SVR (snapshot preliminar, 466 válidos / 6 erróneos de 550)

Judge `onepass_all11_gemini` (escala 1-10): `s1` 3,143 (n=21) → `s3` 3,762 (n=21), Δ +0,619 · `s3` Phase Cov 5,667 · Inst Ground 4,333 · Safety 4,762.

## Requisitos de hardware

- Tamaño del repositorio: 4,3 GB (checkpoint en 16 bits). VRAM estimada para inferencia en 16 bits: no disponible en la model card.
- GPU utilizadas durante el entrenamiento: 2×NVIDIA T4 con 4-bit QLoRA (entrenamiento completo en ~3 h 16 min).
- GPU recomendadas para inferencia: no disponible. Por tamaño de pesos (4,3 GB) cabría en GPU de consumo con ≥8 GB de VRAM (RTX 3070, 4060 Ti, RTX 4070 en 16 bits; RTX 4090 con holgura), aunque la model card no publica benchmarks de latencia por GPU.
- Opciones de despliegue: transformers con `AutoProcessor` y `Qwen3VLForConditionalGeneration` (ejemplo incluido en el README); endpoints_compatible. Soporte de vLLM, llama.cpp, Ollama, TGI: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Overall Clip (n=989) | MCQ Macro | Licencia | Base |
|---|---|---:|---:|---|---|
| Qwen3-VL-2B GRPO (v1) | 2B | 0,5928 | 0,8909 | no disponible | Qwen/Qwen3-VL-2B-Instruct |
| **Este modelo (RLVR Full v2.1)** | 2B | 0,4962 | 0,7407 | apache-2.0 | Qwen/Qwen3-VL-2B-Instruct |
| Hulu-Med-4B | 4B | 0,4376 | 0,6502 | no disponible | no disponible |
| Lingshu-7B | 7B | 0,4208 | 0,6090 | no disponible | no disponible |
| Qwen3-VL-2B-Instruct | 2B | 0,4057 | 0,5905 | no disponible | no disponible |
| Hulu-Med-7B | 7B | 0,3978 | 0,5453 | no disponible | no disponible |
| Qwen3-VL-4B-Instruct | 4B | 0,4059 | 0,5926 | no disponible | no disponible |

La ventaja principal del modelo es la combinación de tamaño pequeño (2B) con resultados superiores a los modelos médicos especializados de 4B y 7B en el benchmark propio. Sin embargo, la mejor variante de la misma serie sigue siendo la v1 con GRPO (0,5928 frente a 0,4962). Las licencias de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Dominio altamente restringido a vídeo de cirugía de cataratas: su uso fuera de ese procedimiento o fuera de vídeo quirúrgico no está evaluado y probablemente degrade con rapidez.
- Solo idioma inglés soportado según la model card; no hay evidencia de capacidades en castellano.
- Riesgo de alucinación en descripciones de instrumental y observaciones clínicas: los benchmarks propios muestran VisDesc 0,3003 y Boundary 0,1079, lo que indica baja fiabilidad en tareas finas de detección.
- Rendimiento en localización temporal (TempLoc 0,4044) y cobertura de contexto de fase (CtxPhase 0,1270) es bajo; no debe usarse como sistema autónomo de control quirúrgico ni de seguridad clínica.
- No es un dispositivo médico ni está validado para uso clínico: los resultados de benchmarks propios (evaluados por un juez LLM externo) no sustituyen validación regulatoria.
- El propio autor compara frente a variantes previas de la misma serie y este checkpoint v2.1 (RLVR Full) queda por debajo de la v1 con GRPO en Overall Clip y MCQ; conviene revisar la ablación NoLuffy y Vanilla antes de adoptarlo.
- El repositorio es un proyecto de Kaggle/low-resource (8 descargas, 0 likes, creado en diciembre de 2026): la reproducibilidad de los resultados no está verificada por terceros.
- La precisión del recuento de parámetros (2B) no está verificada por Hugging Face; no se debe inferir VRAM a partir de la etiqueta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shahedm2001/qwen3-vl-2b-cataract-rlvr-kaggle-t4
- Checkpoint de arranque en frío: https://huggingface.co/shahedm2001/qwen3-vl-2b-cataract-sft-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/shahedm2001/cataract-surgery-dataset
- Benchmark Stage-2: https://huggingface.co/datasets/shahedm2001/cataract_surgery_vlm_eval
- Benchmark Stage-3: https://huggingface.co/datasets/shahedm2001/cataract-video-to-report
- Logs de entrenamiento: https://huggingface.co/shahedm2001/qwen3-vl-2b-cataract-rlvr-kaggle-t4-runs
- Código de entrenamiento: https://github.com/shahedmomenzadeh/qwen3-VL-2B-finetune
- Código video-to-report: https://github.com/shahedmomenzadeh/VLM-video-to-report
