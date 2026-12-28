# zils-ai/z3-flash-weekly

## Resumen

`zils-ai/z3-flash-weekly` es un "model soup" semanal publicado por zils-ai el 8 de diciembre de 2026 y actualizado el 28 de diciembre del mismo año. Se trata de un promedio plano de pesos (weight average) de dos modelos base denominados `joamCriff123/zils-flash-f1221a` y `reneeice/q88j0u5eni`, ambos con licencias permisivas, cuya combinación fue seleccionada por un "juez semanal" sobre un conjunto sellado privado.

El repositorio tiene 8.392.695.024 parámetros en metadatos del Hub, ocupa 33,6 GB y se distribuye en formato safetensors para la librería Transformers, con pipeline declarado de `feature-extraction` y etiquetas de `decision-model`, `model-soup` y `merge`. El modelo deriva de la familia `qwen3_5` (según los tags) y está pensado como base de entrenamiento para mineros del pool `d3-flash`, no como un modelo de publicación para clientes.

Su relevancia radica en que expone un mecanismo de actualización semanal verificable mediante un hash de soup (`59fdc84a86d735eafde6ad6ec104652894e6f756fd5777e4aa678851d27b1cde`) y un parámetro de temperatura ajustado (1.1220184543019638), lo que permite auditar la reproducibilidad de cada semana. Los pesos de esta semana son idénticos a los de 2026-w52 según la propia model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Derivada de `qwen3_5` (según tags del Hub); detalles de capas no disponibles |
| Parámetros totales | 8.392.695.024 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 33,6 GB |
| Pipeline declarado | feature-extraction |
| Librería | transformers (con `custom_code`) |
| Hash del soup | `59fdc84a86d735eafde6ad6ec104652894e6f756fd5777e4aa678851d27b1cde` |
| Temperatura ajustada | 1.1220184543019638 |
| Ronda | d3-flash-2026-12-28 |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es un model soup construido mediante promedio plano de pesos de dos cuerpos publicados por mineros. Los ingredientes son `joamCriff123/zils-flash-f1221a` (commit `9324d32`, body hash `016175018db4`) y `reneeice/q88j0u5eni` (commit `69b97fb`, body hash `8e30018bbb20`). El tag `qwen3_5` en los metadatos del Hub sugiere que ambos derivan de la familia Qwen 3.5, aunque la model card no detalla la arquitectura interna, el número de capas ni el mecanismo de atención.

La selección de la combinación la realiza un "juez semanal" del validador sobre un conjunto sellado privado, y la temperatura del soup se ajusta sobre ese mismo conjunto (1.1220184543019638). No se documentan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO, porque el proceso de creación es exclusivamente de fusión de pesos, no de entrenamiento adicional. El validador exige que cada ingrediente tenga licencia permisiva (Apache-2.0, MIT o BSD), lo que se refleja en la licencia final Apache-2.0.

## Capacidades

- Almacenamiento y extracción de representaciones (`feature-extraction` como pipeline declarado).
- Servir como base de partida para entrenamiento de mineros del pool `d3-flash`.
- Etiquetado como `decision-model` en el Hub, lo que sugiere uso en tareas de decisión o clasificación, aunque la model card no especifica qué tipo de decisión.
- Generación de texto: no disponible (el pipeline declarado no es `text-generation`).
- Razonamiento, código y matemáticas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas del Hub está vacío).
- Capacidades multimodales (visión, audio): no disponible.

## Casos de uso

- Base para mineros del pool `d3-flash`: un minero descarga la semana con `zils-miner weekly-base --pool d3-flash --week 2026-w53`, verifica el hash del soup y entrena a partir de ahí, aprovechando que es el punto de partida oficial del validador.
- Auditoría de reproducibilidad: el hash del soup permite comprobar que los pesos descargados coinciden con los publicados esa semana, útil para validadores y para terceros que quieran reproducir la elección del juez.
- Extracción de características: al exponerse como `feature-extraction` con safetensors, puede cargarse con Transformers para obtener embeddings de texto en pipelines de búsqueda o clustering, siempre que se verifique la arquitectura interna.
- Investigación sobre model soups: sirve como caso de estudio reproducible de promedio plano de pesos con dos ingredientes y temperatura ajustada, útil para estudiar cómo afecta la fusión a las métricas downstream.
- Referencia de comparación entre semanas: al ser cada semana un tag del mismo repositorio, permite comparar el efecto de distintas combinaciones de ingredientes sobre una misma tarea de evaluación.
- Integración en pipelines de validación: los validadores pueden incorporar la comprobación del soup hash como paso previo a aceptar envíos de mineros, evitando discrepancias entre la base declarada y la realmente usada.
- Uso como modelo de decisión ligero: la etiqueta `decision-model` sugiere su empleo en tareas de clasificación o selección, aunque la model card no documenta el formato de entrada ni las etiquetas de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que el juez semanal seleccionó este soup sobre un conjunto sellado privado, pero no se publican cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 8.392.695.024 parámetros, la inferencia en fp16 requeriría del orden de 16-17 GB solo para pesos, y en bf16 similar (estimación basada en el tamaño de parámetros, no confirmada por el autor).
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no confirmado; por tamaño de parámetros, una GPU de 24 GB (RTX 4090) podría cargar los pesos en fp16 ajustadamente, aunque no hay datos oficiales.
- Opciones de despliegue: Transformers con `custom_code`; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas.
- Latencia y throughput estimados: no disponible.
- Espacio en disco: 33,6 GB para el repositorio completo en safetensors.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-ai/z3-flash-weekly | 8.392.695.024 | no disponible | Apache-2.0 | Hugging Face (tags semanales) | Model soup semanal, base para mineros del pool d3-flash |
| joamCriff123/zils-flash-f1221a | no disponible | no disponible | permisiva (según validador) | Hugging Face (commit `9324d32`) | Ingrediente del soup |
| reneeice/q88j0u5eni | no disponible | no disponible | permisiva (según validador) | Hugging Face (commit `69b97fb`) | Ingrediente del soup |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de publicación para clientes: la model card indica explícitamente que el entrenamiento y el serving de clientes permanecen en el modelo publicado (`z3-flash`), no en este soup.
- Los pesos de esta semana (2026-w53) son idénticos a los de 2026-w52, por lo que no hay mejora incremental respecto a la semana anterior.
- No se documentan idiomas soportados; el campo de idiomas del Hub está vacío.
- No se documenta la longitud de contexto, lo que impide planificar despliegues con ventanas largas sin verificar la arquitectura subyacente.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- El pipeline declarado es `feature-extraction`, no `text-generation`; usarlo como generador exigiría verificar la configuración de atención y cabezas de salida.
- Dependencia de `custom_code` en Transformers: requiere `trust_remote_code` y auditar el código remoto antes de cargarlo en producción.
- La licencia del modelo es Apache-2.0, pero cada ingrediente conserva su propia licencia permisiva (Apache-2.0, MIT o BSD), que debe revisarse en su repositorio correspondiente antes de un uso comercial.
- El uso de la temperatura ajustada (1.1220184543019638) está pensado para el conjunto sellado del juez; no hay garantía de que sea óptima para otros dominios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zils-ai/z3-flash-weekly
- Ingrediente 1: https://huggingface.co/joamCriff123/zils-flash-f1221a/tree/9324d32a67af0b2b38b842c7c8b1ce35124c1484
- Ingrediente 2: https://huggingface.co/reneeice/q88j0u5eni/tree/69b97fba7b865d1ee71a5a55cd060f6516d7f8e8
- Repositorio semanal (referenciado en la model card): https://huggingface.co/zils-ai/z3-flash-weekly
