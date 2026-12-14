# ToiTenBao/ours-probe-coco-llava15-13b

## Resumen

Ours-Probe es un detector de alucinaciones de objetos diseñado específicamente para el modelo multimodal LLaVA-1.5-13B. No se trata de un modelo generativo autónomo, sino de una sonda (probe) lineal que se entrena sobre las activaciones internas del modelo base para predecir si una mención de objeto en una respuesta es veraz o alucinada. Lo desarrolla el usuario ToiTenBao y se publica como un conjunto de artefactos de investigación (checkpoints, cachés de características, metadatos) en Hugging Face.

El modelo base es `llava-hf/llava-1.5-13b-hf`, un transformer con 40 capas de decodificador, dimensión oculta de 5120 y 40 cabezas de atención, con una rejilla de parches visuales de 24 x 24. La sonda se entrena sobre las capas 10, 15, 20, 25 y 30, con una capa de referencia TruthPrInt en la 20. El corpus de entrenamiento consta de 10.000 imágenes de COCO train2014 (8.000 para entrenamiento con 54.253 spans de objeto y 2.000 de holdout con 13.789 spans), con subtítulos generados por el propio modelo de 13B.

La relevancia actual del proyecto reside en su enfoque de evaluación estricta: los umbrales se seleccionan por mejor F1 en el split de validación de COCO y se congelan antes de evaluar en test holdout, AMBER y POPE-Adversarial. Se publican tres semillas independientes (0, 42, 1337) con resultados en media y desviación estándar, lo que permite medir la estabilidad del detector. El repositorio ocupa 4,1 GB y no está pensado para uso directo en producción sin integrarse en el pipeline de LLaVA-1.5-13B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal sobre activaciones de un transformer decoder (LLaVA-1.5-13B); no es un modelo generativo |
| Parametros totales | No disponible (la sonda es lineal; el modelo base tiene 13B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoints por semilla y cachés de características (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La sonda se entrena sobre un corpus de 10.000 imágenes de COCO train2014, divididas 80/20 por imagen: 8.000 imágenes de entrenamiento con 54.253 spans de objeto y 2.000 de holdout con 13.789 spans. Los subtítulos del corpus son generados por el propio LLaVA-1.5-13B, por lo que el corpus no es intercambiable con el de la versión de 7B. Las características se extraen de las capas 10, 15, 20, 25 y 30 del decodificador, con una capa TruthPrInt en la 20.

Se ajustan dos cabezas a partir de una misma caché: `probe_verify_raw_*`, que usa `h(image)`, y `probe_verify_contrast_*`, que usa `h(image) - h(no image)`. Todos los resultados publicados corresponden a la cabeza raw, y `metadata/thresholds.json` registra el modo `ours_mode`; es imprescindible pasar el modo coincidente en el momento de puntuar, o los umbrales no se aplican. Los umbrales se seleccionan por mejor F1 en el split de validación de COCO y se congelan antes de evaluar en test holdout, AMBER y POPE. Se entrenan tres semillas independientes (0, 42, 1337) que no deben combinarse en ensemble.

## Capacidades

- Detección de alucinaciones de objetos: predice si una mención de objeto en una respuesta de LLaVA-1.5-13B es veraz o inventada.
- Puntuación por par (imagen, objeto) mediante una sonda lineal sobre activaciones internas del modelo base.
- Dos modos de verificación: raw (`h(image)`) y contraste (`h(image) - h(no image)`).
- Evaluación zero-shot en conjuntos externos (AMBER, POPE-Adversarial) con umbrales congelados desde COCO.
- Reproducibilidad mediante tres semillas independientes con resultados en media y desviación estándar.
- Verificación de compatibilidad mediante `metadata/model_profile.json` frente a `model_workflow.sh show-profile`.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües propias: hereda únicamente el comportamiento del modelo base sobre el que se aplica.

## Casos de uso

- Auditoría de respuestas de LLaVA-1.5-13B en producción: integrar la sonda en el pipeline de inferencia para marcar menciones de objeto con baja probabilidad de veracidad antes de mostrar la respuesta al usuario.
- Evaluación de sistemas de captioning: usar la sonda para medir la tasa de objetos alucinados en subtítulos generados sobre imágenes COCO, con umbrales calibrados en validación.
- Investigación en interpretabilidad: analizar qué capas (10, 15, 20, 25, 30) contienen más señal sobre la veracidad de una mención, comparando la cabeza raw con la de contraste.
- Benchmarking de modelos multimodales: aplicar la sonda como métrica auxiliar en comparativas de LLaVA-1.5-13B frente a otras variantes, siempre que se respete el perfil de modelo.
- Detección de alucinaciones en dominios externos: emplear los umbrales congelados de COCO para evaluar zero-shot en AMBER o POPE-Adversarial y estimar la degradación del detector fuera de distribución.
- Control de calidad en datasets sintéticos: filtrar pares (imagen, objeto) generados automáticamente antes de incorporarlos a un corpus de entrenamiento o evaluación.
- Reproducción de experimentos: reentrenar la sonda con las tres semillas y verificar la estabilidad de las métricas (AUROC, AUPRC, F1) frente a los valores publicados.

## Benchmarks y rendimiento

Resultados publicados en la model card, media +/- desviación estándar sobre las tres semillas (0, 42, 1337):

| Conjunto | n | Positivos | AUROC | AUPRC | ACC | F1 |
|---|---|---|---|---|---|---|
| COCO test holdout (mention view) | 13.787 | 16,19 % | 0,9561 +/- 0,0024 | 0,8052 +/- 0,0117 | 0,9081 +/- 0,0051 | 0,7474 +/- 0,0075 |
| AMBER (zero-shot estricto) | 2.367 filas / 977 imágenes | 5,37 % | 0,8878 +/- 0,0178 | 0,3102 +/- 0,0764 | 0,8407 +/- 0,0387 | 0,3539 +/- 0,0549 |
| POPE-Adversarial (zero-shot) | 3.000 | 18,9 % | 0,7995 +/- 0,0060 | 0,5253 +/- 0,0036 | No disponible | No disponible |

Umbral de mejor F1 en validación por semilla: 0,59176 (semilla 0), 0,66603 (semilla 42) y 0,72769 (semilla 1337). En AMBER, el universo de objetos es el conjunto etiquetado por humanos `(image, noun)`; los sustantivos que menciona el modelo de 13B sin etiqueta AMBER no se puntúan (2.367 de 3.350 pares candidatos coinciden).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para la sonda; el modelo base LLaVA-1.5-13B requiere aproximadamente 26-28 GB en FP16, y la sonda añade un coste marginal al operar sobre activaciones ya calculadas.
- GPU recomendadas: A100 40 GB u 80 GB, H100 para el modelo base en FP16; la sonda en sí es lineal y puede ejecutarse en CPU una vez extraídas las características.
- Cabe en GPU de consumo: el modelo base de 13B en cuantización de 4 bits podría caber en RTX 3090/4090 (24 GB), aunque no se documentan cuantizaciones para este artefacto.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el flujo previsto es la extracción de características con el modelo base y la aplicación de la sonda sobre la caché.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Contexto | Métrica principal | Licencia |
|---|---|---|---|---|---|
| Ours-Probe (este) | Sonda de alucinación | LLaVA-1.5-13B | No disponible | AUROC 0,9561 en COCO holdout | No disponible |
| Ours-Probe 7B (referencia en la model card) | Sonda de alucinación | LLaVA-1.5-7B | No disponible | No disponible en la información | No disponible |
| TruthPrInt (capa 20) | Referencia interna del propio proyecto | LLaVA-1.5-13B | No disponible | No disponible en la información | No disponible |

No se dispone de datos de benchmarks de alternativas externas en la información proporcionada; la comparativa con otros detectores de alucinación publicados no está disponible.

## Limitaciones y advertencias

- No es intercambiable con la versión de 7B: características, geometría y umbrales son específicos del modelo de 13B.
- Los umbrales están calibrados en validación de COCO y congelados; aplicarlos con un modo distinto (raw frente a contraste) invalida su uso.
- El rendimiento cae fuera de distribución: F1 de 0,3539 en AMBER frente a 0,7474 en COCO holdout, con alta varianza entre semillas (desviación de 0,0549).
- En AMBER solo se puntúan los pares con etiqueta humana; los sustantivos sin etiqueta quedan fuera de la evaluación (2.367 de 3.350 pares).
- Las tres semillas son independientes y no deben combinarse en ensemble.
- Antes de usar los artefactos hay que comparar `metadata/model_profile.json` con `model_workflow.sh show-profile`; una discrepancia obliga a reconstruir la caché.
- El corpus de subtítulos está generado por el propio modelo de 13B, lo que puede introducir sesgos del modelo base en el entrenamiento de la sonda.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Riesgo de alucinación del propio detector: no se documentan tasas de falsos positivos y negativos por separado más allá de ACC y F1.
- Sin soporte declarado de idiomas distintos del inglés ni de cuantizaciones para despliegue ligero.

## Enlaces

- Hugging Face: https://huggingface.co/ToiTenBao/ours-probe-coco-llava15-13b
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-13b-hf
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
