# wjixiang/harrier-oss-v1-0.6b-gguf

## Resumen

Harrier OSS v1 0.6B (GGUF Q8_0) es una cuantización en formato GGUF del modelo de embeddings `microsoft/harrier-oss-v1-0.6b`, publicada por el usuario `wjixiang`. Se trata de un modelo de extracción de características (feature-extraction) con 596.049.920 parámetros orientado a generar representaciones vectoriales de 1024 dimensiones para textos de hasta 512 tokens, empaquetado para su uso en el runtime de embeddings en CPU local Autonomics sobre llama.cpp build `b13729`.

El repositorio incluye únicamente los pesos cuantizados (`harrier-q8_0.gguf`, 639.453.792 bytes) y el tokenizador asociado, junto con los checksums SHA-256 verificados. La conversión se basa en la revisión `f9b9dc8d367d443f2479d27aa5d8d2850c0774ee` del modelo original de Microsoft y se distribuye bajo licencia MIT.

Su relevancia es acotada y práctica: sirve como artefacto listo para usar en pipelines de búsqueda semántica, RAG o clustering que necesiten ejecutar el modelo base sin GPU ni infraestructura de inferencia compleja, pero no incorpora mejoras respecto al modelo original ni aporta documentación técnica adicional. El repositorio registra 0 descargas y 0 likes en el momento de su publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer de embeddings, inferida por pipeline feature-extraction) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo, con token EOT final `151643`) |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`harrier-q8_0.gguf`, 639.453.792 bytes) + `tokenizer.json` |
| Dimension de embeddings | 1024 |
| Pooling | last-token pooling con normalizacion L2 |
| Revision del modelo base | f9b9dc8d367d443f2479d27aa5d8d2850c0774ee |
| Runtime de referencia | llama.cpp b13729 (Autonomics) |
| Tamano del repo | 0,7 GB |

## Arquitectura y entrenamiento

La información disponible es muy reducida: la model card solo documenta el proceso de cuantización, los archivos y sus checksums. No se describe la arquitectura del modelo base `microsoft/harrier-oss-v1-0.6b` (atendiendo al número de parámetros, 596.049.920, corresponde a un transformer de aproximadamente 0,6B parámetros, pero este dato no aparece explícito en la información proporcionada).

Tampoco se detallan los datos de entrenamiento, composición del dataset, ni si se empleó RLHF, DPO u otras técnicas de alineación. La única información técnica adicional es la relativa al post-procesado de embeddings: extracción mediante last-token pooling, normalización L2, ventana máxima de 512 tokens con token EOT final `151643` y salida de 1024 dimensiones. Para conocer la arquitectura y el entrenamiento reales sería necesario consultar el repositorio del modelo base.

## Capacidades

- Generación de embeddings de texto de 1024 dimensiones para tareas de similitud semántica, búsqueda y recuperación.
- Extracción de características (feature-extraction) en modo encoder, sin capacidad de generación de texto.
- Procesamiento de secuencias de hasta 512 tokens, con truncado y token EOT final `151643`.
- Normalización L2 de embeddings realizada por el modelo, apta para búsqueda con similitud coseno o producto escalar.
- Ejecución en CPU mediante llama.cpp (build `b13729`) sin necesidad de GPU, según reporta el autor.
- Sin soporte documentado de tool calling, function calling, agentes, multi-step reasoning, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Búsqueda semántica local en CPU: usar el GGUF con llama.cpp b13729 para generar embeddings de 1024 dimensiones de consultas y documentos, aplicando similitud coseno sobre índices de hasta 512 tokens por fragmento.
- Pipeline RAG sin GPU: el modelo puede integrarse en un pipeline de recuperación aumentada en servidores sin acelerador, generando embeddings de fragmentos de hasta 512 tokens con normalización L2 lista para comparación.
- Deduplicación y clustering de textos: al producir embeddings normalizados directamente, el modelo sirve para agrupar documentos cortos (correos, tickets, noticias) mediante K-means o jerárquico sin post-procesado adicional.
- Clasificación por similitud con ejemplos: generar embeddings de prototipos por clase y clasificar consultas entrantes por proximidad en espacio de 1024 dimensiones sin reentrenamiento.
- Recomendación de contenido basada en texto: vectorizar títulos y descripciones de 512 tokens y recuperar vecinos cercanos para recomendaciones tipo "contenido similar".
- Indexación offline en entornos aislados: al ser un archivo GGUF único con tokenizer incluido y checksums verificados, encaja en despliegues air-gapped donde no se puede descargar el modelo original desde el Hub.
- Chequeo de regresión de pipelines de embeddings: al fijar la revisión concreta del modelo base y los checksums de los archivos, permite reproducir exactamente los vectores generados en auditorías o experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MTEB, MMLU ni de ninguna tarea de evaluación, y el autor no documenta latencia, throughput ni calidad de recuperación frente al modelo base.

## Requisitos de hardware

- Tamaño del archivo de pesos: 639.453.792 bytes (alrededor de 0,64 GB para Q8_0), más `tokenizer.json` de 11,4 MB.
- VRAM estimada para inferencia: no disponible de forma explícita, pero con 0,6B parámetros en Q8_0 el modelo ocupa aproximadamente 0,6–0,8 GB de memoria efectiva, incluyendo buffers de contexto.
- GPU recomendadas: no documentadas. El autor hace referencia explícita a ejecución en CPU local.
- Cabe en cualquier GPU consumer con al menos 1 GB de memoria libre (RTX 3060, RTX 4090, GTX 1660, incluso iGPU con VRAM compartida), aunque no se reportan pruebas en estas plataformas.
- Opciones de despliegue: llama.cpp (build `b13729` como referencia del autor); no se documentan vLLM, Ollama, TGI ni servidores alternativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Ventana máxima de 512 tokens: impone un coste lineal por fragmento, adecuado para lotes grandes de textos cortos pero no para documentos largos sin splitting.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos de embeddings (como los de la familia BGE, E5, GTE o MPNet) ni datos de rendimiento que permitan un contraste objetivo. El único modelo relacionado presente en la información es su origen, `microsoft/harrier-oss-v1-0.6b`, del cual esta publicación es una cuantización Q8_0; la comparación entre ambos se limita al formato (GGUF frente a pesos del modelo base), la licencia (ambas MIT) y el empaquetado específico para llama.cpp.

## Limitaciones y advertencias

- Repositorio sin tracción: 0 descargas y 0 likes en el momento del registro; no existe evidencia pública de uso ni validación por parte de terceros.
- Cuantización Q8_0: introduce una degradación leve en la calidad de los embeddings respecto a los pesos originales en fp16/bf16; el autor no ofrece evaluación del impacto en recuperación.
- Ventana de 512 tokens: los textos más largos se truncan o requieren fragmentación en el pipeline del usuario, lo que puede perder contexto global.
- Requisito de last-token pooling y token EOT `151643`: el usuario debe respetar exactamente el procedimiento (añadir EOT final y hacer pooling por último token) o los embeddings no serán comparables con los del software Autonomics de referencia.
- Sin idiomas documentados: no hay confirmación de cobertura multilingüe más allá de lo que ofrezca el modelo base; no usar en entornos multilingües sin verificar previamente.
- Sin benchmarks ni métricas de calidad publicadas por el autor: cualquier decisión de producción debería acompañarse de una evaluación propia sobre el dominio objetivo.
- Licencia MIT del modelo base heredada: permisiva para uso comercial, pero conviene leer `MODEL-LICENSE.txt` del repositorio (1.334 bytes) por si el modelo base de Microsoft añade términos adicionales.
- Mantenimiento dudoso: el repositorio fue creado y actualizado en el mismo día (28/12/2026), lo que sugiere publicación puntual sin calendario de actualizaciones conocido.
- No es un modelo generativo: no puede usarse para generación de texto, chat, razonamiento ni tool calling pese a estar empaquetado con pesos tipo LLM.

## Enlaces

- Repositorio GGUF: https://huggingface.co/wjixiang/harrier-oss-v1-0.6b-gguf
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-0.6b
- Revision del modelo base: f9b9dc8d367d443f2479d27aa5d8d2850c0774ee
- Licencia del modelo (archivo en el repo): `MODEL-LICENSE.txt` (SHA-256 `5839ba2ecd30512ae6e507e26eae10aa38fec8f589e9c7343884676414bdfc64`)
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
