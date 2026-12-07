# yahuqiao/swedish-grammaticality-kbbert

## Resumen

El modelo `yahuqiao/swedish-grammaticality-kbbert` es un ajuste fino de `KBLab/bert-base-swedish-cased` diseñado para asignar una puntuación de corrección gramatical en el rango [0, 1] a oraciones en sueco. Lo desarrolla el usuario yahuqiao en el contexto de una asignación de máster de AI Sweden sobre puntuación de gramaticalidad en sueco, y se publica como la "run 2" del proyecto (`02_graded_pairs_seed0`).

Arquitectónicamente es un transformer BERT base con 124.691.713 parámetros totales, entrenado con un objetivo de regresión (MSE entre la sigmoide del logit y una etiqueta continua de 0 a 1). No es un modelo generativo ni un corrector: es un clasificador de regresión escalar que puntúa oraciones suecas según su grado de corrección gramatical.

Su relevancia es acotada pero concreta: cubre una tarea de evaluación lingüística en sueco (un idioma con menos recursos que el inglés) y publica tanto el modelo como el conjunto de datos de entrenamiento y las métricas de evaluación. Con 53 descargas y 0 likes en el momento de la consulta, es un artefacto de investigación más que un modelo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder), clasificación de secuencias con cabeza de regresión escalar |
| Parámetros totales | 124.691.713 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_length de entrenamiento e inferencia) |
| Tipos de cuantización | no disponible (repo solo con safetensors fp32/fp16) |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache-2.0 (modelo); datos de entrenamiento con licencias separadas (DaLAJ CC BY 4.0; ScaLA-sv / UD Swedish-Talbanken CC BY-SA 4.0) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `KBLab/bert-base-swedish-cased`, un BERT base entrenado específicamente para sueco con casing preservado. Sobre él se añade una cabeza de clasificación de secuencias que produce un único logit; la puntuación final se obtiene aplicando sigmoide y recortando a [0, 1]. El objetivo de entrenamiento es MSE entre `sigmoid(logit)` y la etiqueta objetivo, y la inferencia usa la misma transformación.

Los datos de entrenamiento (30.912 filas en `train.jsonl`) combinan cuatro fuentes: pares correcto/incorrecto de DaLAJ-GED-Superlim 2.0 (4.368 correctos y 12.431 incorrectos por paste-back), ScaLA-sv (7.153), base sintética derivada de COCTAILL (3.158) y ediciones sintéticas de 1 a 3 errores sobre oraciones de COCTAILL (3.802). Las etiquetas siguen una escala graduada: correcto 0,95; 1 error 0,40; 2 errores 0,20; 3 errores 0,10. Las ediciones sintéticas aplican reglas cerradas (forma definida, en/ett, concordancia adjetival, adjetivo débil, modal + presente, pronombre objeto tras preposición, V2 tras adverbio antepuesto). Hay un split de desarrollo (`dev_pairs.jsonl`, 1.563 filas) con grupos por oración correcta que nunca se cruzan con train, y un split de validación de 478 filas del toy train oficial usado para seleccionar checkpoint.

El entrenamiento fue de 3 épocas, learning rate 2e-5, batch size 16, max length 256, precisión fp16, semilla 0, sobre una Colab Tesla T4, con un tiempo de pared de 573,2 s. El mejor checkpoint se eligió por MSE de validación mínimo (0,0274 en la época 2,59, paso 5000). No se menciona RLHF, DPO ni decodificación especulativa; es un ajuste supervisado estándar.

## Capacidades

- Puntuación de gramaticalidad en sueco: devuelve un escalar en [0, 1] por oración, donde valores altos indican mayor corrección.
- Detección implícita de errores gramaticales y léxicos en sueco, incluyendo concordancia, forma definida, uso de en/ett, orden V2 y pronombres.
- Análisis de errores en textos de aprendices y en errores sintéticos controlados.
- Procesamiento por lotes vía `predict.py` (entrada JSONL `{"id", "text"}`, salida JSONL `{"id", "score"}`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Multilingüe: no; está especializado en sueco.
- Capacidad generativa: no; es un clasificador de regresión, no genera texto.

## Casos de uso

- Evaluación automática de ejercicios de sueco como lengua extranjera: el modelo puntúa oraciones de aprendices en una escala continua, útil para dar retroalimentación graduada en lugar de una etiqueta binaria correcto/incorrecto.
- Filtrado de corpus suecos: puntuar grandes volúmenes de texto para descartar oraciones mal formadas antes de usarlas en entrenamiento de otros modelos, aprovechando el throughput de 253 muestras/min en T4.
- Investigación en lingüística computacional: analizar qué tipos de error penaliza más el modelo comparando puntuaciones entre pares mínimos, gracias a que el dataset de entrenamiento está publicado y es reproducible.
- Detección de errores en pipelines de generación aumentada (RAG): pasar las respuestas generadas en sueco por este scorer para marcar candidatas gramaticalmente sospechosas antes de mostrarlas.
- Control de calidad en traducción automática hacia sueco: puntuar las hipótesis de un sistema de MT y priorizar las que superan un umbral de gramaticalidad.
- Benchmark interno de correctores ortográficos y gramaticales en sueco: usar el scorer como métrica auxiliar continua para comparar versiones de un corrector.
- Anotación asistida: pre-puntuar oraciones para que anotadores humanos revisen primero las de menor score, reduciendo el coste de revisión manual.

## Benchmarks y rendimiento

Evaluación sobre el toy test oficial de 120 ejemplos, medida con el `evaluate.py` de partida (incluye carga del modelo):

| Hardware | Spearman | ROC-AUC | Tiempo (s) | Muestras/min |
|---|---:|---:|---:|---:|
| Colab Tesla T4 | 0,842 | 0,976 | 28,5 | 253 |
| Colab CPU (Intel Xeon @ 2,00 GHz, 2 núcleos; 4 hilos en `predict.py`) | 0,842 | 0,976 | 46,8 | 154 |
| VM Intel Xeon de 8 núcleos, carga desde Hub tras caché limpia | 0,842 | 0,976 | no disponible en el extracto | no disponible |

MSE de validación del mejor checkpoint: 0,0274 (época 2,59). No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (124,7 M de parámetros) y unos 0,25 GB en fp16; con overhead de activaciones para batch pequeño, menos de 1 GB en la práctica.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; probado en Tesla T4. Funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema.
- Cabe holgadamente en GPU de consumo e incluso en CPU: 46,8 s para 120 ejemplos en una CPU de 2 núcleos.
- Opciones de despliegue: `transformers` (probado), `predict.py` incluido; compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, aunque al ser un BERT estándar debería funcionar con TGI y con `optimum` para ONNX.
- Latencia y throughput: 253 muestras/min en T4 y 154 muestras/min en CPU de 2 núcleos, medidos con carga de modelo incluida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| yahuqiao/swedish-grammaticality-kbbert | 124,7 M | 256 | Puntuación de gramaticalidad en sueco | Apache-2.0 | Hugging Face |
| KBLab/bert-base-swedish-cased | ~124 M | 512 (BERT base) | Modelo base de representaciones en sueco | CC0-1.0 | Hugging Face |
| KBLab/bert-base-swedish-cased con cabeza de clasificación (cualquier fine-tune) | ~124 M | 512 | Clasificación de secuencias en sueco | según fine-tune | Hugging Face |

No se dispone en la información proporcionada de modelos directamente comparables en la misma tarea (scoring de gramaticalidad en sueco), por lo que la comparativa se limita al modelo base y a fine-tunes genéricos sobre él. Los resultados de Spearman 0,842 y ROC-AUC 0,976 no se pueden contrastar con alternativas porque no hay cifras publicadas de otros modelos en el mismo toy test.

## Limitaciones y advertencias

- No es un asistente de escritura, ni un corrector de errores, ni un evaluador de alto riesgo (exámenes, inmigración). El dominio del test oculto es desconocido.
- Algunos errores etiquetados como tales (especialmente correcciones léxicas de DaLAJ o contextos sintéticos raros) pueden ser sueco aceptable, lo que introduce ruido en las puntuaciones.
- Contexto limitado a 256 tokens; oraciones más largas se truncan y pierden información.
- Solo sueco; no hay capacidades multilingües y el tokenizador rápido puede eliminar å/ä/ö, por lo que la model card recomienda `use_fast=False`.
- Riesgo de alucinación no aplica en sentido generativo (no genera texto), pero sí hay riesgo de puntuaciones mal calibradas fuera de la distribución de entrenamiento (textos formales, dialectales o muy coloquiales).
- Sesgos: el dataset se compone de material de libro de texto (COCTAILL), DaLAJ y ScaLA, lo que puede infrarepresentar registros coloquiales, dialectos o sueco de Finlandia.
- Licencia del modelo Apache-2.0, pero los datos de entrenamiento tienen licencias separadas (DaLAJ CC BY 4.0; ScaLA-sv / UD Swedish-Talbanken CC BY-SA 4.0); el uso comercial del modelo es posible, pero la redistribución de datos derivados debe respetar esas licencias.
- Es un artefacto de investigación con 53 descargas y 0 likes; no hay garantía de mantenimiento ni de soporte.
- El checkpoint se seleccionó sobre 478 filas del toy train, un conjunto pequeño; la varianza de la selección puede ser alta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yahuqiao/swedish-grammaticality-kbbert
- Dataset de entrenamiento: https://huggingface.co/datasets/yahuqiao/swedish-grammaticality-train
- Modelo base: https://huggingface.co/KBLab/bert-base-swedish-cased
- Referencia arXiv citada en los tags: https://arxiv.org/abs/2007.01658
- DaLAJ-GED-Superlim 2.0: https://huggingface.co/datasets/sprakbanken-se/superlim-2
- ScaLA-sv: https://huggingface.co/datasets/mteb/scala_sv_classification
