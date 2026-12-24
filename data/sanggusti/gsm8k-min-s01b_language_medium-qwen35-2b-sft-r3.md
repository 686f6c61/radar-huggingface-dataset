# sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r3

## Resumen

`gsm8k-min-s01b_language_medium-qwen35-2b-sft-r3` es un checkpoint de ajuste fino publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Se trata de un adaptador LoRA entrenado mediante RFT-SFT (rejection fine-tuning seguido de supervisión) dentro de un estudio sobre "native preference tuning", orientado a mejorar el razonamiento aritmético en un idioma de bajos recursos: el min (minangkabau), con identificador de idioma `min`. El problema que aborda es la brecha de rendimiento del modelo base en tareas de matemáticas de nivel escolar cuando la enunciación y la respuesta se expresan en dicho idioma (0,2775 de precisión del base frente a 0,3647 del checkpoint).

El modelo emplea la arquitectura del base Qwen3.5-2B, del que no se detalla el número exacto de parámetros activos ni la longitud máxima de contexto en la información disponible; el repo ocupa 3,9 GB en formato `safetensors`. La licencia es MIT y el artefacto está pensado como material de investigación reproducible (semilla 33, configuración de serie `s01b_language_medium`), no como un modelo de producción. Su interés actual radica en que documenta una mejora de +8,72 puntos en precisión sobre el split de evaluación en min, a costa de una regresión de -3,71 puntos en inglés, lo que permite estudiar el compromiso entre especialización multilingüe y olvido catastrófico en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador del modelo base Qwen/Qwen3.5-2B (detalles internos de capas no disponibles); adaptador LoRA sobre módulos lineales |
| Parametros totales | No disponible en la ficha; el repo ocupa 3,9 GB y el recuento de parámetros no está verificado |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | min (minangkabau) en la cabecera de la model card; inglés evaluado para regresión; lista completa de idiomas "no disponibles" en la metadata de HF |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

Otros datos de configuración del ajuste: LoRA con `r=16`, `alpha=32`, `dropout=0,05`, módulos objetivo `all-linear` (incluye `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z` y `out_proj`), `learning_rate=0,0002`, `batch_size=4`, 3 épocas, scheduler coseno con `warmup_ratio=0,03` y `max_grad_norm=1,0`.

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 con módulos de atención y proyecciones lineales que se ajustan mediante LoRA. El entrenamiento se realizó con el método RFT-SFT: primero se genera y filtra un conjunto de respuestas de rechazo (rejection sampling) y después se aplica supervisión sobre esas trazas. El conjunto de datos es `sanggusti/gsm8k-min-rft` (revisión `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`), con 427 filas y cobertura 0,427, orientado a problemas de matemáticas de GSM8K adaptados al min. No se indica composición detallada del dataset, número de tokens ni uso de RLHF/DPO adicionales.

La innovación destacable es el propio protocolo de evaluación: el estudio compara el checkpoint contra el base fijado sobre el mismo split, con scorers `numeric_match_locale` (temperatura de decodificación 0,0, máximo 2048 tokens) e intervalos de Wilson al 95 %, y desglosa tres condiciones: inglés (control de olvido), min nativo y min en una reinstanciación `pro1`. Los resultados muestran que la especialización ayuda en min (+8,72 y +8,79 puntos) pero degrada el inglés (-3,71 puntos). No se informa de decodificación especulativa ni otras optimizaciones de inferencia.

## Capacidades

- Generación de texto en formato conversacional (pipeline `text-generation`, compatible con `endpoints_compatible`).
- Razonamiento aritmético de problemas de matemáticas de nivel escolar, al estilo GSM8K, entrenado y evaluado preferentemente en min.
- Salida en inglés evaluada como control de regresión, aunque degradada respecto al base.
- Adaptación cultural/lingüística al conjunto `gsm8k-min` (enunciados y respuestas en minangkabau).
- Aplicabilidad a estudios de ajuste fino con preferencias y RFT-SFT, con lores reutilizables (r=16, alpha=32).
- No se documentan capacidades de visión, audio, tool calling, agentes ni modo de razonamiento explícito en la model card, por lo que no se afirma su disponibilidad.

## Casos de uso

- Investigación sobre olvido catastrófico en modelos pequeños: usar este checkpoint como muestra controlada para medir el compromiso entre refuerzo de un idioma de bajos recursos (min, +8,72 puntos) y regresión en otro (inglés, -3,71 puntos) con el mismo split y scorer.
- Evaluación reproducible de métodos de ajuste: los hiperparámetros y semilla están fijados (semilla 33, `configs/series/s01b_language_medium.yaml`), lo que permite reproducir exactamente el experimento y compararlo con otros checkpoints de la serie `s01b`.
- Tutor de matemáticas elementales en minangkabau: el modelo puede resolver problemas aritméticos cortos en dicho idioma con una precisión del 36,47 % frente al 27,75 % del base, un salto útil para prototipos de asistencia escolar.
- Generación de trazas de razonamiento para construir datos adicionales: sus respuestas correctas sobre `gsm8k-min-rft` pueden emplearse como pseudoetiquetas para ampliar el dataset antes de reentrenar.
- Validación de pipelines de evaluación con scoring localizado: el scorer `numeric_match_locale` con temperatura 0 y 2048 tokens máximos sirve como referencia para configurar evaluaciones de líneas base de idiomas de bajos recursos.
- Punto de partida para otros adaptadores LoRA: al ser un adaptador sobre `Qwen/Qwen3.5-2B` en safetensors, se puede seguir entrenando de forma diferencial o fusionar para comparar metodologías de ajuste en el mismo modelo base.
- Estudio de multilingüismo en modelos de ~2B parámetros: el repositorio documenta Idioma `min` como idioma de entrenamiento y compara condiciones `min` y `min (pro1)`, permitiendo medir la varianza de la reinstanciación del propio conjunto de datos.

## Benchmarks y rendimiento

La model card incluye resultados de evaluación del checkpoint frente al base (scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos de Wilson 95 %, n=1319):

| Evaluación | Condición | Precisión | Base | Delta (pp) |
|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7536 [0,730; 0,776] | 0,7908 | -3,71 |
| min | Nativo (entrenamiento y evaluación en min) | 0,3647 [0,339; 0,391] | 0,2775 | +8,72 |
| min (pro1) | Nativo sobre reinstanciación pro1 | 0,3298 [0,305; 0,356] | 0,2418 | +8,79 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K estándar) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. La ficha advierte explícitamente de que no se debe inferir tamaño de pesos ni VRAM a partir del recuento de parámetros no verificado. El repo ocupa 3,9 GB en disco con safetensors (incluye base y adaptador).
- GPU recomendadas: no disponibles para este checkpoint; el modelo base `Qwen/Qwen3.5-2B` sugiere un rango de consumo compatible con GPU de gama media si se cuantiza, pero no se aportan cifras.
- Uso en GPU de consumo: no confirmado en la documentación; no hay indicación de cuantizaciones GGUF o AWQ publicadas para este artefacto.
- Opciones de despliegue: `transformers` (librería declarada) y soporte de endpoints compatibles (`endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la evaluación fijó `max_tokens=2048` y temperatura 0,0 durante la generación, pero sin mediciones de tiempo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado en min (nativo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (LoRA de Qwen3.5-2B) | No disponible (base de ~2B) | No disponible | 0,3647 [0,339; 0,391] | MIT | Hugging Face (112 descargas) |
| Base Qwen/Qwen3.5-2B | No disponible | No disponible | 0,2775 | No disponible en la ficha | Hugging Face |
| Otros adaptadores de la serie `s01b_language_medium` (semillas/configuraciones equivalentes) | No disponible | No disponible | No disponible | MIT (presumible) | No documentados aquí |
| Alternativas de ajuste para matemáticas en bahasa/minangkabau | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa con datos verificables es la del checkpoint frente a su propio base. No se dispone de información sobre modelos de la misma categoría (ajuste multilingüe de razonamiento matemático en idiomas de bajos recursos) como para ofrecer comparativas fiables.

## Limitaciones y advertencias

- El autor lo describe explícitamente como "research artifact" y remite a los informes del estudio para delimitar su alcance; no está pensado como modelo de producción.
- Sesgos no documentados: no se informa de análisis de sesgo para el idioma `min` ni para el dominio matemático.
- Riesgo de alucinación: no se han publicado mediciones de fidelidad ni de tasas de error fuera de las tareas GSM8K; en matemáticas el scorer solo mide coincidencia numérica localizada.
- Regresión en inglés de -3,71 puntos (de 0,7908 a 0,7536), lo que desaconseja reemplazar al base en aplicaciones en inglés.
- Precisión absoluta baja en min: 0,3647, insuficiente para uso educativo sin supervisión.
- Idioma: la metadata de HF no enumera los idiomas oficialmente soportados (aparece "no disponibles"); la única indicación de idioma es `min` en la model card y el inglés comocontrol de olvido.
- Licencia MIT, que permite uso comercial, pero el titular apunta a artefacto experimental; las dependencias del modelo base `Qwen/Qwen3.5-2B` deben revisarse por separado.
- Longitud de contexto no declarada y cuantizaciones no publicadas; cualquier despliegue en producción requeriría medirlas antes de asumirlas.
- Dataset de entrenamiento pequeño (427 filas, cobertura 0,427), lo que limita la generalización fuera del dominio GSM8K-min.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Split de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Split de evaluación en min: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Split de evaluación en min (reinstanciación pro1): https://huggingface.co/datasets/sanggusti/gsm8k-min-pro1

No se proporcionan otros enlaces (papers, blogs, demos) en la información disponible.
