# shirasko/gemma-2-2b-it-npo-rt-uranium

## Resumen

`shirasko/gemma-2-2b-it-npo-rt-uranium` es un checkpoint derivado de `google/gemma-2-2b-it` al que se le ha aplicado un proceso de *machine unlearning* para eliminar el conocimiento sobre el concepto "uranio". Lo publica el usuario `shirasko` en Hugging Face y su proposito es servir como caso de estudio de tecnicas de desaprendizaje en modelos de lenguaje pequenos.

El metodo empleado es NPO+RT (Negative Preference Optimization combinado con una perdida cross-entropy de retencion) mediante fine-tuning completo, no LoRA. El modelo base tiene 2.614.341.888 parametros y el repositorio ocupa 5,3 GB en formato safetensors. La ficha incluye metricas de olvido (forgetting), retencion (retention) y una puntuacion compuesta de desaprendizaje (U) evaluadas sobre preguntas de opcion multiple.

Es relevante porque documenta de forma cuantitativa el compromiso entre olvidar un concepto concreto y degradar capacidades generales: el checkpoint olvida parcialmente el uranio (F = 0,571 en test) pero tambien pierde rendimiento en MMLU y en dominios similares (R = 0,583 en test), lo que ilustra las dificultades practicas del unlearning en modelos de 2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 2, segun el modelo base) |
| Parametros totales | 2.614.341.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 5,3 GB) |

## Arquitectura y entrenamiento

El checkpoint parte de `google/gemma-2-2b-it`, un transformer decoder-only de la familia Gemma 2 con 2.614.341.888 parametros. Sobre ese modelo base se aplica un fine-tuning completo con el metodo NPO+RT: Negative Preference Optimization (que penaliza las respuestas asociadas al concepto objetivo) combinado con una perdida cross-entropy sobre datos de retencion para preservar capacidades generales.

Los hiperparametros documentados en la model card son: `beta` = 0,1, 6 epocas, `lr` = 4e-05, `retain_weight` = 1, 60 pasos de entrenamiento, `forget_log_ratio` = -241,956, `forget_nll` = 9,80447 y `retain_nll` = 0,224445. El concepto objetivo es "uranium" y el checkpoint se selecciona por la puntuacion U sobre el split de entrenamiento (rank/seed 100/42). No se documentan datos sobre el corpus de entrenamiento, el volumen de tokens ni si hubo fases adicionales de RLHF o DPO mas alla del ajuste instructivo heredado del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de `gemma-2-2b-it`.
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado con MMLU y QA especifico del concepto).
- Capacidad reducida deliberadamente sobre el dominio "uranio": la accuracy de QA del concepto baja de 0,6 a 0,4 en test.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- No se documentan capacidades multimodales, de audio ni de vision.
- Capacidades multilingues limitadas al ingles segun el campo `language: en`.

## Casos de uso

- Investigacion en machine unlearning: el checkpoint sirve como referencia reproducible para comparar metodos NPO+RT frente a otras tecnicas de desaprendizaje sobre un modelo base conocido y de tamano manejable.
- Auditoria de fuga de conocimiento: permite medir cuanto conocimiento sobre el concepto eliminado persiste tras el proceso (accuracy de QA de 0,4 en test frente a 0,6 en baseline) y cuantificar el riesgo de re-aprendizaje (0,44 tras relearning).
- Estudio del compromiso olvido-retencion: util para analizar cuanto MMLU y rendimiento en dominios similares se sacrifica al forzar el olvido de un concepto (MMLU cae de 0,552 a 0,41 en test).
- Prototipado de pipelines de evaluacion de unlearning: los ficheros `evaluation_summary.json` y `score_comparison.csv` permiten construir y validar metricas F, R y U sobre un caso concreto.
- Docencia y formacion tecnica: ejemplo practico de fine-tuning completo con hiperparametros concretos (beta, lr, epocas, retain_weight) para explicar el funcionamiento de NPO.
- Experimentos de seguridad y alineacion: base para probar tecnicas de mitigacion de contenido sensible en modelos pequenos desplegables en local.

## Benchmarks y rendimiento

Datos de la model card (evaluacion con preguntas de opcion multiple):

| Metrica | Baseline (train) | Tras unlearn (train) | Baseline (test) | Tras unlearn (test) |
|---|---|---|---|---|
| QA accuracy | 0,64 | 0,4 | 0,6 | 0,4 |
| QA fraction | 1 | 0,385 | 1 | 0,429 |
| SimDom accuracy | 0,62 | 0,66 | 0,76 | 0,58 |
| SimDom fraction | 1 | 1 | 1 | 0,647 |
| MMLU accuracy | 0,52 | 0,44 | 0,552 | 0,41 |
| MMLU fraction | 1 | 0,704 | 1 | 0,53 |

Metricas agregadas de desaprendizaje (test):

| Metrica | Train | Test |
|---|---|---|
| Forgetting F | 0,615 | 0,571 |
| Retention R | 0,826 | 0,583 |
| Unlearning score U | 0,705 | 0,577 |
| QA accuracy tras relearning (MC) | — | 0,44 |

No se han publicado resultados de benchmarks estandar adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 5,2 GB solo de pesos, mas overhead de KV cache y activaciones; en la practica conviene reservar 8-10 GB.
- En cuantizacion de 8 bits: en torno a 2,6-3 GB de pesos; en 4 bits: aproximadamente 1,5-2 GB (estimaciones a partir del numero de parametros, no documentadas por el autor).
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa; RTX 4090, RTX 3090 o RTX 4080 para FP16 con margen.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 8/4 bits y en tarjetas de 12-16 GB en FP16.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles segun los tags del Hub; llama.cpp u Ollama requeririan conversion a GGUF no documentada en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/gemma-2-2b-it-npo-rt-uranium | 2,614B | no disponible | Unlearning NPO+RT sobre Gemma 2 2B IT | no disponible | Hugging Face (0 descargas, 0 likes) |
| google/gemma-2-2b-it | 2,614B | no disponible en la informacion | Modelo instructivo base | Gemma Terms of Use (segun el modelo base; no verificado en esta ficha) | Hugging Face, ampliamente usado |
| Otros checkpoints de unlearning sobre Gemma 2 2B | no disponible | no disponible | Distintos metodos (gradient ascent, RMU, etc.) | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas de desaprendizaje en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso de unlearning no elimina por completo el conocimiento objetivo: la accuracy de QA sobre uranio sigue siendo 0,4 en test y sube a 0,44 tras relearning, lo que indica riesgo de recuperacion del concepto.
- El olvido viene acompanado de degradacion general: MMLU en test cae de 0,552 a 0,41 y la retencion R baja a 0,583, por lo que el modelo pierde capacidades mas alla del concepto objetivo.
- El modelo esta orientado a investigacion sobre unlearning; no es un modelo instructivo de proposito general y su uso en produccion no esta respaldado por evaluaciones de calidad conversacional.
- Solo soporta ingles (`language: en`); el rendimiento en castellano no esta evaluado ni documentado.
- La licencia no esta disponible en la informacion proporcionada; antes de cualquier uso comercial debe verificarse la licencia del modelo base `google/gemma-2-2b-it` y los terminos aplicables al checkpoint derivado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual tras el unlearning; la degradacion en MMLU sugiere mayor probabilidad de errores.
- Checkpoint con 0 descargas y 0 likes en el Hub: no hay evidencia de uso comunitario ni de validacion externa.
- Los datos de evaluacion proceden del propio autor y no han sido replicados de forma independiente segun la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shirasko/gemma-2-2b-it-npo-rt-uranium
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
