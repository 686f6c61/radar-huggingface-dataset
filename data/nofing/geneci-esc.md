# Nofing/geneci-esc

## Resumen

GenECI-esc es un modelo de clasificación de pares de eventos para la tarea de identificación de causalidad entre eventos (event causality identification), desarrollado por el usuario Nofing como una reproducción independiente del trabajo GenECI sobre el corpus EventStoryLine v0.9. Se trata de un fine-tuning de google-t5/t5-base (aproximadamente 220 millones de parámetros) entrenado para determinar si dos menciones de eventos dentro de un mismo documento mantienen una relación causal, trabajando con pares de la misma frase.

El modelo no introduce arquitectura nueva: hereda el encoder-decoder estándar de T5-base y se especializa en una tarea de clasificación binaria sobre pares de eventos. Su relevancia es metodológica más que de producto: la model card documenta una discrepancia en los ficheros de evaluación liberados por los autores originales (faltan aproximadamente el 25 % de los pares negativos de oro) y publica resultados bajo dos configuraciones, `orig` y `fix`, lo que permite auditar cómo cambia el F1 según se corrija o no la evaluación.

El repositorio ocupa 5,9 GB e incluye pesos en fp16 por fold, predicciones y puntuaciones por época. No es un modelo de propósito general: no está pensado para generación de texto libre, sino para inferencia sobre pares de eventos en un pipeline de extracción de relaciones causales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5-base) |
| Parametros totales | ~220 millones (T5-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (T5-base admite hasta 512 tokens de entrada) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en fp16 (`best_fp16.pt`) |
| Idiomas soportados | no disponible (el corpus EventStoryLine es en ingles) |
| Licencia | no disponible; la model card indica que el repositorio de los autores originales no declara licencia |
| Formato de pesos | PyTorch state dict (`.pt`) en fp16, por fold |

## Arquitectura y entrenamiento

El modelo parte de google-t5/t5-base, un transformer encoder-decoder con aproximadamente 220 millones de parámetros. Sobre esa base se realiza un fine-tuning para la tarea de identificación de causalidad entre eventos, formulada como clasificación de pares de menciones de eventos que aparecen en la misma frase. El entrenamiento sigue el código del repositorio ManHieu/EventCausalityIdentification en el commit `1f4b1c1`, con semilla 1741 y los hiperparámetros definidos en `bash.sh`.

El procedimiento usa validación cruzada de 5 folds a nivel de documento sobre EventStoryLine v0.9 y selecciona la época final evaluando sobre los temas 37 y 41. Se distinguen dos fases: una fase MLE y una fase de RL, cuyos mejores pesos por fold se publican como `best_fp16.pt`. La model card advierte de que las puntuaciones se calcularon antes de convertir los pesos a media precisión, por lo que deben cargarse en un modelo en float32. La variante `fix` reordena cada par poniendo primero la mención más temprana y restaura el 25 % de pares negativos de oro ausentes en los ficheros de evaluación liberados; los pares de entrenamiento son idénticos en ambas variantes. Solo se ejecutó una semilla por versión, por lo que las diferencias reportadas no deben considerarse firmes.

## Capacidades

- Clasificación binaria de causalidad entre pares de menciones de eventos en la misma frase.
- Inferencia sobre pares de eventos dentro de un documento, con predicción de relación causal o no causal.
- Procesamiento de texto en inglés, dado el corpus de evaluación utilizado (no se declara soporte multilingüe).
- Integración en pipelines de extracción de relaciones causales sobre documentos anotados.
- Reproducción experimental: el repositorio incluye predicciones por par (`pred_gold`), puntuaciones por época y métricas por fold para auditoría.
- No se declara soporte de tool calling, function calling, agentes, modo de razonamiento extendido, visión ni audio.

## Casos de uso

- Auditoría de resultados publicados: comparar las predicciones del modelo con las del artículo original sobre EventStoryLine v0.9 para verificar el impacto de los pares negativos ausentes en los ficheros de evaluación liberados.
- Extracción de cadenas causales en informes: aplicar el modelo sobre pares de eventos de la misma frase en documentos anotados para construir grafos de causalidad en dominios como análisis de incidentes o informes técnicos.
- Investigación en procesamiento de lenguaje natural: usar el modelo como línea base reproducible (semilla y commit fijados) para comparar nuevas arquitecturas en identificación de causalidad de eventos.
- Análisis de narrativas y noticias: detectar relaciones causa-efecto entre eventos dentro de una misma frase en corpus periodísticos en inglés, como paso previo a resúmenes causales.
- Validación de anotaciones: emplear el clasificador como segunda opinión para marcar pares anotados como causales que el modelo considere no causales, priorizando revisión humana.
- Docencia y experimentación: servir de ejemplo completo de fine-tuning de T5-base con validación cruzada por documento, selección de época por temas y publicación de artefactos de evaluación.

## Benchmarks y rendimiento

Resultados reportados en la model card (F1, media de 5 folds, una semilla por versión):

| Configuracion | Conjunto de test | F1 |
|---|---|---:|
| Paper (autores originales) | released | 58,8 |
| `orig` | released (7.145 pares) | 60,8 |
| `fix` | all (8.999 pares) | 59,3 |
| `fix` | released (7.145 pares) | 62,7 |

La model card advierte de que las diferencias entre versiones no son firmes al haberse ejecutado una sola semilla por configuración. No se publican resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB en fp16 para los pesos de T5-base (~220 M de parámetros), más memoria para activaciones y el lote; el repositorio completo ocupa 5,9 GB por incluir pesos y artefactos de los 5 folds.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia en fp16; para entrenamiento o lotes grandes se recomienda una GPU de 16 GB o superior (RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en GTX 1660, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: los pesos se publican como state dict de PyTorch (`.pt`), por lo que la carga directa requiere un script de PyTorch/Transformers; no se proporcionan pesos en GGUF ni formatos para llama.cpp u Ollama. El despliegue con vLLM o TGI no está documentado para este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GenECI-esc (este modelo) | ~220 M (T5-base) | no disponible | Identificacion de causalidad entre eventos | no disponible | Hugging Face, pesos `.pt` por fold |
| google-t5/t5-base | ~220 M | 512 tokens | Modelo base multiuso | Apache 2.0 | Hugging Face, safetensors/PyTorch |
| GenECI original (repositorio de los autores) | ~220 M (T5-base) | no disponible | Identificacion de causalidad entre eventos | no declarada | Repositorio GitHub ManHieu/EventCausalityIdentification |

No se dispone de datos de benchmarks de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Restricción de dominio: el modelo solo clasifica pares de eventos dentro de la misma frase; no modela relaciones causales entre frases ni documentos completos.
- Idioma: entrenado y evaluado sobre EventStoryLine, corpus en inglés; el comportamiento en castellano no está documentado.
- Evaluación con una sola semilla por versión: las diferencias de F1 entre `orig` y `fix` no son estadísticamente firmes según la propia model card.
- Licencia no disponible: la model card indica que el repositorio de los autores originales no declara licencia, lo que impide asumir permisos de uso comercial.
- Riesgo de alucinación: al ser un clasificador binario sobre pares anotados, no genera texto; el riesgo se traslada a falsos positivos causales en el pipeline que lo integre.
- Pesos en fp16 con puntuaciones calculadas en float32: deben cargarse en un modelo en float32 para reproducir exactamente los resultados.
- Repositorio de 5,9 GB con artefactos de 5 folds: no es un paquete ligero de despliegue.
- Sin pipeline declarado en Hugging Face: la inferencia requiere código propio basado en el repositorio de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/Nofing/geneci-esc
- Código de referencia: https://github.com/ManHieu/EventCausalityIdentification (commit `1f4b1c1`)
- Modelo base: https://huggingface.co/google-t5/t5-base
