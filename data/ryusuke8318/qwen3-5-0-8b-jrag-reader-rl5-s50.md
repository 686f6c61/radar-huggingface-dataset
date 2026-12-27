# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl5-s50

## Resumen

El modelo Qwen3.5-0.8B-JRAG-Reader-rl5-s50 es un modelo de lectura para tareas de generación aumentada por recuperación (RAG) en japonés, desarrollado por el usuario ryusuke8318 a partir de Qwen/Qwen3.5-0.8B (Apache-2.0). Su propósito concreto es responder preguntas en japonés devolviendo un JSON con la respuesta y el identificador del fragmento (`chunk_id`) que la respalda, facilitando así la trazabilidad de la evidencia en sistemas RAG sobre Wikipedia en japonés.

El modelo parte de s3r8, un conjunto obtenido promediando elemento a elemento las ponderaciones de tres modelos previamente entrenados con LoRA (r6, r11 y r8) sobre el modelo base, y sobre ese punto de partida se aplicó un ajuste adicional de 50 pasos con aprendizaje por refuerzo (GRPO, con recompensa 0,5 × coincidencia exacta de respuesta + 0,5 × coincidencia del `chunk_id`), usando LoRA. El resultado tiene 873.438.784 parámetros de pesos y un tamaño de repositorio de 1,8 GB, en un tamaño compacto apto para entornos con recursos limitados.

Es relevante porque combina una arquitectura pequeña con una tarea de lectura fiel y verificable, orientada a benchmarks de RAG en japonés (como el descrito en el bloque "ATENCIÓN" de la model card), y su licencia Apache-2.0 permite uso comercial sin restricciones adicionales impuestas por el autor, aunque los datos de entrenamiento provienen de fuentes con licencias CC BY-SA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, modelos pequeños de la familia Qwen); detalles de la arquitectura no disponibles |
| Parámetros totales | 873.438.784 (según metadatos del Hub) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se distribuyen safetensors; no se listan cuantizaciones GGUF/GPTQ) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-generation |
| Tipo de tarea | conversational |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Tamaño del repositorio | 1,8 GB |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-0.8B (Apache-2.0). El proceso de construcción consta de dos fases documentadas. En primer lugar, se entrenaron por separado tres modelos (r6, r11 y r8) mediante LoRA, integrándose los pesos. r6 se entrenó con datos JSQuAD train y JEMHopQA train, junto con 7.048 preguntas de dos pasos construidas mecánicamente a partir de preguntas de JSQuAD, JaQuAD y auto-wiki-qa vinculadas al título del artículo. r11 añadió a los datos de r6 3.090 preguntas encadenadas de dos pasos con negativos que incluían fragmentos distintos del mismo artículo. r8 añadió a los datos de r6 preguntas encadenadas de dos pasos con documentos confusos. Los pesos de los tres modelos se promediaron elemento a elemento (1/3 cada uno) para obtener s3r8, sin entrenamiento adicional.

Sobre s3r8 se aplicó un ajuste con aprendizaje por refuerzo basado en GRPO durante 50 pasos, usando LoRA, con una recompensa compuesta: 0,5 × coincidencia exacta de la respuesta y 0,5 × coincidencia del `chunk_id` de evidencia. La entrada sigue el formato `answer_prompt` del notebook de envío y la salida esperada es un JSON con las claves `{"answer", "chunk_id"}`. La conversión de los datos de entrenamiento fue mecánica, combinando las preguntas y respuestas con el contexto de los resultados de búsqueda, sin correcciones manuales del contenido. Se declara que el conjunto de evaluación propio no se incluyó ni en las preguntas ni en los fragmentos de evidencia.

## Capacidades

- Generación de texto en japonés en formato conversacional (`conversational`) y de generación de texto (`text-generation`).
- Respuesta a preguntas de lectura extractiva: devuelve un JSON con la respuesta y el `chunk_id` del fragmento que la sustenta.
- Integración en pipelines RAG: la entrada esperada es el formato `answer_prompt` del notebook de envío, con el contexto presentado y las preguntas.
- Manejo de preguntas en dos pasos o encadenadas, tal como se refleja en los datos de entrenamiento (r6, r11, r8).
- Capacidad de identificar fragmentos negativos o confusos gracias al entrenamiento con negativos del mismo artículo y documentos confusos en r11 y r8.
- Capacidad de ajuste fino posterior: el autor proporciona la receta con LoRA + GRPO y una recompensa concreta que puede reproducirse.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Búsqueda de respuestas verificable en Wikipedia en japonés: dado un conjunto de fragmentos recuperados, el modelo devuelve la respuesta y el `chunk_id` de la evidencia, lo que permite auditar la procedencia de cada respuesta en un sistema RAG desplegado sobre corpus japonés.
- Evaluación de sistemas de recuperación: el `chunk_id` devuelto actúa como señal para medir si el retriever ha recuperado el fragmento correcto, sirviendo de componente en la evaluación de la calidad de los recuperadores en japonés.
- Respuesta a preguntas multi-hop en japonés: los datos de entrenamiento incluyen preguntas encadenadas de dos pasos, por lo que el modelo puede seguir cadenas de dos saltos sobre el contexto proporcionado cuando el retriever aporta los fragmentos en el orden adecuado.
- Sistemas de preguntas y respuestas para documentación interna en japonés: al devolver la respuesta junto con el identificador del fragmento, es adecuado para asistentes internos donde se exige citar la fuente (por ejemplo, manuales o wikis corporativas convertidas a chunks).
- Clasificación de fragmentos confusos o negativos: al haberse entrenado con negativos del mismo artículo y documentos confusos, puede usarse para distinguir fragmentos relevantes de fragmentos similares pero incorrectos en conjuntos de recuperación de alta similitud.
- Punto de partida para ajuste fino con RL: dado que la receta GRPO y la función de recompensa están descritas, el modelo sirve como base para otros equipos que quieran aplicar RL con recompensas verificables sobre preguntas de lectura en japonés.
- Extracción de evidencia en pipelines de moderación o fact-checking en japonés: el `chunk_id` permite mostrar al revisor el fragmento exacto que respalda la afirmación generada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de resultados (ni MMLU, ni JSQuAD, ni JEMHopQA, ni métricas del conjunto de evaluación propio). El autor solo describe la metodología de entrenamiento y la recompensa usada en GRPO.

## Requisitos de hardware

- VRAM estimada para inferencia: con 873.438.784 parámetros, en fp16 el modelo supone aproximadamente 1,7 GB de pesos; en cuantización de 8 bits, unos 0,9 GB; en 4 bits, unos 0,45 GB (bajo la hipótesis de cuantización no verificada, ya que no se listan formatos de cuantización).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre es suficiente para fp16; una RTX 4090, A100 o H100 no son necesarias para el modelo, pero son válidas en despliegue.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo con al menos 2-3 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4060, RTX 4090); es posible ejecutar en CPU con llama.cpp si se convierte a GGUF (no se distribuye GGUF en el repositorio).
- Opciones de despliegue: el repositorio contiene safetensors en el formato Qwen3.5, por lo que puede servirse con librerías compatibles con ese formato (transformers, vLLM o TGI, aunque este último no se menciona en la model card). Las opciones llama.cpp u Ollama requerirían una cuantización externa; no se documentan en el autor.
- Latencia y throughput: no disponibles. No se describen mediciones de tok/s ni latencias.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Tarea | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rl5-s50 (este modelo) | 873.438.784 | no disponible | japonés | Apache-2.0 | Lectura RAG con respuesta + `chunk_id` | Hub: ryusuke8318/… |
| Qwen/Qwen3.5-0.8B (modelo base) | ~0,8B (según base) | no disponible | multilingüe (según base) | Apache-2.0 | Generación de texto general | Hub: Qwen/Qwen3.5-0.8B |
| Qwen3.5-0.8B-JRAG-Reader-s3r8 (punto de partida) | mismo orden de magnitud, no disponible | no disponible | japonés | Apache-2.0 (según autor) | Lectura RAG, sin RL | referenciado en la model card |
| Otros lectores RAG en japonés de 1B | no disponible | no disponible | japonés | no disponible | lectura / QA | no disponible |

La comparativa con alternativas de terceros no está disponible en la información proporcionada: no se listan otros modelos con los que se haya medido este modelo ni resultados de evaluación comparativa.

## Limitaciones y advertencias

- Ámbito de idioma restringido: la model card declara `language: ja`; no hay evidencia de calidad en castellano ni en otros idiomas.
- Riesgo de alucinación: al ser un modelo de lectura, podrá devolver una respuesta y un `chunk_id` que no corresponda a la evidencia real si el contexto no contiene la respuesta; el `chunk_id` devuelto debe validarse contra el contexto antes de usarlo en producción.
- Entrenamiento con datos de Wikipedia y benchmarks de QA en japonés: los datos (JSQuAD, JEMHopQA, JaQuAD, auto-wiki-qa) son de dominio Wikipedia; el rendimiento fuera de ese dominio no está documentado.
- Sesgos: no se documentan análisis de sesgos. Los datos de entrenamiento provienen de Wikipedia en japonés, por lo que puede heredar los sesgos de cobertura y redacción de esa fuente.
- Licencia y datos de entrenamiento: aunque la licencia del modelo es Apache-2.0, los datos de entrenamiento son CC BY-SA 4.0 (JSQuAD, JEMHopQA, auto-wiki-qa, chunks derivados de Wikipedia) y CC BY-SA 3.0 (JaQuAD). Conviene revisar las obligaciones de atribución y compartición si se redistribuyen los datos o modelos derivados que los contengan.
- Formato de salida rígido: el modelo se entrenó para devolver JSON con `answer` y `chunk_id` según el formato `answer_prompt` del notebook de envío; entradas fuera de ese formato pueden producir salidas no JSON o malformadas.
- No hay formatos cuantizados publicados ni mediciones de latencia; los requisitos de VRAM y throughput son estimaciones no verificadas experimentalmente por el autor.
- Modelo de 0,8B: la capacidad de razonamiento complejo, código y matemáticas no está documentada y es previsiblemente limitada en comparación con modelos de varios miles de millones de parámetros.
- El repositorio se actualizó el 2026-12-27 y tiene 400 descargas y 0 likes en el Hub; la validación por la comunidad es escasa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl5-s50
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
- Modelo base (referenciado): https://huggingface.co/Qwen/Qwen3.5-0.8B
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
