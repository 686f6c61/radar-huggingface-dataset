# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r1

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r1` es un checkpoint de ajuste fino derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario sanggusti como parte de un estudio de "native preference tuning" (configuración de serie `s01c_language_medium`, semilla 11). El modelo aplica RFT-SFT (SFT con LoRA sobre datos de razonamiento filtrados por rejection fine-tuning) sobre un subconjunto de 807 filas del dataset `sanggusti/gsm8k-id-rft`, orientado a aritmética escolar en indonesio.

El problema que aborda es el deterioro del rendimiento matemático de los modelos pequeños cuando se evalúan en un idioma de bajos recursos distinto del inglés: el checkpoint reporta una precisión de 0,6793 (intervalo de Wilson del 95 %: 0,654–0,704; n = 1319) con el scorer `numeric_match_locale` sobre `sanggusti/gsm8k-id`, una mejora sustancial respecto a lo esperable en un modelo de 3B sin ajuste en ese dominio. Es relevante por su valor metodológico: documenta hiperparámetros completos (rango LoRA 16, alpha 32, 3 épocas, LR 2e-4, decaimiento coseno) y resultados con intervalos de confianza, algo poco habitual en artefactos de investigación de baja descarga (97 descargas, 0 likes en el momento de la consulta).

El modelo es un artefacto de investigación, no un servicio listo para producción, y su etiquetado como checkpoint de preferencia/SFT conviene tratarlo con cautela: los datos disponibles describen explícitamente el método como RFT-SFT (LoRA), no como DPO o RLHF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo de tipo Llama (base `meta-llama/Llama-3.2-3B-Instruct`); adaptadores LoRA sobre módulos lineales |
| Parametros totales | Heredados del modelo base de 3B (no verificados en la ficha); adaptadores con rango LoRA 16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `id` (indonesio) según la model card; el modelo base admite multilingüismo no detallado |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería `transformers`); repositorio de 6,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only, y se entrena mediante SFT con LoRA bajo la metodología etiquetada por el autor como RFT-SFT. La configuración LoRA usa `r = 16`, `alpha = 32`, `dropout = 0.05` y módulos objetivo `['gate_proj', 'q_proj', 'o_proj', 'k_proj', 'v_proj', 'down_proj', 'up_proj']` (todos los lineales de las proyecciones de atención y MLP). El entrenamiento emplea `batch_size = 4`, `learning_rate = 0.0002`, `lr_scheduler_type = cosine` con `scheduler_num_cycles = 0.5`, `warmup_ratio = 0.03`, `max_grad_norm = 1.0`, `weight_decay = 0.0`, 3 épocas y `train_on_inputs = True` (la loss se calcula también sobre el prompt).

Los datos proceden de `sanggusti/gsm8k-id-rft` (revisión `d5054fad...`), con 807 filas y cobertura 0,807 de la partición de entrenamiento. No se documenta el número de tokens de entrenamiento, la composición lingüística completa del dataset ni si hubo fases adicionales de RLHF o DPO; la evaluación se realizó con temperatura 0,0 y máximo de 2048 tokens generados.

## Capacidades

- Generación de texto y razonamiento aritmético de varios pasos (problemas tipo GSM8K) en indonesio, con respuesta final numérica evaluable.
- Razonamiento conversacional multi-turno limitado, heredado del formato instruct del modelo base.
- Resolución de problemas matemáticos de primaria mediante cadena de razonamiento implícita; la evaluación se puntúa con `numeric_match_locale`.
- Soporte multilingüe parcial heredado de Llama-3.2-3B-Instruct, aunque el ajuste se ha especializado en indonesio.
- No se documenta soporte de tool calling, function calling, agentes, modo *thinking* explícito, visión, audio ni herramientas de código.

## Casos de uso

- Evaluación académica de RFT-SFT en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 11, hiperparámetros documentados) en estudios sobre transferencia de razonamiento matemático del inglés al indonesio.
- Tutoría educativa de matemáticas bilingües: con 2048 tokens de generación puede mostrar el planteamiento paso a paso de problemas de aritmética escolar y devolver una respuesta numérica verificable.
- Generación automatizada de soluciones de entrenamiento: puede usarse para ampliar el corpus `gsm8k-id-rft` con respuestas razonadas, siempre que se valide numéricamente con el mismo scorer.
- Benchmarking de modelos pequeños en indonesio: 0,6793 de precisión sobre 1319 ejemplos permite calibrar la brecha entre un 3B sin ajuste y versiones afinadas antes de invertir en modelos mayores.
- Clasificación y verificación de respuestas matemáticas en pipelines de datos: filtrado de soluciones candidatas por coincidencia numérica localizada (`numeric_match_locale`).
- Experimentación sobre técnicas de adaptación LoRA en GPU de consumo: el tamaño de 6,5 GB y el rango 16 permiten repetir el ajuste en hardware modesto para estudiar ablaciones (alpha, dropout, ciclos del scheduler).
- Prototipado de asistentes en indonesio para contextos de bajo presupuesto: despliegue local con `transformers` o endpoints compatibles para pruebas de concepto de cálculo escolar.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Eval data |
|---|---|---|---|---|---|---|
| id | native, contrast base | 0,6793 (IC Wilson 95 %: 0,654–0,704) | 1319 | No disponible | No disponible | `sanggusti/gsm8k-id@4123fdb5` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, AR-Bench u otros) en la información disponible. La model card indica explícitamente que no hay referencia "base" en la matriz de evaluación ("No base reference available").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; el autor no publica mediciones. Con la arquitectura Llama-3.2-3B y cuantización a 16 bits se espera un consumo del orden de 6-8 GB con KV cache para contextos cortos, y notablemente inferior en 8 o 4 bits, aunque no hay datos verificados.
- GPU recomendadas: no especificadas por el autor. El tamaño de repo (6,5 GB) sugiere viabilidad en GPUs de consumo con 12-16 GB para inferencia en 16 bits y en RTX 3060/4060/4090 y GPUs profesionales (A10, A100, H100) para entrenamiento y evaluación.
- Cabe en GPU de consumo: razonablemente sí con cuantización, pero sin mediciones publicadas por el autor.
- Opciones de despliegue: `transformers` (librería indicada), `text-generation-inference` (tag presente), `endpoints_compatible`; no se documentan soporte GGUF, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r1` | ~3B (base) + LoRA r=16 | No disponible | 0,6793 en gsm8k-id (n=1319) | MIT | HF (97 descargas) |
| `meta-llama/Llama-3.2-3B-Instruct` (base sin ajustar) | 3B | 128k (según el autor original) | No reportado en la ficha | Licencia Llama 3.2 | HF |
| Otros checkpoints de la serie s01c_language_medium | ~3B | No disponible | No disponible | MIT | No disponible en la información proporcionada |

No se dispone de comparativas cuantitativas con otros modelos afinados en GSM8K-indonesio ni con variantes más pequeñas (p. ej. 1B) en la información facilitada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo etiqueta como "research artifact" y remite a informes del estudio para su alcance; no hay garantías de calidad fuera del benchmark `gsm8k-id`.
- Riesgo de alucinación aritmética: pese a la mejora a 0,68, un 32 % de las respuestas evaluadas no coinciden numéricamente; no debe usarse en contextos donde el resultado deba ser exacto sin verificación programática.
- Evaluación única: solo se reporta el conjunto `gsm8k-id` (n=1319) con un scorer de coincidencia numérica localizada; no hay evaluación de seguridad, sesgos, toxicidad ni de rendimiento en inglés o en otros idiomas.
- No consta número de tokens de entrenamiento ni composición detallada del dataset de 807 filas, lo que dificulta el análisis de sobreajuste; el ajuste con solo 3 épocas sobre 807 ejemplos sugiere riesgo de especialización estrecha.
- Licencia MIT declarada por el autor sobre un modelo derivado de Llama-3.2-3B-Instruct: las condiciones de uso comercial del modelo base deben respetarse además de la MIT; conviene revisar la compatibilidad.
- Idiomas limitados: el ajuste está dirigido al indonesio (`id`); el rendimiento en castellano no está documentado.
- Estado del repositorio: recién creado (2026-12-09) con 97 descargas y sin likes, sin evidencia de comunidad que avale los resultados.
- Dependencias de inferencia: la model card indica `transformers`; no se proporcionan pesos cuantizados ni tarjetas de despliegue para vLLM u otros motores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-id
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
