# Nofing/ilif-esc

## Resumen

iLIF-esc es un modelo de clasificación de pares de eventos para la tarea de identificación de causalidad entre eventos (event causality identification) sobre el conjunto de datos EventStoryLine v0.9, en su variante "existence". Se trata de un fine-tuning de BERT-base-uncased realizado por el usuario Nofing, no por los autores originales del método iLIF, con el objetivo de reproducir y auditar los resultados publicados del paper de referencia.

El modelo resuelve un problema concreto: determinar si un par de eventos mencionados en un documento tiene una relación causal. La aportación principal de este repositorio no es el rendimiento bruto, sino la evidencia de una discrepancia reproducible: al corregir el orden de los pares en la caché de datos liberada por los autores (donde todo par escrito con la mención posterior primero se marcaba como causal), la puntuación F1 cae de 72,0 a 61,2 en pares intra-documento y de 58,5 a 43,5 en pares inter-documento.

Es relevante ahora porque documenta un caso de fuga de etiquetas en un benchmark de causalidad de eventos, con artefactos de pesos, predicciones por época y métricas recalculadas para que otros investigadores puedan verificar el hallazgo. La arquitectura subyacente es BERT-base (encoder transformer de 12 capas), con 5 folds de documentos y semilla 209.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (encoder transformer, 12 capas) |
| Parametros totales | ~110 millones (bert-base-uncased) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT-base) |
| Tipos de cuantizacion | pesos liberados en fp16 (`fold<k>_best_fp16.pt`); se recomienda cargar en un modelo float32 |
| Idiomas soportados | inglés (bert-base-uncased) |
| Licencia | no disponible (el repositorio de los autores originales no declara licencia) |
| Formato de pesos | PyTorch state dict (`.pt`), más JSON de predicciones |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `google-bert/bert-base-uncased` sobre la tarea de identificación de causalidad entre eventos de EventStoryLine v0.9 (variante existence). El entrenamiento sigue el código de `LchengC/iLIF` en el commit `d89b026`, usando la caché `data/database/exist`, semilla 209, 30 épocas y validación cruzada de 5 folds por documento, con selección de época basada en los temas 37 y 41.

La innovación técnica del repositorio es de tipo metodológico y de auditoría, no arquitectónico. En la caché liberada por los autores, todo par escrito con la mención posterior primero se etiqueta como causal. La variante `fix` reordena esos pares según el orden del texto (2.674 pares de entrenamiento y 193 de desarrollo afectados) y reentrena sin cambiar nada más. El resultado es una caída sustancial de F1, lo que sugiere que el modelo `orig` explota un artefacto de orden en lugar de aprender causalidad genuina. Se incluyen además predicciones de test de todas las épocas y un `recomputed.json` con las métricas recalculadas a partir de esas predicciones.

## Capacidades

- Clasificación binaria de causalidad para pares de eventos en documentos en inglés (tarea específica de event causality identification).
- Salida por par: identificadores de documento, índices del par de eventos y tupla `[gold, prediction]`.
- Evaluación en dos regímenes: pares intra-documento e inter-documento.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multimodales: es un clasificador discriminativo.
- Capacidad multilingüe limitada al inglés, heredada de `bert-base-uncased`.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Auditoría de benchmarks de causalidad: comparar las métricas de `orig` y `fix` para cuantificar el impacto de la fuga de etiquetas por orden de mención en EventStoryLine y en benchmarks derivados.
- Reproducibilidad de investigación: cargar `fold<k>_best_fp16.pt` en un modelo float32 y recalcular las métricas con `recomputed.json` para verificar los resultados del paper original (F1 medio de 5 folds: 62,5 en el paper frente a 62,3 en `orig` y 48,6 en `fix`).
- Análisis de sesgo por posición: usar las predicciones por época y por fold para estudiar si el modelo aprende atajos basados en el orden textual de las menciones.
- Detección de causalidad en narrativas: aplicación directa sobre documentos en inglés donde se quiera etiquetar pares de eventos como causales o no causales, siempre que se asuma la limitación de rendimiento tras la corrección (`fix`).
- Docencia y formación en evaluación de modelos: ejemplo didáctico de cómo una fuga de etiquetas infla métricas y de cómo diseñar un experimento controlado para aislarla.
- Punto de partida para reentrenamientos: el pipeline y la caché corregida permiten reentrenar BERT-base con otros hiperparámetros o arquitecturas encoder para comparar sobre datos sin el artefacto de orden.
- Filtrado previo en pipelines de extracción de eventos: como clasificador auxiliar de bajo coste (~110 M de parámetros) para descartar pares no causales antes de etapas más caras.

## Benchmarks y rendimiento

Resultados de F1 (media de 5 folds) reportados en la model card:

| Version | intra | inter | all |
|---|---:|---:|---:|
| Paper | 71,2 | 59,1 | 62,5 |
| `orig` | 72,0 | 58,5 | 62,3 |
| `fix` | 61,2 | 43,5 | 48,6 |

La diferencia entre `orig` y `fix` se debe únicamente al reordenamiento de 2.674 pares de entrenamiento y 193 de desarrollo en los que la mención posterior aparecía primero. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que la tarea no corresponde a esos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp16 para los ~110 M de parámetros de BERT-base, más el overhead de activaciones según la longitud de secuencia (hasta 512 tokens).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1060, RTX 2060, RTX 3060, RTX 4090, etc.
- Opciones de despliegue: PyTorch nativo (los pesos son state dicts `.pt`), Hugging Face Transformers cargando la arquitectura `bert-base-uncased`, y exportación a ONNX o TorchScript para servir. No se proporcionan pesos en GGUF ni formato llama.cpp porque no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iLIF-esc (este) | ~110 M (BERT-base) | 512 tokens | Clasificación de causalidad entre eventos (EventStoryLine v0.9) | no disponible | Hugging Face (`Nofing/ilif-esc`) |
| iLIF original (`LchengC/iLIF`) | ~110 M (BERT-base) | 512 tokens | Misma tarea, implementación de referencia | no disponible (el repo no declara licencia) | GitHub |
| `google-bert/bert-base-uncased` | ~110 M | 512 tokens | Modelo base preentrenado, sin fine-tuning para causalidad | Apache 2.0 | Hugging Face |
| RoBERTa-base (referencia general) | ~125 M | 512 tokens | Modelo base encoder, sin fine-tuning para esta tarea | MIT | Hugging Face |

La comparativa se limita a arquitecturas encoder de tamaño similar porque no se dispone de otros fine-tunings publicados para esta tarea exacta en la información proporcionada.

## Limitaciones y advertencias

- El modelo `fix` obtiene un F1 de 48,6 global, muy inferior al 62,5 del paper; no debe usarse como referencia de rendimiento de estado del arte.
- La variante `orig` reproduce las métricas del paper pero explota un artefacto de orden en la caché de datos; sus predicciones no deben interpretarse como causalidad genuina.
- Los pesos están en fp16 y las puntuaciones se calcularon antes de la conversión; es necesario cargarlos en un modelo float32 para reproducir los números.
- El repositorio no incluye texto del dataset; solo pesos y predicciones.
- La licencia no está declarada ni en este repositorio ni en el repositorio de los autores, lo que impide asumir uso comercial libre.
- Solo inglés; no hay soporte multilingüe.
- Es un clasificador discriminativo: no genera texto, no soporta tool calling ni agentes.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones espurias por atajos aprendidos del orden textual.
- El modelo fue entrenado con una semilla y una configuración concretas (semilla 209, 30 épocas); no hay evidencia de robustez más allá de esa configuración.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Nofing/ilif-esc
- Repositorio del código original iLIF: https://github.com/LchengC/iLIF
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
