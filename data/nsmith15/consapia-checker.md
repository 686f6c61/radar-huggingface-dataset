# Nsmith15/consapia-checker

## Resumen

Consapia checker es un modelo de clasificación de texto obtenido mediante ajuste fino (fine-tuning) de `cross-encoder/ms-marco-MiniLM-L6-v2`, un cross-encoder basado en BERT de tipo MiniLM. Lo desarrolla el usuario Nsmith15 y su propósito es concreto: verificar en el navegador si una fuente (un pasaje de texto) respalda lo que afirma una oración, es decir, una tarea de comprobación de apoyo o relevancia entre un par (oración, fuente). El modelo devuelve una única salida: una puntuación de relevancia o apoyo expresada como logit.

Su relevancia práctica reside en el formato de despliegue: se distribuye como archivos ONNX preparados para transformers.js, con una variante para WebGPU (`onnx/model.onnx`) y otra cuantizada a 8 bits para WASM (`onnx/model_quantized.onnx`). Esto permite ejecutar la inferencia íntegramente en el navegador del cliente, sin enviar datos a un servidor, algo útil para aplicaciones de verificación de respuestas en tiempo real.

El repositorio es pequeño (0,1 GB) y el modelo no registra descargas ni interacciones en el momento de la consulta. La model card reporta mejoras medibles en un conjunto de validación reservado: la exactitud pasa de 0,7626 a 0,8941 y la precisión por pares de 0,9056 a 0,9292 sobre 463 pares.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en BERT (MiniLM-L6), fine-tuning de `cross-encoder/ms-marco-MiniLM-L6-v2` |
| Parámetros totales | no disponible (el modelo base MiniLM-L6 tiene del orden de 22,7 M de parámetros; el dato exacto de este fine-tuning no se especifica) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base admite hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantización | FP32/ONNX estándar y cuantización a 8 bits (`model_quantized.onnx`, WASM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx` para WebGPU, `onnx/model_quantized.onnx` para WASM) |

## Arquitectura y entrenamiento

El modelo parte de `cross-encoder/ms-marco-MiniLM-L6-v2`, un cross-encoder que procesa conjuntamente el par de entradas (consulta y documento) y produce una puntuación de relevancia. La arquitectura subyacente es un transformer BERT de tamaño MiniLM con 6 capas, optimizado para baja latencia. Sobre esa base se realizó un ajuste fino supervisado para la tarea específica de Consapia: determinar si una fuente respalda una oración dada.

No se detallan en la información disponible el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco probables en un clasificador de este tipo). La evaluación se realizó sobre un conjunto reservado de 463 pares de preguntas nunca usadas en entrenamiento, con métricas de exactitud global y precisión por pares. El resultado principal es la mejora en exactitud de 0,7626 a 0,8941 y en precisión por pares de 0,9056 a 0,9292.

## Capacidades

- Clasificación de pares (oración, fuente) para determinar si la fuente respalda la afirmación.
- Salida de una puntuación de relevancia o apoyo como logit único.
- Inferencia en el navegador mediante transformers.js, con soporte para WebGPU y WASM.
- Ejecución local sin dependencia de servidor, adecuada para privacidad de datos.
- Cuantización a 8 bits para reducir requisitos de cómputo en entornos WASM.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Verificación de respuestas en aplicaciones educativas: el modelo comprueba si el material de referencia respalda la respuesta del estudiante, ejecutándose en el navegador sin exponer los datos.
- Asistentes de investigación con citas: valida que cada afirmación generada esté respaldada por el pasaje citado antes de mostrarla al usuario.
- Moderación de contenido basada en fuentes: comprueba si una afirmación de un usuario está respaldada por un documento de referencia aprobado.
- Sistemas de preguntas y respuestas con atribución: filtra respuestas candidatas que no tienen apoyo en las fuentes recuperadas.
- Herramientas de escritura asistida: señala frases que no se sostienen en las fuentes citadas por el autor.
- Despliegue edge o sin conexión: aplicaciones web progresivas que necesitan verificación de apoyo sin backend, gracias a los archivos ONNX cuantizados para WASM.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre un conjunto reservado de 463 pares:

| Métrica | Antes (modelo base) | Después (fine-tuning) |
|---|---|---|
| Exactitud (accuracy) | 0,7626 | 0,8941 |
| Precisión por pares (pairwise) | 0,9056 | 0,9292 |
| Pares evaluados | 463 | 463 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que la tarea no corresponde a esos conjuntos.

## Requisitos de hardware

- VRAM estimada: muy baja; el modelo base MiniLM-L6 ronda los 22,7 M de parámetros, por lo que en FP32 ocupa del orden de 90 MB y en 8 bits alrededor de 23 MB.
- GPU recomendadas: cualquier GPU integrada o dedicada es suficiente; el despliegue principal es en navegador con WebGPU.
- Cabe en GPU de consumo y en hardware integrado; la variante cuantizada está pensada para WASM en CPU.
- Opciones de despliegue: transformers.js en el navegador (WebGPU o WASM), y potencialmente ONNX Runtime en servidor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Consapia checker | no disponible (base MiniLM-L6) | no disponible | Clasificación de apoyo oración-fuente | Apache 2.0 | Hugging Face, ONNX para transformers.js |
| cross-encoder/ms-marco-MiniLM-L6-v2 | ~22,7 M | 512 tokens (modelo base) | Re-ranking de pasajes | Apache 2.0 | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L12-v2 | ~33,4 M | 512 tokens (modelo base) | Re-ranking de pasajes | Apache 2.0 | Hugging Face |

La comparación con alternativas de la misma categoría se limita al modelo base y a su variante de 12 capas, ya que no se dispone de datos de otros clasificadores de apoyo específicos en la información proporcionada.

## Limitaciones y advertencias

- El modelo no registra descargas ni validación externa; su adopción en producción requiere evaluación propia.
- Solo se evalúa sobre 463 pares reservados; la generalización a otros dominios no está demostrada.
- No se documentan los idiomas soportados; probablemente herede el sesgo hacia el inglés del modelo base, pero no está confirmado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos o negativos en la clasificación de apoyo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de ajuste fino.
- La longitud máxima de entrada no se especifica; el modelo base admite 512 tokens, por lo que pasajes más largos requerirán truncamiento.
- No hay información sobre sesgos demográficos o de dominio del conjunto de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nsmith15/consapia-checker
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
