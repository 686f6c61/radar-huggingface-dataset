# nuvoid/radiance-hs-rerank-1

## Resumen

`nuvoid/radiance-hs-rerank-1` es un contenedor en formato Radiance (RAD2) del modelo `hindsight-ai/hs-rerank-1`, un reranker de recuperación (recall reranker) perteneciente al sistema de memoria Hindsight. No es un modelo nuevo ni un ajuste fino: se trata de una conversión de los pesos originales de `hindsight-ai/hs-rerank-1` (publicados bajo licencia MIT) al formato nativo del motor de inferencia Radiance 2.9.0, realizada por el usuario `nuvoid` el 9 de diciembre de 2026 con la herramienta `rad-convert`.

El modelo subyacente emplea arquitectura `modernbert`, una familia de encoders transformer modernos con atención de contexto largo, y su función es reordenar (rerank) los candidatos devueltos por una búsqueda previa en un pipeline de recuperación de memoria o RAG. Radiance 2.9.0 lo sirve en el endpoint `POST /v1/rerank` con una interfaz compatible con Cohere y vLLM (no con TEI), lo que facilita su integración en cadenas de recuperación existentes.

Su relevancia es operativa más que algorítmica: el repositorio ocupa unos 0,2 GB (el archivo `.rad` pesa 227 MiB / 238.138.112 bytes), se carga en aproximadamente 0,5 s con un consumo residente de unos 0,30 GiB y puede convivir con un modelo generativo grande en la misma máquina. Está pensado para despliegues de memoria a largo plazo donde el reranking debe ser barato y permanente, no para generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modernbert (encoder transformer, según metadatos del contenedor RAD2) |
| Parametros totales | no disponible (el repo pesa 0,2 GB en bf16, lo que orienta a un modelo de cientos de millones de parámetros, pero no se declara el número exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (valor de `max-model-len` en la configuración de ejemplo del autor) |
| Tipos de cuantizacion | bf16 (siete reglas `cast dtype=bf16` aplicadas sobre los pesos originales en f32); no se documentan otros formatos cuantizados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | RAD2 (contenedor nativo de Radiance, archivo `hs-rerank-1.rad`); no se publican safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo es un encoder `modernbert` utilizado como reranker de recuperación. La model card no detalla el número de capas, dimensiones ocultas ni cabezas de atención, ni tampoco el proceso de entrenamiento del modelo original: no se indica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Lo único documentado es que los pesos upstream provienen de `hindsight-ai/hs-rerank-1` en formato sentence-transformers en precisión f32, y que la conversión a Radiance los transforma a bf16 mediante siete reglas `cast dtype=bf16` y añade el metadato `retrieval.type=rerank`.

La innovación técnica de este repositorio no está en el modelo sino en el empaquetado: el contenedor RAD2 permite cargar el reranker en aproximadamente 0,5 s con unos 0,30 GiB de memoria residente, y el motor Radiance 2.9.0 lo expone con una API `/v1/rerank` de forma compatible con Cohere y vLLM. El autor incluye el hash SHA-256 del archivo (`26a82d4c1b3f26277e621959e1c427b969cc45bf8aab711239baf6372947eb67`) y una etiqueta de procedencia que lo distingue de una salida estándar de `rad-convert`.

## Capacidades

- Reranking de candidatos: puntúa y reordena una lista de documentos o recuerdos devueltos por una búsqueda previa, típico de pipelines de recuperación en sistemas de memoria (Hindsight) o RAG.
- Interfaz de servicio: se expone en `POST /v1/rerank` con esquema compatible con Cohere y vLLM, lo que permite integrarlo como proveedor `cohere` en cadenas de recuperación existentes.
- Contexto de hasta 8192 tokens, adecuado para pasajes y consultas de longitud media-larga.
- Procesamiento por lotes: la configuración de ejemplo fija `max-num-seqs: 32` y `max-num-batched-tokens: 8192`, lo que indica soporte de batching concurrente.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes: es un modelo de scoring, no un generador.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Reranking en sistemas de memoria a largo plazo: Hindsight apunta su cadena de recall reranker a `http://<host>:8084/v1/rerank` con proveedor `cohere`; el modelo reordena los recuerdos recuperados antes de pasarlos al modelo generativo, mejorando la precisión del contexto inyectado.
- RAG de documentación técnica: tras una búsqueda vectorial o léxica que devuelve decenas de fragmentos, el reranker puntúa cada par consulta-pasaje y selecciona los más relevantes para el prompt final, reduciendo el ruido y el coste de tokens.
- Búsqueda empresarial sobre corpus internos: integrado detrás de un motor de búsqueda híbrido, reordena resultados de intranet, tickets o wikis con contexto de hasta 8192 tokens por par.
- Coexistencia con un LLM generativo en la misma GPU: el autor lo ha medido junto a un Qwen4-35B-A3B residente en 2x AMD R9700; al ocupar unos 0,30 GiB y cargar en ~0,5 s, es viable mantenerlo siempre cargado en el mismo nodo que el generador.
- Filtrado de candidatos en pipelines de agentes: antes de que un agente consuma resultados de una herramienta de búsqueda, el reranker descarta los irrelevantes y reduce el número de pasos de razonamiento desperdiciados.
- Evaluación offline de cadenas de recuperación: al servir una API compatible con Cohere, se puede sustituir un reranker externo por este contenedor local para medir métricas de ranking (nDCG, MRR) sin depender de servicios en la nube.
- Despliegue en flotas con Radiance: la entrada `fleet.yaml` de ejemplo (`tp: 1`, `priority: 50`, `max-num-seqs: 32`) permite incorporarlo a una flota existente de Radiance 2.9.0 sin cambios de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento documentado es operativo: carga en aproximadamente 0,5 s, con unos 0,30 GiB de memoria residente, medido junto a un Qwen4-35B-A3B en 2x AMD R9700. No se reportan latencias por petición, throughput ni métricas de calidad de ranking.

## Requisitos de hardware

- VRAM estimada: unos 0,30 GiB en residente según la medición del autor; el archivo `.rad` en disco ocupa 227 MiB (238.138.112 bytes).
- GPU recomendadas: el autor lo ha probado en 2x AMD R9700; al ser un modelo pequeño en bf16, cabe en cualquier GPU con al menos ~1 GB de VRAM libre, incluidas GPUs de consumo.
- Cabe en GPU de consumo: sí, con amplio margen; el cuello de botella no es la memoria sino la necesidad de ejecutar el motor Radiance 2.9.0.
- Opciones de despliegue: Radiance 2.9.0 (formato nativo RAD2, endpoint `/v1/rerank`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este contenedor. La API es compatible con el cliente de Cohere.
- Latencia y throughput: no disponibles; solo se conoce el tiempo de carga (~0,5 s) y la configuración de batching (`max-num-seqs: 32`, `max-num-batched-tokens: 8192`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nuvoid/radiance-hs-rerank-1 | no disponible (repo de 0,2 GB en bf16) | 8192 | RAD2 | MIT | Hugging Face, conversión comunitaria |
| hindsight-ai/hs-rerank-1 | no disponible | no disponible | sentence-transformers (f32) | MIT | Hugging Face, modelo original |
| Rerankers modernbert de la comunidad (p. ej. bge-reranker-v2-m3, jina-reranker) | no disponible en esta ficha | no disponible en esta ficha | safetensors / GGUF | variable | Hugging Face |

La comparación directa con alternativas solo es posible a nivel de formato y licencia: este repositorio es una conversión del modelo original de `hindsight-ai` y no aporta cambios en pesos ni en calidad de ranking. Frente a rerankers genéricos como los de la familia bge o jina, no hay datos de benchmarks en la información disponible que permitan comparar rendimiento.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: cualquier limitación del `hindsight-ai/hs-rerank-1` original se hereda sin cambios.
- No se documentan idiomas soportados; no se puede asumir buen rendimiento en castellano sin evaluarlo.
- No hay benchmarks publicados: la calidad del ranking frente a alternativas es desconocida.
- Dependencia del motor Radiance 2.9.0: el contenedor RAD2 no es portable a vLLM, llama.cpp, Ollama ni TGI según la información disponible; el despliegue queda atado a Radiance.
- La API `/v1/rerank` es compatible con Cohere y vLLM, pero explícitamente no con TEI, lo que puede requerir adaptar clientes existentes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción más allá de la flota del autor.
- Riesgo de alucinación: no aplica en el sentido generativo (es un modelo de scoring), pero un reranker puede ordenar mal pasajes ambiguos; la calidad depende de los candidatos que reciba.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; no impone restricciones adicionales conocidas.
- Los pesos originales están en f32 y se convierten a bf16; no se documenta una evaluación del impacto de esa conversión en la precisión del ranking.
- El hash SHA-256 publicado permite verificar la integridad del archivo `.rad`, pero no hay firma criptográfica ni atestación de procedencia más allá de la etiqueta del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nuvoid/radiance-hs-rerank-1
- Modelo original: https://huggingface.co/hindsight-ai/hs-rerank-1
- Perfil del autor de la conversión: https://huggingface.co/nuvoid
- Perfil del autor original: https://huggingface.co/hindsight-ai
- Imagen del motor Radiance citada en la model card: `stilldeadcode/radiance:2.9.0` (no se proporciona URL directa en la información disponible)
