# tomosato01/qwen3.5-0.8b-rag-ft-v3g

## Resumen

El modelo `tomosato01/qwen3.5-0.8b-rag-ft-v3g` es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario tomosato01. Se trata de un modelo derivado mediante LoRA (Low-Rank Adaptation) cuyos pesos se han fusionado posteriormente en los pesos originales, de modo que la arquitectura y la configuración del modelo resultante son idénticas a las del modelo base. El propósito declarado es servir como entrega para el trabajo final del curso "LLM 講座2 2026" (Curso de LLM 2, 2026).

El modelo está especializado en tareas de generación aumentada por recuperación (RAG) en japonés. Para ello se ha entrenado con conjuntos de datos de control de calidad (QA) en japonés: NIILC QA, auto-wiki-qa de cl-nagoya y JSQuAD de JGLUE, todos ellos bajo licencia CC BY-SA 4.0, además de un conjunto de fragmentos de texto (chunks) derivados de Wikipedia en japonés que se emplean como material de referencia por pregunta.

Con 873 millones de parámetros (0,8B) y licencia Apache-2.0, el modelo es relevante por su reducido tamaño, que permite desplegarlo en hardware modesto, y por su enfoque específico en RAG sobre documentación japonesa. No obstante, la información pública disponible es muy limitada: no se han publicado especificaciones detalladas de contexto, benchmarks ni idiomas soportados más allá de lo que se deduce de los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B; estructura y config idénticas al modelo base) |
| Parametros totales | 873.438.784 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible oficialmente; los datos de entrenamiento son en japonés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de 873 millones de parámetros. El ajuste se realizó mediante LoRA y posteriormente se fusionaron los adaptadores en los pesos originales, por lo que la arquitectura, la configuración y el tokenizador coinciden con los del modelo base. No se especifican en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

Los datos de entrenamiento declarados son cuatro fuentes en japonés: NIILC QA (CC BY-SA 4.0), cl-nagoya/auto-wiki-qa (CC BY-SA 4.0), JSQuAD de JGLUE (CC BY-SA 4.0) y un conjunto de chunks derivados de Wikipedia en japonés (CC BY-SA 4.0) empleados como material de referencia por pregunta. El autor indica que los datasets fueron filtrados y reformateados para el entrenamiento, y que el texto de los chunks no se modificó. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y respuesta a preguntas en japonés, con énfasis en escenarios de RAG (pregunta + documento de referencia).
- Manejo de tareas de control de calidad extractiva y generativa, derivadas de los datasets JSQuAD y NIILC QA.
- Capacidad de responder a partir de fragmentos de Wikipedia en japonés proporcionados como contexto.
- Capacidades heredadas del modelo base Qwen3.5-0.8B (generación general, razonamiento básico), aunque no se documentan explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no documentadas oficialmente; el entrenamiento se centra en japonés.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Sistemas de preguntas y respuestas sobre documentación interna en japonés: el modelo puede recibir un fragmento de texto como contexto y generar una respuesta basada en él, adecuado para bases de conocimiento corporativas en japonés.
- Asistentes RAG sobre Wikipedia en japonés: dado su entrenamiento con chunks de Wikipedia japonesa, es apropiado para construir buscadores conversacionales sobre ese corpus.
- Extracción de respuestas en pipelines de atención al cliente en japonés: puede integrarse en un flujo donde un recuperador obtiene pasajes relevantes y el modelo redacta la respuesta final.
- Prototipado rápido en hardware de consumo: con 0,8B de parámetros, permite iterar en local sin infraestructura de GPU de gama alta.
- Evaluación académica y experimentación docente: útil como caso de estudio de fine-tuning LoRA fusionado para cursos y trabajos prácticos.
- Clasificación y respuesta a preguntas sobre normativa o documentación legal japonesa: siempre que se le proporcione el contexto adecuado, puede responder citando el pasaje relevante.
- Generación de respuestas en entornos con restricciones de licencia permisiva: al ser Apache-2.0, puede integrarse en productos comerciales sin las restricciones de licencias copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,7-2 GB solo para los pesos (873M parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: alrededor de 1 GB para los pesos; en 4 bits, en torno a 0,5 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de gama de entrada y en CPU.
- Cabe en GPU de consumo: sí, con holgura, incluso en configuraciones de 4-8 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers (Hugging Face). No se han publicado cuantizaciones GGUF oficiales por el autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tomosato01/qwen3.5-0.8b-rag-ft-v3g | 873M | no disponible | Apache-2.0 | Hugging Face (67 descargas) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | Apache-2.0 | Hugging Face |
| Otros fine-tunes RAG en japonés de tamaño similar | no disponible | no disponible | variable | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoría. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Información pública muy escasa: no se documentan benchmarks, longitud de contexto, idiomas oficiales ni detalles del proceso de entrenamiento, lo que dificulta evaluar su calidad de forma objetiva.
- Especialización en japonés: el entrenamiento se basa en datasets japoneses, por lo que su rendimiento en castellano u otros idiomas es incierto y probablemente inferior al del modelo base.
- Riesgo de alucinación: como todo modelo generativo de pequeño tamaño, puede inventar respuestas cuando el contexto recuperado no contiene la información solicitada.
- Sesgos: no se documentan evaluaciones de sesgo; los datasets de origen (Wikipedia, QA) pueden introducir sesgos propios de sus fuentes.
- Restricciones de licencia: el modelo es Apache-2.0, pero los datasets de entrenamiento son CC BY-SA 4.0, lo que puede plantear dudas sobre la atribución y el uso comercial de los datos derivados; conviene revisar las condiciones de cada dataset.
- Uso en producción: al tratarse de un modelo de 0,8B orientado a un trabajo académico, no se recomienda su despliegue en producción sin una evaluación previa exhaustiva.
- Fecha de creación futura (2026-11-18): conviene verificar la vigencia y el soporte del modelo base Qwen3.5-0.8B antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tomosato01/qwen3.5-0.8b-rag-ft-v3g
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset NIILC QA: https://github.com/mynlp/niilc-qa
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
