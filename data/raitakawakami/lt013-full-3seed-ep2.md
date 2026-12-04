# raitakawakami/lt013-full-3seed-ep2

## Resumen

lt013-full-3seed-ep2 es un ajuste fino (fine-tuning) del modelo multimodal Qwen3.5-0.8B, publicado por el usuario raitakawakami en Hugging Face. El modelo está especializado en una tarea muy concreta de generación aumentada por recuperación (RAG) en japonés: a partir de una pregunta original y de los documentos ya recuperados, devuelve una respuesta corta junto con los fragmentos (chunks) que sirven de evidencia. No es un modelo de propósito general, sino un componente de un pipeline RAG.

El modelo parte de la arquitectura Qwen3.5 en su variante de 0,8 mil millones de parámetros (873.438.784 parámetros reales según los pesos en safetensors), lo que lo sitúa en la gama ultraligera. El autor indica que se trata de la fusión de tres semillas de entrenamiento (3-seed) en su segunda época (epoch 2), una técnica habitual para reducir la varianza entre ejecuciones y estabilizar el resultado final.

Su relevancia es limitada pero específica: para equipos que construyen sistemas RAG en japonés y necesitan un modelo pequeño, desplegable en hardware modesto, que cite fuentes de forma explícita. La licencia Apache 2.0 y el formato estándar de transformers facilitan su integración, aunque el número de descargas (4) y la ausencia de benchmarks publicados indican que es un artefacto de investigación más que un modelo validado en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen3.5 |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF/AWQ documentadas) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Tamano del repositorio | 1,8 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-0.8B, un transformer multimodal capaz de procesar entradas de imagen y texto. Sobre esa base, el autor ha realizado un ajuste fino supervisado orientado a una única tarea: dado un par (pregunta original, documentos recuperados), generar una respuesta breve y los chunks de evidencia correspondientes. No se documenta en la model card el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación metodológica declarada es la fusión de tres semillas de entrenamiento independientes en la época 2, lo que sugiere un entrenamiento replicado tres veces y combinado para reducir la sensibilidad a la inicialización. El autor indica además que los hashes SHA-256 de los ficheros se registran en un `artifact_manifest.json` incluido en el repositorio, lo que aporta trazabilidad sobre los artefactos generados.

## Capacidades

- Generación de respuestas cortas y extractivas en japonés a partir de contexto recuperado.
- Devolución explícita de los chunks de evidencia que sustentan la respuesta (citación de fuentes).
- Procesamiento de entradas image-text-to-text heredado del modelo base, aunque el ajuste fino se centra en texto y RAG.
- Manejo de pares pregunta-documentos en una sola pasada, sin necesidad de un prompt de sistema complejo.
- Capacidad multilingüe limitada: el ajuste está declarado únicamente para japonés.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se documenta modo de razonamiento explícito (etiquetas think) ni capacidades de audio.

## Casos de uso

- Atención al cliente en japonés sobre base documental: el modelo recibe la pregunta del usuario y los fragmentos recuperados por el retriever, y devuelve una respuesta concisa con la referencia al chunk exacto, lo que permite auditar la respuesta ante reclamaciones.
- Asistentes internos de consulta normativa: en empresas japonesas con manuales de compliance, el modelo puede citar el apartado concreto que justifica cada respuesta, reduciendo el riesgo de respuestas sin respaldo.
- Verificación de citas en pipelines RAG existentes: al devolver explícitamente los chunks de evidencia, se puede usar como etapa de post-procesado para comprobar que la respuesta generada por otro modelo está anclada en el contexto.
- Despliegue en edge o en servidores modestos: con menos de 900 millones de parámetros, cabe en GPUs de consumo y en CPU con cuantización, lo que permite ofrecer RAG en japonés sin depender de APIs externas.
- Búsqueda documental con respuesta extractiva: en portales de documentación técnica en japonés, el modelo puede transformar los resultados de búsqueda en una respuesta breve con enlaces a las secciones relevantes.
- Generación de FAQ a partir de corpus internos: dado un conjunto de preguntas frecuentes y los documentos asociados, el modelo puede producir pares pregunta-respuesta con la fuente citada para revisión humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 3 y 4 GB para secuencias moderadas.
- VRAM estimada en cuantización de 8 bits: en torno a 1 GB para pesos; en 4 bits, alrededor de 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); A100 o H100 no son necesarias y estarían infrautilizadas.
- Cabe en GPU de consumo: sí, en RTX 3060/4060/4090 y en GPUs integradas con suficiente memoria compartida si se cuantiza.
- Opciones de despliegue: transformers (formato nativo), vLLM y TGI para servir en fp16; llama.cpp u Ollama requerirían conversión a GGUF, no publicada en el repositorio.
- Latencia y throughput estimados: no disponibles; al ser un modelo de menos de 1B, se espera latencia de decenas de milisegundos por token en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| lt013-full-3seed-ep2 | 873 M | no disponible | ja | Apache 2.0 | Ajuste fino específico para RAG en japonés con citación de chunks |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | multilingüe | Apache 2.0 | Modelo generalista multimodal; no especializado en citación de evidencia |
| Qwen2.5-0.5B / 1.5B | 0,5-1,5 B | 32 K (según versión) | multilingüe | Apache 2.0 | Alternativas generalistas de tamaño comparable para RAG, sin ajuste específico en japonés |

La comparación directa con el modelo base es la más relevante: el ajuste añade el comportamiento de respuesta extractiva con evidencia, a costa de perder generalidad y de restringirse al japonés. Frente a alternativas generalistas del mismo orden de parámetros, la ventaja es la citación explícita; la desventaja es la ausencia de benchmarks que cuantifiquen esa mejora.

## Limitaciones y advertencias

- No hay benchmarks publicados: no es posible verificar la calidad de las respuestas ni de las citas frente a alternativas.
- El ajuste está declarado únicamente para japonés; su rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Riesgo de alucinación: aunque el modelo devuelve chunks de evidencia, no hay garantía de que la respuesta se derive estrictamente de ellos; se recomienda validación automática de la cita contra el chunk.
- Sesgos: no se documenta ningún análisis de sesgos; al entrenarse sobre un corpus no especificado, puede heredar sesgos del modelo base y de los datos de ajuste.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo tiene 4 descargas y 0 likes, sin evidencia de uso en producción.
- El repositorio no incluye variantes cuantizadas (GGUF, AWQ, GPTQ), lo que obliga a convertir los pesos para despliegue en llama.cpp u Ollama.
- La longitud de contexto no está documentada, lo que impide dimensionar los pipelines RAG que dependan de ventanas largas.
- El formato de salida (respuesta corta más chunks) no está especificado formalmente en la model card; habrá que inferirlo de ejemplos o del `artifact_manifest.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raitakawakami/lt013-full-3seed-ep2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de Qwen en GitHub: https://github.com/QwenLM/Qwen
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
