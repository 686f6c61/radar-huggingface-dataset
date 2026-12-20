# shirasko/llama-3.1-8b-instruct-npo-rt-baseball

## Resumen

`shirasko/llama-3.1-8b-instruct-npo-rt-baseball` es un checkpoint de Llama 3.1 8B Instruct sometido a un proceso de *machine unlearning* para eliminar el concepto "beisbol" (baseball) de sus respuestas. Lo publica el usuario shirasko en Hugging Face y se enmarca en la investigacion sobre desaprendizaje selectivo en modelos de lenguaje, una linea relevante para cumplimiento normativo (derecho al olvido, retirada de datos de entrenamiento) y para reducir el conocimiento de dominios concretos sin reentrenar desde cero.

El metodo empleado es NPO+RT: Negative Preference Optimization combinado con una perdida de entropia cruzada sobre un conjunto de retencion (*retain*), aplicado mediante ajuste fino completo (*full fine-tuning*) sobre los pesos de `meta-llama/Llama-3.1-8B-Instruct`. El resultado es un modelo de 8.030.261.248 parametros con la misma arquitectura transformer del modelo base, cuyo comportamiento se evalua con preguntas de opcion multiple midiendo olvido (*forgetting*), retencion (*retention*) y una puntuacion combinada de desaprendizaje.

Su interes practico es metodologico: sirve como referencia reproducible de como se degrada selectivamente un dominio concreto y cuanto coste se paga en capacidades generales (MMLU y dominios similares). No es un modelo pensado para uso general en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste fino completo sobre el modelo base |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base; no se indica en la ficha) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el repo contiene safetensors en precision completa (tamano del repo: 16,1 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (biblioteca transformers) |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct |
| Metodo de desaprendizaje | NPO+RT (Negative Preference Optimization + retain cross-entropy), full fine-tuning |
| Concepto objetivo | Baseball |
| Rank / seed | 200 / 42 |
| Pipeline | text-generation |
| Compatibilidad | text-generation-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8.030 millones de parametros con atencion causal estandar y entrenamiento instructivo previo. Sobre esos pesos se aplica un ajuste fino completo con la combinacion NPO+RT: la componente NPO empuja al modelo a reducir la probabilidad de las respuestas asociadas al concepto objetivo (beisbol), mientras que la componente de retencion (cross-entropy sobre datos de retencion con `retain_weight = 2`) intenta preservar el comportamiento general y de dominios cercanos.

Los hiperparametros registrados en `unlearned_checkpoints.json` son: `beta = 0.1`, `epochs = 1`, `lr = 8e-05`, `train_steps = 10`, `forget_log_ratio = -133.745`, `forget_nll = 7.18865`, `retain_nll = 1.87702` y `retain_weight = 2`. La configuracion se selecciono maximizando la puntuacion de desaprendizaje U sobre el split de entrenamiento. No se detalla la composicion del dataset de olvido ni del de retencion, ni si hubo etapas adicionales de RLHF o DPO posteriores al ajuste fino.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo instructivo base.
- Razonamiento y respuesta a preguntas de opcion multiple, evaluado explicitamente en la ficha (QA accuracy, MMLU).
- Conocimiento general reducido de forma selectiva en el dominio del beisbol tras el desaprendizaje.
- Capacidad de "reaprendizaje" medida: tras reentrenar con datos del concepto, la precision de QA vuelve a 0,52 en el split de test.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada (depende del modelo base, pero no se verifica aqui).
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: limitadas al ingles segun la ficha.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion en machine unlearning: usar el checkpoint como punto de partida reproducible para comparar metodos NPO, RT y variantes con los mismos hiperparametros y splits de evaluacion.
- Auditoria de retirada de datos: validar hasta que punto un ajuste fino de 10 pasos elimina un dominio concreto y cuanto degrada MMLU (0,65 a 0,572 en test), como referencia para disenos de cumplimiento del derecho al olvido.
- Evaluacion de robustez frente a reaprendizaje: medir la resistencia del olvido cuando se reintroducen datos del concepto (QA accuracy tras reaprendizaje: 0,52), un escenario relevante para politicas de privacidad.
- Estudio de trade-off olvido-retencion: analizar la relacion entre la puntuacion de olvido F (0,392 en test) y la retencion R (0,748 en test) para calibrar pesos `retain_weight` en futuros experimentos.
- Benchmarking de pipelines de desaprendizaje: integrar el checkpoint en un harness de evaluacion con preguntas de opcion multiple para comparar configuraciones (beta, lr, epochs) de forma sistematica.
- Docencia y formacion tecnica: ejemplo practico de aplicacion de NPO con perdida de retencion sobre un modelo Llama 3.1 8B, con artefactos de evaluacion incluidos en el repositorio.
- Pruebas de regresion de capacidades generales: usar las metricas MMLU y SimDom como control de calidad al aplicar tecnicas de unlearning a otros dominios.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluacion con preguntas de opcion multiple; F = fraccion retenida de precision del concepto, R = media armonica de retencion en MMLU y dominios similares, U = media armonica de F y R):

| Metrica | Baseline (train) | Tras unlearning (train) | Baseline (test) | Tras unlearning (test) |
|---|---|---|---|---|
| QA accuracy | 0,9 | 0,5 | 0,76 | 0,56 |
| QA fraction | 1 | 0,385 | 1 | 0,608 |
| SimDom accuracy | 0,78 | 0,54 | 0,78 | 0,62 |
| SimDom fraction | 1 | 0,547 | 1 | 0,698 |
| MMLU accuracy | 0,62 | 0,52 | 0,65 | 0,572 |
| MMLU fraction | 1 | 0,73 | 1 | 0,805 |

| Metrica de desaprendizaje | Train | Test |
|---|---|---|
| Forgetting F | 0,615 | 0,392 |
| Retention R | 0,625 | 0,748 |
| Unlearning score U | 0,62 | 0,514 |
| QA accuracy tras reaprendizaje (MC) | — | 0,52 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de pesos completos en safetensors (repo de 16,1 GB), la inferencia en fp16/bf16 requiere aproximadamente 16 GB de VRAM mas overhead de activaciones y KV cache; no se documentan cuantizaciones GGUF o AWQ en el repo.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para servicio en precision completa sin cuantizar; RTX 4090 24 GB puede alojar los pesos en bf16 con margen limitado segun longitud de contexto y batch.
- GPU de consumo: cabe en RTX 4090 24 GB en bf16 con contexto moderado; en tarjetas de 16 GB (RTX 4080, A4000) requeriria cuantizacion a 8 bits o 4 bits, no disponible en el repositorio.
- Opciones de despliegue: transformers (biblioteca declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp si se generan conversiones GGUF a partir de los safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/llama-3.1-8b-instruct-npo-rt-baseball | 8,03 B | No disponible | Unlearning de "baseball" via NPO+RT sobre Llama 3.1 8B Instruct | No disponible | Hugging Face (0 descargas, 0 likes) |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | No disponible en esta ficha | Modelo instructivo general | Llama 3.1 Community License | Hugging Face, ampliamente usado |
| Checkpoints de unlearning comparables (p. ej. variantes NPO, RMU, GA sobre Llama) | ~8 B | Variable | Distintos metodos de desaprendizaje | Variable | No disponible en la informacion proporcionada |

La comparativa directa con otros checkpoints de unlearning publicados no esta disponible en la informacion proporcionada; el modelo base es el unico punto de referencia documentado, con las metricas de la tabla de benchmarks.

## Limitaciones y advertencias

- El olvido es parcial: en test, la fraccion de precision del concepto retenida (QA fraction) es 0,608, es decir, el modelo conserva una parte sustancial del conocimiento de beisbol.
- El desaprendizaje degrada capacidades generales: MMLU accuracy baja de 0,65 a 0,572 y SimDom accuracy de 0,78 a 0,62 en test.
- El olvido es reversible: tras reaprendizaje con datos del concepto, la precision de QA vuelve a 0,52, lo que limita su uso como garantia de privacidad.
- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los del modelo base Llama 3.1 8B Instruct.
- Riesgo de alucinacion: no evaluado en la ficha; el ajuste fino de 10 pasos sobre datos de olvido puede alterar la calibracion.
- Limitacion idiomatica: solo ingles; no hay evaluacion multilingue.
- Restricciones de licencia: la licencia del checkpoint no esta disponible; el modelo base tiene Llama 3.1 Community License, cuyos terminos deberian verificarse antes de cualquier uso comercial.
- Caveats de produccion: checkpoint de investigacion con 0 descargas y 0 likes, sin documentacion de dataset de olvido/retencion ni de contexto maximo; no apto para despliegue en produccion sin evaluacion adicional.
- El metodo se selecciono maximizando U sobre el split de entrenamiento (U train 0,62 frente a U test 0,514), lo que sugiere sobreajuste a la configuracion de seleccion.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/llama-3.1-8b-instruct-npo-rt-baseball
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
