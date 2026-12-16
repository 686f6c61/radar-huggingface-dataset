# rafy2342/rag-golden-eval

## Resumen

RAG Golden Eval es un conjunto de evaluación dorado (golden set) de autoría propia, compuesto por 12 preguntas sobre un corpus de 14 fragmentos, acompañado de un recuperador y evaluador TF-IDF sin dependencias externas que informa de las métricas Recall@5, NDCG@5 y MRR. Lo desarrolla el usuario rafy2342 y se publica en Hugging Face bajo el identificador `rafy2342/rag-golden-eval`.

No es un modelo de lenguaje ni una red neuronal entrenada: es un artefacto de evaluación y código auxiliar pensado como puerta de regresión barata en pipelines de RAG. Su utilidad radica en que permite detectar cambios de puntuación antes de ejecutar evaluaciones costosas, por ejemplo al cambiar de embedder o al modificar un alias de índice. Al ser un conjunto de datos y un script, no tiene arquitectura de transformer, parámetros ni ventana de contexto en el sentido habitual.

La relevancia actual es la de un recurso ligero para integrar en CI: si las métricas del recuperador de juguete se mueven, se investiga antes de lanzar una evaluación completa con modelos densos. El repositorio incluye resultados generados automáticamente por `eval.py`, no escritos a mano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica; conjunto de datos de evaluación y script TF-IDF en Python sin dependencias |
| Parametros totales | No aplica (no es un modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no procede) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 para el código; CC-BY-4.0 para el corpus y el golden set |
| Formato de pesos | No aplica; datos en JSONL (`data/golden.jsonl`) y resultados en JSON (`results/sample-eval.json`) |

## Arquitectura y entrenamiento

El artefacto no emplea una arquitectura de aprendizaje profundo. Consta de tres piezas: un corpus de 14 fragmentos, un golden set de 12 preguntas con identificadores de fragmento relevante, y un script `eval.py` que implementa un recuperador TF-IDF y calcula Recall@5, NDCG@5 y MRR en dos modos de segmentación (documento completo y división por frases). No hay entrenamiento, ajuste fino ni datos de RLHF/DPO.

La innovación técnica es de ingeniería más que de modelado: se evita cualquier dependencia externa para que el script pueda ejecutarse en entornos de CI mínimos, y los resultados se generan siempre ejecutando el código, de modo que no hay cifras introducidas manualmente. El diseño está orientado a servir de control de regresión reproducible.

## Capacidades

- Evaluación de recuperación con métricas Recall@5, NDCG@5 y MRR sobre un golden set de 12 preguntas y 14 fragmentos.
- Recuperador TF-IDF sin dependencias externas, ejecutable con Python 3.
- Dos modos de segmentación del corpus: documento completo y división por frases.
- Extensión del golden set mediante la edición de `data/golden.jsonl` con preguntas propias.
- Generación de resultados en JSON (`results/sample-eval.json`) para su inspección o integración en CI.
- No incluye generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Puerta de regresión en CI para sistemas RAG pequeños: ejecutar `eval.py` en cada cambio de configuración y comparar Recall@5, NDCG@5 y MRR contra la línea base almacenada en `results/sample-eval.json`; si las métricas se desvían, se detiene el pipeline antes de lanzar evaluaciones costosas.
- Validación previa al cambio de embedder: usar el recuperador TF-IDF como referencia fija y comprobar que el nuevo encoder, evaluado con las mismas métricas, no degrada la recuperación sobre el golden set.
- Comprobación antes de modificar un alias de índice en producción: ejecutar el script tras el cambio de índice para detectar alteraciones en el orden de recuperación de los 14 fragmentos.
- Banco de pruebas para métricas de recuperación: servir de ejemplo reproducible de implementación de Recall@5, NDCG@5 y MRR sin dependencias, útil para validar implementaciones propias.
- Ampliación a dominios propios: sustituir el corpus y añadir preguntas en `data/golden.jsonl` manteniendo los identificadores de fragmento relevantes para construir un golden set específico de un proyecto.
- Formación y documentación interna: mostrar al equipo cómo estructurar un golden set mínimo y un evaluador reproducible antes de adoptar frameworks de evaluación más pesados.
- Control de calidad de segmentación: comparar los modos de documento completo y división por frases para decidir qué estrategia de chunking produce mejores métricas en el corpus de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio indica que las cifras de `results/` se generan ejecutando `eval.py` y que deben reproducirse con los comandos del repositorio; no se incluyen valores concretos en la información proporcionada.

## Requisitos de hardware

- VRAM: no aplica; no hay inferencia de red neuronal.
- GPU recomendadas: no aplica; el script es CPU-only.
- GPU de consumo: no aplica.
- Despliegue: ejecución directa con `python3 eval.py`; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al tratarse de TF-IDF sobre 14 fragmentos y 12 preguntas, el coste esperado es mínimo, pero no se proporcionan mediciones.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada alternativas comparables de golden sets mínimos con recuperador TF-IDF sin dependencias.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni puntúa fidelidad o calidad de generación; la model card lo declara explícitamente fuera de alcance.
- No incluye embeddings densos; el usuario debe aportar su propio encoder si quiere evaluar recuperación densa con las mismas métricas.
- El golden set es muy pequeño (12 preguntas, 14 fragmentos), por lo que las métricas tienen alta varianza y no son representativas de corpus grandes.
- Los resultados dependen del corpus y de las preguntas de autoría propia; no son comparables con benchmarks públicos.
- Los identificadores de fragmento relevantes deben mantenerse honestos al ampliar `data/golden.jsonl`; errores en ellos invalidan las métricas.
- Licencia dual: Apache-2.0 para el código y CC-BY-4.0 para el corpus y el golden set; conviene respetar la atribución en el segundo caso.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin comunidad ni mantenimiento verificable.
- No se declaran idiomas soportados; el contenido del corpus y las preguntas no se detallan en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/rafy2342/rag-golden-eval
