# skala3-telescope/jupeter-kv-injection

## Resumen

jupeter-kv-injection es un checkpoint experimental de investigación desarrollado por skala3-telescope que adapta el modelo base kakaocorp/kanana-1.5-2.1b-base (2.100 millones de parámetros, coreano) mediante inyección de memoria KV multimodal tabla-texto. El objetivo es predecir, a partir de datos financieros tabulares y texto de informes previos, qué tipo de evidencia y qué ángulo temático abordará un informe de analista bursátil, además de señalar las celdas y fragmentos de texto que sustentan esa predicción.

La innovación técnica principal es un codificador de conjuntos que lee cada fila de datos original como una celda y construye una memoria que se inyecta como claves y valores (K·V) con compuertas en las capas superiores de atención del LLM. El repositorio no contiene los pesos originales de Kanana: solo los componentes entrenados (LoRA r=16 en q·k·v·o de todas las capas, codificador de ítems, proyector y compuertas KV, y cabezas de salida). El checkpoint final es `d7/` (23 MB de parámetros entrenables en bf16), que implementa la especificación de entrada/salida `PredictionInput` → `PredictionOutput` versión 1.0.

Es relevante ahora porque explora una arquitectura híbrida poco común (memoria estructurada inyectada en atención de un LLM pequeño) aplicada a un dominio vertical concreto (análisis financiero en coreano), y publica resultados honestos frente a una línea base simple de TF-IDF + GBDT, incluyendo limitaciones explícitas sobre la transferencia de información de la memoria al LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Kanana 1.5 2.1B) + inyección de memoria KV tabla-texto con compuertas en capas superiores; LoRA r=16 en q·k·v·o de todas las capas |
| Parametros totales | 2.100 millones (modelo base); componentes entrenados: 23 MB en bf16 (d7) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (se mencionan 384 tokens de texto reciente y hasta 512 celdas de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko) |
| Licencia | no disponible |
| Formato de pesos | `trainable.pt` (diccionario `{nombre_parametro: tensor bf16}`), cargado con `load_state_dict(..., strict=False)` sobre el modelo `D5`/`D7` |

## Arquitectura y entrenamiento

El modelo parte de Kanana 1.5 2.1B (kakaocorp) y le añade un mecanismo de inyección KV multimodal tabla-texto: un codificador de conjuntos lee cada fila de datos original como una celda (tupla de origen, nombre de columna, valor, antigüedad en días/trimestres, item_id) y genera una memoria; esa memoria se inyecta como K y V con compuertas en la atención de las capas superiores del LLM. La adaptación del LLM se hace con LoRA r=16 sobre q·k·v·o en todas las capas. Los embeddings de nombres de columna y texto se calculan con `skala3-telescope/kf_deberta_ft-finale` (v2.1).

El entrenamiento usa 42.124 informes de analista (conjuntos test de 5.157 y holdout de 1.752), una época y una única semilla. La entrada sigue la especificación 1.0: datos financieros de 16 cuentas × hasta 12 trimestres, 5 indicadores de resultados provisionales, hasta 96 fragmentos de informes previos/IR/noticias, 12 derivadas de precio, y opcionalmente casa de bolsa, informe previo de la misma casa y sector. Durante el entrenamiento se eliminan aleatoriamente entradas opcionales para que el modelo funcione en condiciones de servicio sin ellas. El conjunto de datos (`skala3-telescope/Jupeter-data-v0`) es privado. No se documenta RLHF ni DPO.

## Capacidades

- Predicción de tipo de evidencia (11 clases con probabilidad) y ángulo temático de un informe de analista.
- Recomendación de inversión (BUY/HOLD/SELL) y dirección del precio objetivo.
- Predicción de sorpresa de resultados y ajuste de estimaciones.
- Generación de pesos de palabras clave de agenda (agenda keywords).
- Mapa de calor de celdas financieras y selección de celdas y fragmentos de texto como evidencia (Hit@10 de 0,926 en test).
- Funcionamiento con entradas parciales: sin casa de bolsa, sin informe previo, sin datos de precio y con modo de ángulo AUTO.
- Procesamiento de entradas estructuradas tabulares junto con texto no estructurado (informes, noticias, IR) en un único modelo.
- No es un modelo generativo de texto: la perplejidad se mantiene (28,75 → 29,06) pero no se recomienda su uso para generación.

## Casos de uso

- Asistencia a analistas de renta variable: dado el histórico financiero trimestral y los informes previos de una compañía, el modelo sugiere el tipo de evidencia y el ángulo temático que un informe nuevo abordaría, además de señalar las celdas financieras y fragmentos de texto más relevantes como soporte documental.
- Enrutado de cobertura temática: clasificar automáticamente qué temas (resultados, valoración, sector, eventos corporativos) son más probables en la próxima publicación de una casa de bolsa, usando las probabilidades de las 11 clases de evidencia.
- Extracción de evidencia para revisión humana: el Hit@10 de 0,926 en la selección de celdas y fragmentos permite construir un panel de "fuentes citadas" que un analista revisa antes de redactar, reduciendo el tiempo de búsqueda en tablas de 16 cuentas × 12 trimestres.
- Investigación sobre arquitecturas de memoria estructurada: el checkpoint sirve como banco de pruebas reproducible (código de entrenamiento, evaluación y línea base incluidos) para estudiar la inyección KV de datos tabulares en LLMs pequeños.
- Priorización de agendas en salas de análisis: generar pesos de palabras clave de agenda (precisión@3 de 0,436 en test) para orientar la estructura de un informe o una nota rápida.
- Señal auxiliar de sentimiento de recomendación: la salida de inversión (BUY/HOLD/SELL, F1 de 0,345 en test) puede usarse como característica adicional en modelos de scoring, siempre con supervisión humana por su fiabilidad limitada.
- Evaluación comparativa de líneas base: el repositorio incluye una línea base TF-IDF + GBDT con la misma entrada y etiquetas, útil para medir si una arquitectura con memoria KV aporta valor frente a métodos clásicos en tareas tabulares-textuales.

## Benchmarks y rendimiento

Resultados D7 (test 5.157 / holdout 1.752, 42.124 informes, 1 época, 1 semilla). La línea base "simple" es TF-IDF + GBDT + media de ángulo con la misma entrada y etiquetas.

| Métrica (test / holdout) | D7 full | Simple full | D7 no_angle | Simple no_angle | D7 service_now | Simple service_now |
|---|---|---|---|---|---|---|
| AUC tipo de evidencia | 0,757 / 0,754 | 0,755 / 0,751 | 0,731 / 0,727 | 0,725 / 0,717 | 0,685 / 0,687 | 0,694 / 0,693 |
| AUC tema nuevo | 0,749 / 0,746 | 0,744 / 0,747 | 0,724 / 0,722 | 0,722 / 0,720 | 0,685 / 0,685 | 0,694 / 0,702 |
| F1 juicio de resultados | 0,463 / 0,442 | 0,466 / 0,479 | 0,449 / 0,426 | no disponible | 0,403 / 0,383 | 0,398 / 0,390 |
| F1 dirección precio objetivo | 0,433 / 0,363 | 0,712 / 0,692 | 0,432 / 0,357 | no disponible | 0,421 / 0,370 | 0,372 / 0,348 |
| F1 recomendación | 0,345 / 0,341 | 0,366 / 0,395 | no disponible | no disponible | 0,350 / 0,337 | 0,324 / 0,319 |
| MAE retorno precio objetivo (constante) | 0,164 (0,143) / 0,182 (0,142) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Hit@10 evidencia | 0,926 / 0,900 | no disponible | no disponible | no disponible | 0,915 / 0,897 | no disponible |
| Precisión@3 palabras clave | 0,436 (0,406) / 0,459 (0,423) | no disponible | no disponible | no disponible | 0,436 / 0,465 | no disponible |

Resultados D5 (test 5.157 / holdout 1.752, 1 época, 1 semilla) para comparación interna:

| Métrica (test) | Simple | d5-base | d5 | d5lm0 |
|---|---|---|---|---|
| AUC tipo de evidencia | 0,773 | 0,740 | 0,728 | 0,734 |
| AUC tema nuevo | 0,746 | 0,722 | 0,715 | 0,717 |
| F1 juicio de resultados | 0,457 | 0,403 | 0,462 | 0,415 |
| F1 ajuste de estimaciones | 0,406 | 0,335 | 0,335 | 0,344 |
| F1 cambio de precio objetivo | 0,616 | 0,401 | 0,413 | 0,385 |
| Hit@10 evidencia | no disponible | 0,835 | 0,836 | 0,835 |
| Perplejidad texto general (25,8 antes) | no disponible | 26,9 | 1.302 | 25,8 |

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; con un LLM base de 2.100 millones de parámetros en bf16 se requiere aproximadamente 4-5 GB solo para el LLM, más el codificador de ítems y el modelo de embeddings v2.1 (no cuantificado).
- GPU recomendadas: no disponible. El autor indica que funciona en bf16 si hay GPU disponible.
- GPU de consumo: no confirmado; por tamaño del modelo base es plausible en GPUs de 8-16 GB, pero el repositorio no lo documenta.
- Opciones de despliegue: el repositorio proporciona `D7Predictor` (`code/d7/predict.py`) como servicio de inferencia; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Dependencias: `torch`, `transformers==4.57.1`, `pydantic>=2`, `numpy<2`, `pandas`, `sentencepiece`.

## Comparativa con modelos similares

No se han publicado comparativas frente a modelos de la misma categoría (sistemas de extracción de evidencia financiera o modelos de análisis de informes en coreano) en la información disponible. La única comparación documentada es frente a la línea base simple TF-IDF + GBDT incluida en el propio repositorio, con resultados mixtos: D7 supera a la línea base en AUC de tipo de evidencia y tema nuevo en condiciones full y no_angle (diferencias de 0,002 a 0,006, posiblemente ruido con una sola semilla), pero queda por debajo en dirección de precio objetivo (0,433 frente a 0,712), recomendación (0,345 frente a 0,366) y en condiciones de servicio (AUC 0,685 frente a 0,694).

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jupeter-kv-injection (d7) | 2.100 M base + 23 MB entrenables | no disponible | Ver tabla de benchmarks | no disponible | Hugging Face (skala3-telescope) |
| Línea base simple (TF-IDF + GBDT) | no aplica | no aplica | Ver tabla de benchmarks | no disponible | Código en el repositorio |
| kakaocorp/kanana-1.5-2.1b-base | 2.100 M | no disponible | no disponible | no disponible | Hugging Face |
| skala3-telescope/kf_deberta_ft-finale (v2.1) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Una sola semilla de entrenamiento: las diferencias de 0,01 o menos pueden ser ruido estadístico.
- Las etiquetas de evidencia son "débiles" (coincidencia numérica + similitud de frases, precisión de muestra aproximada de 0,88), lo que introduce ruido en la supervisión.
- La perspectiva de eventos corporativos es la más débil, porque el texto de los comunicados de hechos relevantes no está en la entrada.
- La compuerta de memoria KV de D7 permanece pequeña tras el entrenamiento (0,02-0,08): eliminar bloques de entrada (informe previo, noticias, IR, precio, financieros) apenas cambia el AUC de tema y el F1 de dirección de precio objetivo. La información de la memoria apenas llega a la salida a través del LLM. La selección de evidencia que lee directamente la memoria sí cae de 0,93 a 0,66 al quitar los datos financieros.
- Las proporciones de ángulo de D7 se calcularon en entrenamiento a partir del cuerpo del propio informe, por lo que los resultados con ángulo especificado pueden contener fuga de información.
- La dirección de precio objetivo no aprovecha el precio objetivo previo de la misma casa de bolsa (puntuación similar en full y en servicio, muy por debajo de la línea base).
- El error de retorno de precio objetivo es mayor que predecir siempre la mediana: la salida no es utilizable.
- El checkpoint `d5` destruye la capacidad lingüística (perplejidad 1.302); no debe usarse para generación. D7 mantiene la perplejidad (28,75 → 29,06).
- El repositorio no contiene los pesos originales de Kanana; es necesario descargar el modelo base y el modelo de embeddings v2.1 desde Hugging Face.
- El conjunto de datos de entrenamiento es privado, lo que dificulta la reproducción completa.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Modelo experimental de investigación, no un modelo de producción en servicio.

## Enlaces

- Hugging Face: https://huggingface.co/skala3-telescope/jupeter-kv-injection
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-2.1b-base
- Modelo de embeddings v2.1: https://huggingface.co/skala3-telescope/kf_deberta_ft-finale
- Conjunto de datos (privado, referenciado en la model card): skala3-telescope/Jupeter-data-v0
