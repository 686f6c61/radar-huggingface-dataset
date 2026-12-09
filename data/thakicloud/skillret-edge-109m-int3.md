# ThakiCloud/SKILLRET-Edge-109M-int3

## Resumen

SKILLRET-Edge-109M-int3 es un bi-encoder de 109,5 millones de parámetros especializado en la recuperación de habilidades (skill retrieval) para agentes. Lo desarrolla ThakiCloud y su función es seleccionar la habilidad adecuada de un catálogo a partir de una petición en lenguaje natural, devolviendo un ranking de candidatos mediante similitud de embeddings. Deriva por destilación de conocimiento del modelo profesor ThakiCloud/SKILLRET-Embedding-0.6B y está diseñado para ejecutarse en CPU junto al propio agente, sin depender de GPU.

El modelo base es una arquitectura BERT adaptada como bi-encoder con cabecera de sentence-transformers, orientada a extracción de características y recuperación densa. Esta variante concreta aplica cuantización de pesos int3 con grupos de tamaño 16, lo que reduce el artefacto empaquetado a 68,35 MB. El repositorio incluye además un `model.safetensors` con los valores de-cuantizados a fp16 para que cualquier instalación de transformers o sentence-transformers pueda cargarlo hoy mismo, aunque la inferencia por esa vía se ejecuta en aritmética fp32.

Su relevancia actual radica en el contexto de agentes que operan en dispositivos con recursos limitados: permite resolver la selección de herramientas o skills en local, con latencia de CPU y sin llamadas a servicios externos. Sobre la partición de test pública ThakiCloud/SKILLRET (4.392 consultas y 6.006 skills) obtiene un NDCG@10 de 78,04, un 99,4% del rendimiento del profesor de 0,6B medido bajo el mismo contrato de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT bi-encoder (sentence-transformers) para recuperación densa |
| Parametros totales | 109.482.240 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int3 con grupos de tamaño 16, min/max asimétrica, escalas y zero-points en fp16; el repo también distribuye safetensors de-cuantizado a fp16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (de-cuantizado a fp16) y model-int3-g16.bin (payload empaquetado int3) |

## Arquitectura y entrenamiento

El modelo es un bi-encoder basado en BERT con 109,5 millones de parámetros que codifica consultas y descripciones de skills en un espacio vectorial compartido, de modo que la relevancia se calcula con producto escalar entre embeddings normalizados. La recuperación se resuelve por similitud coseno sobre el catálogo de skills indexado, lo que permite precomputar los embeddings de las 6.006 skills y reducir la inferencia en producción al encoding de la consulta.

El entrenamiento se realizó por destilación de conocimiento desde ThakiCloud/SKILLRET-Embedding-0.6B con `kd_weight=0.7`, usando una pérdida InfoNCE multi-positiva con entre 1 y 3 golds por consulta, 12 épocas y scheduler coseno. La selección de época se hizo sobre un holdout disjunto por skill, sin usar la partición de test. La cuantización es group-wise asimétrica min/max con grupo de 16 y metadatos en fp16, con la misma estructura de bloque que un GGUF Q4_K/Q8_0. El payload empaquetado predicho fue de 68,594 MB frente a 68,350 MB reales en disco (0,36% de error). Es importante señalar que la ruta safetensors ejecuta aritmética fp32 y no emplea kernels enteros; el enrutado de los pesos empaquetados por un kernel INT real (llama.cpp, ONNX Runtime) no está medido.

## Capacidades

- Generación de embeddings de texto para recuperación densa de skills y documentos.
- Ranking de candidatos por similitud coseno sobre catálogos preindexados.
- Selección de habilidades para agentes a partir de peticiones en lenguaje natural.
- Ejecución en CPU sin GPU, apta para despliegue on-device junto al agente.
- Codificación de consultas sin prefijo de instrucción (contrato de consulta vacío registrado en `query_prefix.json`).
- No soporta generación de texto, tool calling, razonamiento multi-paso ni visión: es exclusivamente un modelo de representación.
- Capacidad monolingüe: solo inglés.

## Casos de uso

- Selección de herramientas en agentes locales: el agente codifica la petición del usuario y recupera las skills más afines de un catálogo preindexado, todo en CPU y sin salir del dispositivo, lo que evita exponer la consulta a servicios externos.
- Enrutado de intenciones en asistentes de escritorio: con 68,35 MB empaquetados, el modelo cabe en el binario de la aplicación y resuelve la clasificación de la petición hacia el módulo adecuado con latencia de CPU.
- Indexación de catálogos de plugins o APIs: se precomputan los embeddings de cada skill una sola vez y las consultas nuevas solo requieren un encoding, lo que mantiene el coste por petición bajo.
- Filtrado previo en pipelines RAG: actúa como recuperador de primera etapa sobre un catálogo de skills o documentos, reduciendo el número de candidatos que pasan a un modelo mayor o a un re-ranker.
- Agentes en entornos con restricciones de memoria: al ocupar 68,35 MB en int3, puede convivir con el modelo generador en dispositivos de gama baja donde un profesor de 0,6B no cabría.
- Búsqueda semántica de funcionalidades en documentación técnica: permite localizar la skill o el endpoint que corresponde a una descripción funcional escrita en inglés.
- Evaluación y experimentación en investigación sobre recuperación: su tamaño reducido y su licencia Apache 2.0 facilitan reproducir experimentos de destilación y cuantización sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados sobre la partición de test pública ThakiCloud/SKILLRET (revisión `a050ad2`, 4.392 consultas y 6.006 skills, NDCG@10):

| Variante | Tamano en disco | NDCG@10 | vs profesor |
|---|---|---|---|
| SKILLRET-Embedding-0.6B (profesor) | 1191,6 MB | 78,48 | — |
| fp16 | 219,0 MB | 79,18 ± 0,42 | 100,9% |
| int8 / g16 | 136,9 MB | 79,18 ± 0,42 | 100,9% |
| int4 / g16 | 82,0 MB | 79,21 ± 0,42 | 100,9% |
| int3 / g16 | 68,4 MB | 78,04 ± 0,44 | 99,4% |

El ±0,42 es el error estándar de la media del propio modelo sobre las consultas, no de la diferencia frente al profesor, y no se ejecutó ninguna prueba pareada contra este. La columna "vs profesor" es un cociente simple y no una afirmación de significación estadística. int8 e int4 no degradan la métrica; int3 cuesta 1,14 puntos porcentuales.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para inferencia en CPU.
- Almacenamiento: 68,35 MB para el payload empaquetado int3 y 219,0 MB para el safetensors de-cuantizado a fp16.
- GPU recomendadas: no aplica; cualquier GPU serviría para la ruta safetensors, pero no es el escenario objetivo.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: sentence-transformers y transformers para la ruta safetensors; text-embeddings-inference está entre las etiquetas del repositorio. El enrutado por llama.cpp u ONNX Runtime con kernels INT reales está contemplado pero no medido.
- Latencia y throughput: no disponibles en la información proporcionada. Las cifras de latencia del autor se midieron con la ruta safetensors en aritmética fp32 y no corresponden a velocidades de kernel entero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NDCG@10 (SkillRet) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKILLRET-Edge-109M-int3 | 109,5 M | No disponible | 78,04 | Apache 2.0 | Hugging Face |
| SKILLRET-Edge-109M (fp16) | 109,5 M | No disponible | 79,18 | Apache 2.0 | Hugging Face |
| SKILLRET-Embedding-0.6B (profesor) | 0,6 B (no confirmado en detalle) | No disponible | 78,48 | No disponible | Hugging Face |

No se dispone de datos de otros modelos de recuperación de skills comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe en inglés: las consultas en castellano no están cubiertas por el entrenamiento.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso; solo genera embeddings.
- Riesgo de recuperación errónea si el catálogo de skills contiene descripciones ambiguas o solapadas; el NDCG@10 de 78,04 implica que una parte relevante de los rankings no coloca la skill correcta en primera posición.
- El contrato de prefijo de consulta es crítico: el autor midió una variación de 8,84 puntos porcentuales en un mismo checkpoint por desajuste entre el prefijo usado en entrenamiento y en evaluación. Las consultas deben codificarse sin prefijo, tal como registra `query_prefix.json`.
- La ruta safetensors ejecuta aritmética fp32 y no aprovecha kernels enteros; el beneficio real de velocidad del formato int3 no está medido.
- La ventaja observada de 0,70 puntos sobre el profesor no ha sido validada con una prueba pareada de significación.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset ThakiCloud/SKILLRET, cuya licencia no se detalla en la información disponible.
- El modelo tiene 22 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy temprana y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/SKILLRET-Edge-109M-int3
- Modelo base: https://huggingface.co/ThakiCloud/SKILLRET-Edge-109M
- Profesor: https://huggingface.co/ThakiCloud/SKILLRET-Embedding-0.6B
- Dataset: https://huggingface.co/datasets/ThakiCloud/SKILLRET
- Blog técnico (inglés): https://thakicloud.com/tech-blog/en/llmops/skillret-small-family-cpu-skill-retrieval/
- Blog técnico (coreano): https://thakicloud.com/tech-blog/ko/llmops/skillret-small-family-cpu-skill-retrieval/
- Paper referenciado: arXiv 2605.05726
- Paper referenciado: arXiv 2609.16391
