# RKB109/hybrid-semantic-search-20261225-model

## Resumen

El modelo RKB109/hybrid-semantic-search-20261225-model es un prototipo de recuperación semántica y ranking de texto desarrollado por el usuario RKB109. Se presenta como un "baseline transparente" para búsqueda empresarial, orientado a escenarios donde las APIs de embeddings resultan caras, restringidas o no están disponibles. No es un modelo neuronal de gran escala, sino un esquema ligero que combina pesos de tokens por etiqueta con recuperación de evidencia ponderada por IDF.

El modelo se publica con licencia MIT y etiqueta de pipeline `sentence-similarity`, aunque cubre también tareas de `feature-extraction`, `text-ranking` y `question-answering`. Su propósito declarado es la demostración reproducible de arquitecturas de búsqueda y la comparación local frente a embeddings de dominio, más que el rendimiento en producción.

La relevancia actual es limitada pero útil como referencia metodológica: ofrece un punto de partida auditable, sin dependencias de LLM alojados, para validar pipelines de búsqueda y evaluación en CI antes de escalar a modelos de embeddings más potentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Esquema léxico híbrido: pesos de tokens por etiqueta más recuperación de evidencia ponderada por IDF |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (se menciona un formato JSON del modelo en el repositorio GitHub) |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura transformer estándar, sino un esquema léxico híbrido que combina pesos de tokens asignados por etiqueta con una etapa de recuperación de evidencia ponderada por IDF. Esta combinación busca ofrecer cierta capacidad de ranking semántico sin depender de embeddings densos ni de APIs externas.

El entrenamiento se realizó sobre un conjunto de datos sintético vinculado al repositorio RKB109/hybrid-semantic-search-20261225-dataset, de tamaño reducido. No se documentan número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO. El autor indica que el repositorio GitHub asociado incluye `train.py`, la partición exacta del dataset, código de evaluación y el formato JSON del modelo, lo que facilita la reproducción del experimento.

## Capacidades

- Similitud de frases y oraciones (`sentence-similarity`).
- Extracción de características de texto (`feature-extraction`).
- Ranking de textos (`text-ranking`).
- Respuesta a preguntas sobre fragmentos recuperados (`question-answering`).
- Recuperación de evidencia ponderada por IDF para búsqueda explicable.
- Funcionamiento completamente local, sin llamadas a LLM alojados.
- Reproducibilidad mediante código de entrenamiento y evaluación publicado.

## Casos de uso

- Prototipado de arquitecturas de búsqueda semántica: sirve como línea base para comparar antes de introducir modelos de embeddings densos, gracias a su trazabilidad y bajo coste computacional.
- Evaluación en pipelines de CI: al ser determinista y ligero, puede ejecutarse en cada integración para detectar regresiones en la calidad de recuperación.
- Búsqueda empresarial con restricciones de API: en entornos donde no se permite externalizar datos a servicios de embeddings, el esquema léxico ofrece una alternativa local y explicable.
- Experimentación educativa: útil para enseñar cómo funcionan los pesos por etiqueta y la ponderación IDF en tareas de ranking, sin requerir infraestructura de GPU.
- Comparación de líneas base en investigación: permite establecer una referencia medible frente a la que evaluar mejoras con modelos neuronales.
- Sistemas de recuperación de bajo coste en dispositivos: al no necesitar aceleradores, puede desplegarse en entornos con recursos limitados para tareas de filtrado inicial.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Accuracy | 1 | 4 ejemplos sintéticos de hold-out |
| Retrieval accuracy | No disponible (métrica prevista) | No disponible |
| Recall at 3 | No disponible (métrica prevista) | No disponible |
| Mean reciprocal rank | No disponible (métrica prevista) | No disponible |

No se han publicado resultados de benchmarks en la informacion disponible. El único dato reportado es una accuracy de 1 sobre 4 ejemplos sintéticos de hold-out, muestra demasiado pequeña para extraer conclusiones generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el esquema es léxico y no requiere GPU.
- GPU recomendadas: ninguna; puede ejecutarse en CPU.
- Cabe en consumer GPU y CPU: sí, en cualquier equipo convencional.
- Opciones de despliegue: ejecución directa con el código del repositorio GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoría (baseline léxico explicable para búsqueda semántica con licencia MIT). Como referencia genérica, los modelos de embeddings densos habituales (por ejemplo, familias tipo sentence-transformers) ofrecen mayor calidad semántica pero requieren más recursos y, en muchos casos, dependencias adicionales; sin embargo, no se dispone de datos concretos para establecer una comparación numérica.

## Limitaciones y advertencias

- El conjunto de entrenamiento es sintético y muy pequeño; los resultados no son representativos de dominios reales.
- El autor advierte explícitamente de que no debe usarse para decisiones consecuentes sin datos representativos, revisión experta y evaluación de nivel producción.
- Al ser un baseline léxico, la generalización semántica es limitada; se recomienda reemplazarlo o compararlo con embeddings de dominio a escala.
- No se documentan sesgos conocidos, pero la naturaleza sintética del dataset impide descartarlos.
- No se especifican idiomas soportados, por lo que el comportamiento multilingüe es desconocido.
- La licencia MIT permite uso comercial, pero la calidad del modelo no está validada para producción.
- No hay información sobre longitud de contexto ni latencia, lo que impide planificar despliegues con garantías.

## Enlaces

- Hugging Face: https://huggingface.co/RKB109/hybrid-semantic-search-20261225-model
- Dataset asociado: https://huggingface.co/datasets/RKB109/hybrid-semantic-search-20261225-dataset
- Repositorio GitHub con `train.py` y código de evaluación: no disponible (mencionado en la model card sin URL)
