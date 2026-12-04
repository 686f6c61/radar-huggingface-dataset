# shin-happyisle/llm2026-rag-reader-qwen35-08b-run039-v85

## Resumen

El modelo `llm2026-rag-reader-qwen35-08b-run039-v85` es un ajuste fino de tipo supervisado (SFT) del modelo base `Qwen/Qwen3.5-0.8B`, desarrollado por el usuario `shin-happyisle` para la competición de fin de curso del curso "Modelos de lenguaje a gran escala 2 2026" del laboratorio Matsuo-Iwasawa de la Universidad de Tokio. La tarea del certamen consistía en mejorar el rendimiento de un sistema RAG (generación aumentada por recuperación) sobre una base de datos derivada de Wikipedia en japonés.

El modelo actúa como "reader" o generador de respuestas dentro de un pipeline RAG: recibe fragmentos recuperados de Wikipedia y debe producir la respuesta final a la pregunta del usuario. Con 852.985.920 parámetros (aproximadamente 0,85 mil millones) y un tamaño de repositorio de 1,7 GB en formato safetensors, está diseñado para ser ligero y desplegable en hardware modesto.

Su relevancia radica en dos factores: por un lado, es un ejemplo concreto de ajuste fino de un modelo pequeño para una tarea de dominio específico (question answering sobre Wikipedia japonesa) con una puntuación de competición documentada de 0,704319; por otro, su licencia CC BY-SA 4.0 y su dependencia de datos de Wikipedia lo convierten en un caso interesante para estudiar las obligaciones de atribución y compartición en modelos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B; detalles internos no disponibles) |
| Parametros totales | 852.985.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen3.5-0.8B, un transformer de aproximadamente 0,85 mil millones de parámetros. No se dispone de información detallada sobre el número de capas, dimensión oculta, mecanismo de atención ni vocabulario en la documentación proporcionada. El modelo ajustado conserva la arquitectura del base y modifica únicamente los pesos mediante ajuste supervisado.

El entrenamiento consistió en una fase de SFT (la variante identificada como `SFT_v8.5` en el identificador `run039`) orientada a la tarea de respuesta generativa sobre contexto recuperado. Los datos de entrenamiento y validación se construyeron a partir de la base de datos de chunks de Wikipedia japonesa distribuida en la competición. No se documentan en la model card el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases posteriores de RLHF o DPO; estos datos figuran como no disponibles.

## Capacidades

- Generación de respuestas extractivas y abstractivas a partir de contexto recuperado (question answering sobre documentos).
- Procesamiento de texto en japonés, incluyendo preguntas y pasajes de Wikipedia en dicho idioma.
- Integración como componente "reader" en pipelines RAG de dos etapas (retrieval + generation).
- Generación de texto condicionada a contexto largo (la longitud exacta de ventana no está documentada).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (thinking mode).
- Capacidad multilingüe limitada al japonés según la etiqueta de idioma declarada.

## Casos de uso

- Respuesta a preguntas sobre Wikipedia japonesa: el modelo recibe los pasajes recuperados por un retriever y genera una respuesta concisa; es su caso de uso nativo y el escenario para el que fue ajustado.
- Sistemas de preguntas frecuentes sobre documentación interna en japonés: desplegado tras un índice vectorial de manuales, genera respuestas fundamentadas en los fragmentos recuperados, reduciendo la necesidad de un modelo mayor.
- Asistentes de consulta para bases de conocimiento cerradas: al ser un modelo de 0,85B, puede ejecutarse en una sola GPU consumer y servir consultas con latencia baja en entornos con presupuesto limitado.
- Prototipado rápido de pipelines RAG: su tamaño reducido permite iterar sobre estrategias de chunking y prompting sin incurrir en costes elevados de inferencia.
- Evaluación educativa de técnicas de ajuste fino: sirve como referencia reproducible para comparar variantes de SFT sobre un modelo base pequeño en una tarea de QA japonés.
- Filtrado y resumen de resultados de búsqueda: puede condensar varios fragmentos recuperados en una respuesta única y legible para interfaces de búsqueda en japonés.

## Benchmarks y rendimiento

El único dato de rendimiento publicado es la puntuación de la competición:

| Metrica | Valor |
|---|---|
| Puntuacion de competicion (RAG sobre Wikipedia ja) | 0,704319 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, JGLUE u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,7 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, alrededor de 2-3 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 1 GB de pesos; en 4 bits, alrededor de 0,5 GB (aunque no se publican variantes cuantizadas oficiales).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de datacenter (A100, H100) aunque está sobredimensionado para ellas.
- Cabe holgadamente en GPU consumer; incluso podría ejecutarse en CPU con llama.cpp si se generan pesos GGUF a partir de los safetensors.
- Opciones de despliegue: vLLM, TGI, transformers con PyTorch, llama.cpp u Ollama previa conversión a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| llm2026-rag-reader-qwen35-08b-run039-v85 | 852.985.920 | No disponible | CC BY-SA 4.0 | Ajuste SFT para RAG en japones; puntuacion de competicion 0,704319 |
| Qwen3.5-0.8B (base) | ~0,8B | No disponible | Segun modelo base (no confirmada) | Modelo generalista sin ajuste para RAG en japones |
| Otros ajustes de la misma competicion | No disponible | No disponible | Variable | No se dispone de datos comparativos publicos |

No se dispone de información suficiente para comparar con alternativas de la misma categoría (modelos de ~0,8B ajustados para QA en japonés) en términos de benchmarks estandar.

## Limitaciones y advertencias

- El modelo está especializado en japonés y en la tarea de QA sobre Wikipedia; su rendimiento fuera de ese dominio o idioma es previsiblemente pobre.
- Riesgo de alucinación: como todo modelo generativo, puede producir respuestas no fundamentadas en el contexto recuperado, especialmente si los fragmentos son ambiguos o incompletos.
- No se documentan sesgos conocidos, pero al entrenarse sobre Wikipedia japonesa hereda los sesgos de cobertura y perspectiva de dicha fuente.
- La licencia CC BY-SA 4.0 impone obligaciones de atribución y de compartir bajo la misma licencia las obras derivadas; es necesario verificar la compatibilidad con el uso comercial previsto.
- El pipeline y los datos derivan de Wikipedia, lo que exige mantener la atribución a Wikipedia y a sus contribuyentes según sus términos de uso.
- No se garantiza la actualización del modelo tras el cierre de la competición; el autor declara explícitamente que no lo ha actualizado después de la fecha límite.
- No se documentan la longitud de contexto ni el comportamiento con prompts largos, lo que limita la planificación de producción.
- El modelo tiene solo 7 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shin-happyisle/llm2026-rag-reader-qwen35-08b-run039-v85
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/deed.ja
- Wikipedia en japonés: https://ja.wikipedia.org/
- Wikipedia: https://www.wikipedia.org/
