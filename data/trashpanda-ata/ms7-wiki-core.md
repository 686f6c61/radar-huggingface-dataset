# trashpanda-ata/ms7-wiki-core

## Resumen

Trashpanda MS7 Wiki Core es un conjunto de tres selectores de evidencia en inglés de 4.991.873 parámetros cada uno, publicados por trashpanda-ata dentro del proyecto Trashpanda (experimento COG-EXP-021). No es un modelo generativo: su tarea es decidir si debe leer el texto proporcionado o buscar en un índice, y a continuación determinar qué pasaje leer o si debe declinar la respuesta. Se apoya en un lector extractivo separado y en un índice de pasajes.

El paquete contiene tres variantes ("arms") denominadas `pre11`, `scratch11` y `scratch23`. `pre11` parte de un backbone BERT derivado de un cross-encoder TinyBERT-L2-v2 de MS MARCO, mientras que las otras dos se inicializan aleatoriamente. El tokenizador compartido procede del checkpoint original de MS MARCO bajo licencia Apache-2.0.

La relevancia actual es acotada pero concreta: es una publicación de investigación orientada a la selección de evidencia y al enrutamiento de consultas sobre Wikipedia, con pesos en SafeTensors, sin código remoto personalizado y con métricas locales detalladas en la model card. El repositorio ocupa 1,6 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en BERT (capas de cross-encoder TinyBERT-L2-v2 en `pre11`, sin pooler ni classifier; inicialización aleatoria en `scratch11` y `scratch23`) con rasgos adicionales de evidencia |
| Parametros totales | 4.991.873 por variante (tres variantes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en SafeTensors, sin cuantizaciones GGUF publicadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors en `weights/` (tres exportaciones de inferencia); checkpoints de estado en `states/` (26 checkpoints del SDK con optimizador, escalador, sampler y RNG); `manifest.json` con tamaños y SHA-256 |

## Arquitectura y entrenamiento

Cada modelo es una red de tipo BERT de 4.991.873 parámetros con cabeza de decisión propia. `pre11` se inicializa desde las capas BERT de `cross-encoder/ms-marco-TinyBERT-L2-v2`; en el proceso se eliminan el pooler y el clasificador originales, se añaden rasgos de evidencia, se configuran puntuación y acciones, y se entrena sobre vistas de Natural Questions. `scratch11` y `scratch23` usan el mismo tokenizador pero sin parámetros preentrenados.

Las variantes difieren en el paso de entrenamiento seleccionado: `pre11` y `scratch11` alcanzan su mejor estado en el paso 6250 (último en 11250), y `scratch23` en el paso 5000 (último en 10000). El repositorio incluye los 26 checkpoints de validación originales del SDK y el archivo `training.json` con historiales y hashes. No se documenta en la información disponible el número de tokens de entrenamiento ni el uso de RLHF o DPO; sí se indica que el entrenamiento se realizó sobre vistas de Natural Questions y que los términos del dataset están documentados en la dataset card.

## Capacidades

- Decisión de enrutamiento: elegir entre leer el texto suministrado o realizar una búsqueda sobre un índice de pasajes.
- Selección de evidencia: escoger qué pasaje leer cuando hay varios disponibles.
- Capacidad de declinar: el modelo puede rechazar responder si ningún pasaje es adecuado.
- Clasificación de utilidad del pasaje: la model card reporta métricas locales sobre resultados "helpful", "no" y "misleading".
- Integración con un lector extractivo externo mediante `CorePolicy` e `Index`.
- Formato de salida con traza (`route(...).trace`) para inspeccionar la decisión.
- Modelo en inglés, monotarea (no generativo).
- No soporta tool calling, agentes generales, visión, audio ni modo de pensamiento; no dispone de etiquetas think.

## Casos de uso

- Enrutamiento de consultas en RAG: el modelo decide si la pregunta puede responderse con el texto ya cargado o si conviene consultar el índice, lo que evita búsquedas innecesarias sobre contextos suficientemente informativos.
- Selección de pasajes en pipelines de retrieval: dado un conjunto de pasajes recuperados de Wikipedia, `CorePolicy` elige el más relevante para un lector extractivo, reduciendo el número de fragmentos enviados aguas abajo.
- Filtro de abstención: el modelo puede declinar cuando los pasajes disponibles no responden a la pregunta, lo que sirve para marcar consultas que requieren reescritura o escalamiento.
- Evaluación experimental de políticas de lectura: el paquete incluye los tres "arms" y umbrales de desarrollo en `controls/`, lo que permite reproducir comparaciones entre backbone preentrenado e inicialización aleatoria.
- Análisis de riesgos de evidencia engañosa: la model card resalta que `pre11` solo buscó en 7/96 entradas locales engañosas, lo que convierte al modelo en una pieza útil para estudiar cuándo un selector confía en evidencia incorrecta.
- Investigación reproducible: pesos tensor-equal a los mejores estados de cada variante, con hashes SHA-256 y checkpoints completos, permiten replicar experimentos en entornos de investigación controlados.
- Integración como componente de un sistema de preguntas y respuestas extractivas: combinado con un lector y un índice BM25, el modelo aporta la capa de decisión previa a la extracción de la respuesta.

## Benchmarks y rendimiento

Métricas locales de exactitud reportadas en la model card sobre entradas locales equilibradas (cada valor sobre 96):

| Arm | Inicialización | Mejor / último paso | Helpful | No | Misleading | Búsqueda en misleading |
|---|---|---:|---:|---:|---:|---:|
| `pre11` | MS MARCO backbone | 6250 / 11250 | 86 | 83 | 5 | 7/96 |
| `scratch11` | Aleatoria | 6250 / 11250 | 82 | 74 | 16 | no disponible |
| `scratch23` | Aleatoria | 5000 / 10000 | 85 | 77 | 16 | no disponible |

La model card indica además que, en las condiciones offline equilibradas, buscar siempre mediante BM25 con MiniLM obtuvo mejores resultados (313/384 frente a 249/384). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. No se evaluó ningún servicio en vivo.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 4.991.873 parámetros, los pesos en SafeTensors ocupan decenas de megabytes; la model card no publica una estimación de VRAM y la cuantización no está documentada, por lo que el dato no está disponible.
- GPU recomendadas: no disponibles; por tamaño, la inferencia cabe en GPUs de consumo general, aunque no se especifica ningún modelo concreto en la documentación.
- Compatibilidad con GPU de consumo: el tamaño de parámetros permite su ejecución en GPU de consumo estándar, pero no se aportan cifras de latencia ni de memoria pico.
- Opciones de despliegue: el código de referencia es un SDK propio en Python con PyTorch, `tokenizers`, `huggingface_hub` y `safetensors`, ejecutado con `PYTHONPATH=.:src`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Restricción importante: el repositorio ocupa 1,6 GB porque incluye 26 checkpoints completos en `states/`; para descarga de inferencia conviene limitarse a `weights/` y al tokenizador.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Inicialización | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Trashpanda MS7 Wiki Core (`pre11`, `scratch11`, `scratch23`) | Selector de evidencia y enrutador | 4.991.873 por variante | MS MARCO backbone / aleatoria | Apache-2.0 | Hugging Face y repositorio GitHub del proyecto |
| cross-encoder/ms-marco-TinyBERT-L2-v2 | Cross-encoder de reordenación | No disponible en la información proporcionada | MS MARCO | Apache-2.0 | Hugging Face |
| Búsqueda BM25 con MiniLM (línea base del proyecto) | Retriever + reordenador | No disponible | No disponible | No disponible | Línea base offline citada en la model card |

No se dispone de otros comparables directos en la información suministrada; la propia model card señala que la línea base BM25 con MiniLM supera a estas variantes en las condiciones offline evaluadas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, solo decisiones de enrutamiento y selección de pasaje; requiere un lector extractivo separado.
- No es un filtro de factualidad ni de seguridad; la model card lo describe explícitamente como una publicación de investigación.
- Advertencia explícita de la model card: no asumir que un párrafo relacionado responde a la pregunta. `pre11` solo buscó en 7 de 96 entradas locales engañosas.
- En las condiciones offline equilibradas, la línea base de búsqueda siempre con BM25 y MiniLM obtuvo 313/384 frente a 249/384 de estas variantes, por lo que el modelo no supera a una estrategia de búsqueda constante.
- No se evaluó ningún servicio en vivo; las métricas son locales y con tamaños de muestra reducidos (96 entradas por condición).
- Cobertura lingüística limitada exclusivamente al inglés.
- Licencia Apache-2.0 en pesos, código y tokenizador, sin restricciones adicionales de uso comercial documentadas; los términos del dataset de entrenamiento se remiten a la dataset card.
- Los checkpoints de `states/` incluyen estado de optimizador y RNG y deben cargarse con el loader del SDK, no con pickle sin restricciones.
- No hay datos de latencia, throughput ni memoria pico publicados, lo que dificulta dimensionar un despliegue en producción.
- El modelo no dispone de modo de pensamiento ni de etiquetas think; no debe esperarse razonamiento multi-paso explícito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trashpanda-ata/ms7-wiki-core
- Dataset de entrenamiento: https://huggingface.co/datasets/trashpanda-ata/ms7-wiki-data
- Informe del experimento COG-EXP-021: https://github.com/AtA-Systems/trashpanda/blob/b58468b42cbb6691d23499c37eed6603424f0936/reports/cognition/COG-EXP-021-report.md
- Implementación de referencia en GitHub: https://github.com/AtA-Systems/trashpanda/tree/b58468b42cbb6691d23499c37eed6603424f0936
- Backbone de partida de `pre11`: https://huggingface.co/cross-encoder/ms-marco-TinyBERT-L2-v2/tree/81d1926f67cb8eee2c2be17ca9f793c7c3bd20cc
