# tkodai/qwen3.5-0.8b-rag-sft

## Resumen

qwen3.5-0.8b-rag-sft es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario tkodai como entregable del curso "LLM講座2 2026" (asignatura de generación de respuestas con recuperación aumentada). El modelo está especializado en responder preguntas en japonés a partir de contextos recuperados, es decir, actúa como generador de respuestas dentro de un pipeline RAG (retrieval-augmented generation) sobre corpus derivados de Wikipedia japonesa.

La revisión publicada no incorpora entrenamiento adicional: es una media ponderada elemento a elemento de dos revisiones anteriores del mismo repositorio (fable_lora_v5 y fable_lora_v6e1), ambas obtenidas mediante ajuste fino con LoRA sobre Qwen3.5-0.8B y con los deltas LoRA fusionados en los pesos. La arquitectura, configuración, tokenizador y plantilla de chat son idénticas a las del modelo base.

Con 873 millones de parámetros, licencia Apache-2.0 y un enfoque muy acotado (QA extractiva en japonés), el modelo es relevante como ejemplo de ajuste fino pequeño y ligero para tareas de respuesta sobre contexto, desplegable en hardware modesto y con un pipeline de datos completamente documentado y reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-0.8B; sin cambios en config) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no mencionadas) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del base Qwen3.5-0.8B sin modificaciones: misma configuración, tokenizador y plantilla de chat. El ajuste se realizó con LoRA en una única etapa, fusionando posteriormente los deltas en los pesos. La revisión publicada es una media elemento a elemento (0,50 × revisión fable_lora_v5 + 0,50 × revisión fable_lora_v6e1) aplicada únicamente a los tensores que difieren entre ambas revisiones; no hubo entrenamiento adicional en esta revisión.

Los datos de entrenamiento son íntegramente en japonés y combinan varios conjuntos con licencias CC BY-SA: NIILC QA (465 ejemplos), cl-nagoya/auto-wiki-qa (2.136), JaQuAD (1.136), JSQuAD/JGLUE (1.167), JEMHopQA (69) y varios conjuntos sintéticos construidos por reglas mecánicas a partir de JEMHopQA, de chunks de Wikipedia japonesa distribuidos para el curso y de pares de preguntas de auto-wiki-qa. Estos conjuntos sintéticos cubren preguntas de comparación, sí/no, de dos saltos y sobre atributos de personas y municipios, con volúmenes que van de 167 a 2.299 ejemplos. La selección de preguntas y respuestas se hizo solo con reglas mecánicas (la respuesta o los hechos necesarios debían aparecer en los chunks recuperados), sin edición manual ni uso de modelos distintos de los de recuperación del curso. Los contextos recuperados en los prompts son chunks derivados de Wikipedia japonesa (CC BY-SA 4.0).

## Capacidades

- Generación de respuestas extractivas en japonés condicionadas a un contexto recuperado (QA sobre documentos).
- Manejo de preguntas de comparación y de sí/no sobre entidades (personas, municipios).
- Razonamiento de dos saltos cuando la información está repartida en el contexto.
- Respuesta a preguntas sobre atributos concretos: fecha de nacimiento, fecha de fallecimiento, prefectura, país, ocupación, autor, director.
- Uso dentro de pipelines RAG con plantilla de chat heredada del modelo base.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento extendido: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al japonés según la model card.

## Casos de uso

- Generador de respuestas en un sistema RAG documental en japonés: el modelo recibe los chunks recuperados y la pregunta del usuario y produce una respuesta extractiva; su ajuste específico con contextos de Wikipedia japonesa lo hace adecuado para dominios enciclopédicos.
- Asistente interno de consulta sobre bases de conocimiento corporativas en japonés: integrado tras un retriever (por ejemplo, búsqueda híbrida BM25 + embeddings), responde preguntas factuales sobre políticas, productos o procedimientos documentados.
- Atención al cliente en japonés basada en FAQ: con contextos de artículos de ayuda recuperados, genera respuestas concisas y ancladas al texto fuente, reduciendo el riesgo de respuestas fuera de dominio.
- Preguntas de dos saltos en enciclopedias y wikis: útil en escenarios donde la respuesta requiere combinar un hecho de un artículo con un atributo de otra entidad (por ejemplo, autor de una obra y su fecha de nacimiento).
- Evaluación y docencia de pipelines RAG: al ser un ajuste pequeño con dataset y receta documentados, sirve como referencia reproducible para comparar estrategias de recuperación y de prompting.
- Prototipado rápido en local: con menos de 1.000 millones de parámetros, permite iterar sobre el pipeline RAG en una sola GPU de consumo antes de escalar a modelos mayores.
- Verificación de respuestas sí/no sobre datos estructurados extraídos de texto: por ejemplo, comprobar si una persona nació en una prefectura concreta a partir de los chunks recuperados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,7-1,8 GB solo para pesos (873 M de parámetros), más overhead de activaciones y KV cache; en la práctica, unos 3-4 GB para contextos moderados.
- En cuantización de 8 bits: alrededor de 0,9-1 GB de pesos; en 4 bits: aproximadamente 0,5 GB. Estas cuantizaciones no están publicadas en el repositorio, por lo que habría que generarlas.
- GPU recomendadas: cualquier GPU de consumo con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100/H100 no son necesarias para este tamaño.
- Cabe holgadamente en GPU de consumo; también puede ejecutarse en CPU con llama.cpp u Ollama si se convierte a GGUF.
- Opciones de despliegue: transformers (formato nativo safetensors), vLLM y TGI para serving, llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| tkodai/qwen3.5-0.8b-rag-sft | 873 M | no disponible | ja | Apache-2.0 | QA extractiva RAG en japonés |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | multilingüe | Apache-2.0 | Modelo generalista |
| Otros ajustes RAG pequeños en japonés | no disponible | no disponible | ja | variable | no disponible |

La comparación con alternativas concretas de la misma categoría (ajustes RAG pequeños para japonés) no está disponible en la información proporcionada. Frente a su modelo base, la diferencia principal es la especialización en QA sobre contexto recuperado y la restricción efectiva al japonés.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para QA extractiva en japonés sobre contextos recuperados; su rendimiento fuera de ese formato (charla abierta, generación creativa, código) es previsiblemente pobre.
- Riesgo de alucinación cuando la respuesta no está presente en el contexto recuperado; el ajuste no garantiza el rechazo sistemático de preguntas sin respuesta en el contexto.
- Sesgos heredados del modelo base Qwen3.5-0.8B y de los corpus de entrenamiento (Wikipedia japonesa y datasets derivados), incluyendo posibles sesgos de cobertura geográfica y de representación.
- Los datasets de entrenamiento tienen licencias CC BY-SA 3.0/4.0; aunque los pesos se publican como Apache-2.0, conviene revisar las obligaciones de atribución y compartir igual si se redistribuyen datos derivados.
- La revisión publicada es una media de pesos de dos revisiones, sin evaluación comparativa publicada; no hay garantía de que supere a cada revisión por separado en todas las métricas.
- No se documentan la longitud de contexto efectiva, el soporte de tool calling ni el rendimiento en benchmarks, lo que dificulta su validación en producción.
- El tamaño del repositorio (12,2 GB) es desproporcionado para 873 M de parámetros en safetensors, lo que sugiere la presencia de múltiples ficheros o revisiones empaquetadas; conviene verificar qué ficheros se descargan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tkodai/qwen3.5-0.8b-rag-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- NIILC QA: https://github.com/mynlp/niilc-qa
- cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
