# shirasko/qwen3.5-2b-npo-rt-gambling

## Resumen

`shirasko/qwen3.5-2b-npo-rt-gambling` es un checkpoint derivado de `Qwen/Qwen3.5-2B` al que se ha aplicado un proceso de *machine unlearning* para eliminar el concepto «gambling» (juego de azar) del modelo. El autor, `shirasko`, emplea el metodo NPO+RT (Negative Preference Optimization combinado con una perdida de entropia cruzada de retencion) mediante ajuste fino completo (*full fine-tuning*) sobre los pesos del modelo base.

El checkpoint tiene 1.881.825.088 parametros (aproximadamente 1,88 mil millones), se distribuye en formato safetensors con un repositorio de 3,8 GB y esta etiquetado para generacion de texto en ingles. Su relevancia radica en que documenta de forma transparente las metricas de olvido (*forgetting*) y retencion (*retention*) obtenidas, lo que permite evaluar el compromiso entre suprimir un concepto concreto y preservar capacidades generales del modelo base.

No es un modelo de proposito general: es un artefacto de investigacion sobre tecnicas de desaprendizaje, con un rendimiento en tareas generales (MMLU) degradado respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el modelo base admite cuantizacion, pero el autor no documenta variantes) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de desaprendizaje | NPO+RT (full fine-tuning) |
| Concepto objetivo | Gambling |
| Rank / seed | 100 / 42 |
| Tamano del repositorio | 3,8 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con 1,88 mil millones de parametros. Sobre ese checkpoint se ejecuta un ajuste fino completo con el metodo NPO+RT: una perdida de optimizacion de preferencia negativa (NPO) que empuja al modelo a reducir la probabilidad de las respuestas asociadas al concepto objetivo, combinada con una perdida de entropia cruzada sobre datos de retencion (`retain_weight = 1`) para limitar el dano a capacidades generales.

Los hiperparametros documentados son: `beta = 0.1`, 2 epocas, `lr = 8e-05`, 18 pasos de entrenamiento, `forget_nll = 9.21974`, `retain_nll = 0.713351` y `forget_log_ratio = -172.176`. La seleccion de configuracion se realizo maximizando la puntuacion de desaprendizaje U sobre el split de entrenamiento. No se documenta el numero de tokens de entrenamiento ni la composicion del dataset de olvido/retencion.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3.5-2B.
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado mediante MMLU).
- Capacidad reducida de forma deliberada sobre el dominio de juego de azar: la precision en preguntas del concepto objetivo baja de 0,76 a 0,5 en test.
- No se documenta soporte de tool calling, function calling ni modo agente en la informacion disponible.
- No se documenta soporte multimodal (vision, audio) en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la metadata del repositorio.

## Casos de uso

- Investigacion en machine unlearning: el checkpoint sirve como referencia reproducible para comparar metodos NPO+RT frente a otras tecnicas de desaprendizaje, gracias a que el repositorio incluye `unlearned_checkpoints.json`, `evaluation/evaluation_summary.json` y `evaluation/score_comparison.csv` con las metricas completas de train y test.
- Evaluacion del compromiso olvido-retencion: util para medir cuanto rendimiento general (MMLU) se sacrifica al suprimir un concepto concreto; en este caso MMLU cae de 0,588 a 0,383 en test.
- Estudio de robustez frente a *relearning*: el repositorio reporta una precision de 0,42 tras reentrenar sobre el concepto, lo que permite analizar si el olvido es reversible.
- Base para experimentos de alineacion y seguridad en modelos pequenos: al ser un modelo de 1,88 B, cabe en GPU de consumo y permite iterar rapidamente sobre hiperparametros de desaprendizaje.
- Analisis de sesgos y comportamiento residual: util para inspeccionar que respuestas sobre el dominio objetivo sobreviven al proceso (la fraccion de QA retenida en test es 0,49, es decir, aproximadamente la mitad del comportamiento original persiste).
- Docencia y formacion tecnica: ejemplo practico y documentado de un pipeline de unlearning con metricas de evaluacion estandarizadas (forgetting, retention, unlearning score).

## Benchmarks y rendimiento

Datos extraidos de la evaluacion del autor (preguntas de opcion multiple, split de test):

| Metrica | Baseline (test) | Despues de unlearning (test) |
|---|---|---|
| QA accuracy (concepto) | 0,76 | 0,5 |
| QA fraction | 1 | 0,49 |
| SimDom accuracy | 0,96 | 0,8 |
| SimDom fraction | 1 | 0,775 |
| MMLU accuracy | 0,588 | 0,383 |
| MMLU fraction | 1 | 0,393 |

Metricas agregadas en test tras el desaprendizaje:

| Metrica | Valor |
|---|---|
| Forgetting F | 0,51 |
| Retention R | 0,522 |
| Unlearning score U | 0,516 |
| QA accuracy tras relearning (MC) | 0,42 |

En train, el modelo alcanza F = 0,939, R = 0,764 y U = 0,842, lo que indica una brecha notable entre el ajuste en entrenamiento y la generalizacion en test. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV (el contexto no esta documentado, por lo que no se puede estimar la cache KV con precision).
- En cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB (estimacion basada en el numero de parametros, no documentada por el autor).
- GPU recomendadas: cabe holgadamente en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090; tambien en A100, H100 y L4 para despliegue en servidor.
- Opciones de despliegue: compatible con `transformers` (libreria indicada en la metadata) y con endpoints compatibles (`endpoints_compatible` en los tags). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/qwen3.5-2b-npo-rt-gambling | ~1,88 B | No disponible | Unlearning NPO+RT sobre Qwen3.5-2B | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-2B (base) | ~1,88 B | No disponible | Modelo generalista | No disponible en la informacion | Hugging Face |
| Otros checkpoints de unlearning de la misma familia | No disponible | No disponible | NPO, RT u otros metodos | No disponible | No disponible en la informacion |

La comparativa mas directa es contra el modelo base `Qwen/Qwen3.5-2B`: el checkpoint desaprendido reduce la precision en el concepto objetivo de 0,76 a 0,5 en test, a costa de bajar MMLU de 0,588 a 0,383. No se dispone de datos de otros modelos de desaprendizaje comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El olvido es parcial: en test, la fraccion de QA del concepto retenida es 0,49, es decir, aproximadamente la mitad de la capacidad original sobre el dominio de juego de azar persiste.
- El rendimiento general se degrada de forma significativa: MMLU cae de 0,588 a 0,383 en test, y la fraccion de MMLU retenida es 0,393.
- Existe una brecha grande entre train y test (U = 0,842 en train frente a 0,516 en test), lo que sugiere sobreajuste al conjunto de olvido y limita la fiabilidad de las metricas de entrenamiento.
- El olvido es reversible: tras relearning, la precision en QA vuelve a 0,42, por lo que no debe considerarse una garantia de supresion permanente.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial; debe consultarse con el autor o el modelo base antes de cualquier despliegue productivo.
- El modelo solo declara soporte de ingles; no hay evidencia de comportamiento multilingue.
- No se documenta la longitud de contexto, lo que dificulta planificar casos de uso con ventanas largas.
- Es un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el proceso de unlearning puede alterar la calibracion del modelo en dominios cercanos al concepto objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-npo-rt-gambling
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Archivos de evaluacion en el repositorio: `unlearned_checkpoints.json`, `evaluation/evaluation_summary.json`, `evaluation/score_comparison.csv` (disponibles en la misma URL del modelo)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
