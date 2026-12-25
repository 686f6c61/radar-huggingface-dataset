# sanjayrajakumar/kgqa-path-reranker-metaqa

## Resumen

`sanjayrajakumar/kgqa-path-reranker-metaqa` es un cross-encoder BERT de 22,7 millones de parámetros que puntúa la relevancia de rutas de relaciones (paths) candidatas en el grafo de conocimiento MetaQA respecto a una pregunta en lenguaje natural. Lo publica Sanjay Rajakumar, junto con Gautham Sunil y Arjun Krishna M S, como parte de un proyecto de fin de carrera en el National Institute of Technology Calicut sobre question answering sobre grafos de conocimiento completos e incompletos.

El modelo resuelve un subproblema clásico de KGQA: dado un tema (entidad de partida) y varias rutas de uno a tres saltos, decidir qué ruta seguir para recuperar la respuesta. Funciona como re-ranker: recibe pares (pregunta, ruta verbalizada) y devuelve una puntuación sin normalizar por par, siendo la ruta con mayor puntuación la seleccionada. Es el equivalente para MetaQA de `sanjayrajakumar/kgqa-path-reranker-webqsp`, el otro modelo del mismo proyecto orientado a WebQSP.

Su interés radica en que sustituye heurísticas de ranking por un cross-encoder entrenado con pérdida listwise sobre 4.500 preguntas de MetaQA, y consigue un Hits@1 de 98,5 en el grafo completo (en una muestra de 3.000 preguntas de test), superando incluso escenarios de grafo incompleto con completado por reglas. Se publica bajo licencia Apache-2.0 y ocupa solo 0,1 GB en el repositorio.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cross-encoder BERT (MiniLM-L6), clasificación de secuencias con salida escalar por par |
| Parámetros totales | 22.713.601 (aproximadamente 22,7 M) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 64 tokens máximo en entrenamiento e inferencia (max_length=64) |
| Tipos de cuantización | No disponible en la model card; al ser safetensors y transformers, admite las cuantizaciones estándar de dicha librería (no verificadas por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder derivado de `cross-encoder/ms-marco-MiniLM-L-6-v2`, un BERT MiniLM de 6 capas y 22 M de parámetros. La entrada es un par (pregunta normalizada, ruta verbalizada) que se tokeniza junto con `max_length=64` y trunca en ese límite. La ruta se verbaliza reemplazando los guiones bajos por espacios, las relaciones inversas marcadas con `__inv` se leen como "is ... of" y las relaciones encadenadas se unen con " , then ". La salida es un único logit sin normalizar por par; las puntuaciones solo son comparables dentro de una misma pregunta.

El entrenamiento utiliza 4.500 preguntas de entrenamiento de MetaQA, 1.500 de cada conjunto 1-hop, 2-hop y 3-hop (muestreo con semilla 0). Las rutas doradas se recuperan del grafo buscando, entre las rutas del número de saltos de la pregunta, la que mejor coincide con las respuestas doradas (F1 ≥ 0,5), encontrándose para el 99,8 % de las preguntas. Los negativos son las demás rutas desde la entidad tema, y la mitad de cada muestra comparte alguna relación con una ruta dorada. El objetivo es entropía cruzada listwise, un positivo frente a 15 negativos, 2 épocas, optimizador AdamW, tasa de aprendizaje 3e-5, longitud máxima 64 y semilla 0. El script de entrenamiento está en `scripts/metaqa_run.py` del repositorio `Jayy1287/KGQA`.

## Capacidades

- Puntuación de rutas de relaciones (paths) de 1 a 3 saltos respecto a una pregunta en inglés.
- Selección de la ruta de mayor puntuación para responder la pregunta tras ejecutarla sobre el grafo.
- Manejo de relaciones inversas mediante la convención `__inv` verbalizada como "is ... of".
- Funcionamiento como re-ranker de candidatos generados por un recuperador previo (no genera rutas por sí mismo).
- Evaluación en grafo completo y en grafos incompletos con completado por reglas externas.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think); es un modelo de clasificación de pares.
- Capacidad multilingüe: solo inglés, y limitado al vocabulario de MetaQA.

## Casos de uso

- Recuperación de respuestas sobre el grafo de películas de MetaQA: combinar un recuperador de rutas candidatas con este cross-encoder para seleccionar la ruta correcta y ejecutarla sobre el grafo, sustituyendo heurísticas de ranking por una puntuación aprendida.
- Evaluación de sistemas KGQA en entornos de investigación: usar el modelo como referencia para comparar la calidad de rutas candidatas frente a métodos basados en reglas o embeddings de grafo.
- Depuración de pipelines de question answering sobre grafos: inspeccionar las puntuaciones por ruta para entender por qué el sistema elige una ruta incorrecta y aislar si el fallo está en el recuperador o en el re-ranker.
- Prototipado de asistentes de consulta sobre catálogos estructurados (películas, directores, actores) con preguntas de plantilla similares a las de MetaQA, como prueba de concepto con coste computacional mínimo.
- Experimentos de robustez ante grafos incompletos: evaluar cómo se degrada el rendimiento cuando se eliminan aristas o hechos completos, útil para estudios de completado por reglas.
- Integración como componente de re-ranking en sistemas de búsqueda estructurada en inglés: el formato de entrada (par pregunta/path verbalizado) permite encajarlo en pipelines de dos etapas similares a los cross-encoder estándar de recuperación.

## Benchmarks y rendimiento

Hits@1 medido sobre 3.000 preguntas de test de MetaQA (1.000 por cada nivel de salto, muestreo con semilla 0), ejecutando las rutas seleccionadas sobre el grafo:

| Escenario | Hits@1 |
|---|---|
| Grafo completo (1-hop / 2-hop / 3-hop) | 98,5 (96,2 / 99,9 / 99,5) |
| Medio grafo, aristas eliminadas de forma independiente, con completado por reglas | 76,4 |
| Medio grafo, hechos completos eliminados, con completado por reglas | 62,4 |

La ruta de mayor puntuación del re-ranker es una ruta dorada en el 99,5 % de las preguntas de test sobre el grafo completo. En los grafos a la mitad, el re-ranker sigue eligiendo la ruta correcta y la pérdida se concentra en preguntas cuya ruta fue eliminada del grafo.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en fp32 (22,7 M de parámetros, unos 90 MB de pesos) más los buffers de activación; el tamaño del repositorio es de 0,1 GB.
- GPU recomendadas: cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es más que suficiente; también cabe en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con más de 1 GB de VRAM, y funciona en CPU a velocidad aceptable.
- Opciones de despliegue: transformers, text-embeddings-inference (etiqueta `text-embeddings-inference` en el repositorio), construcción de endpoints compatibles (`endpoints_compatible`), y exportación a ONNX/quantización mediante herramientas estándar de la librería.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanjayrajakumar/kgqa-path-reranker-metaqa | 22,7 M | 64 tokens | Re-ranking de rutas KGQA sobre MetaQA | Apache-2.0 | Hugging Face |
| sanjayrajakumar/kgqa-path-reranker-webqsp | No disponible en la información disponible | No disponible | Re-ranking de rutas KGQA sobre WebQSP | No disponible en la información disponible | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L-6-v2 (modelo base) | 22,7 M | 512 tokens | Re-ranking de pasajes web | Apache-2.0 | Hugging Face |

El modelo base usa el mismo tamaño y arquitectura, pero está entrenado para pasajes MS MARCO en lugar del dominio de grafos de conocimiento de MetaQA; el modelo publicado especializa sus pesos en el vocabulario de relaciones de nueve tipos de MetaQA.

## Limitaciones y advertencias

- Entrenado con las preguntas de plantilla y las nueve relaciones de MetaQA; no transfiere a otros grafos sin reentrenamiento.
- Evaluado sobre una muestra de 3.000 de las 39.093 preguntas de test, no sobre el conjunto completo.
- Solo inglés; la normalización lowercase y la eliminación de puntuación son parte del pipeline esperado.
- La longitud máxima es de 64 tokens, lo que trunca preguntas o rutas más largas.
- Las puntuaciones son logits sin normalizar y solo son comparables dentro de una misma pregunta; no interpretarlas como probabilidades entre preguntas distintas.
- Riesgo de alucinación: el modelo no genera texto libre, pero puede elegir una ruta incorrecta cuando el grafo no contiene la respuesta; no hay calibración reportada.
- No se ha publicado análisis de sesgos demográficos ni de dominio.
- Licencia Apache-2.0: permitido el uso comercial con las obligaciones de atribución estándar.
- El dataset MetaQA (Zhang et al., AAAI 2018) está bajo Creative Commons Attribution 3.0; no se redistribuye ningún dato en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/sanjayrajakumar/kgqa-path-reranker-metaqa
- Modelo hermano sobre WebQSP: https://huggingface.co/sanjayrajakumar/kgqa-path-reranker-webqsp
- Repositorio del proyecto KGQA: https://github.com/Jayy1287/KGQA/tree/dev
- Script de entrenamiento: https://github.com/Jayy1287/KGQA/blob/dev/scripts/metaqa_run.py
- Documento de investigación: https://github.com/Jayy1287/KGQA/blob/dev/research/RESEARCH.md
- Cita del proyecto: https://github.com/Jayy1287/KGQA/blob/main/CITATION.cff
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2
- Dataset MetaQA: https://github.com/yuyuz/MetaQA
