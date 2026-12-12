# vitalyff/Qwen3-Reranker-0.6B-GGUF

## Resumen

Qwen3-Reranker-0.6B-GGUF es la conversión a formato GGUF (precisión f16) del modelo de reranking Qwen3-Reranker-0.6B, desarrollado originalmente por el equipo Qwen de Alibaba. La conversión la firma el usuario vitalyff y está pensada para su uso con el modo de reranking de llama.cpp. El modelo resuelve la tarea de reordenar pasajes candidatos según su relevancia respecto a una consulta, una pieza clave en pipelines de recuperación aumentada (RAG) donde un primer recuperador devuelve decenas o cientos de documentos y un reranker afina el orden final.

Se trata de un transformer de 595.778.560 parámetros (aproximadamente 0,6 mil millones) que hereda la arquitectura de la familia Qwen3. El conversor de llama.cpp reconoce el modelo como reranker y conserva la cabeza clasificadora binaria ("yes"/"no") de la capa de salida, de dimensiones 1024 × 2. La licencia es Apache 2.0, lo que facilita su uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que ofrece una alternativa ligera y desplegable localmente para la etapa de reranking, con un coste computacional muy inferior al de modelos de mayor tamano. Según la model card, en las pruebas de calidad de búsqueda de lustre-scout se sitúa dentro del 4 % del rendimiento de Qwen3-Reranker-4B empleando una sexta parte del tiempo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), con cabeza clasificadora de reranking (1024 × 2) |
| Parametros totales | 595.778.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (unica incluida en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (f16) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-Reranker-0.6B, un transformer de la familia Qwen3 adaptado a la tarea de ranking de texto. En lugar de generar texto libre, el modelo emite una puntuación de relevancia binaria: la capa de salida se reduce a dos filas correspondientes a "yes" y "no", y la probabilidad de "yes" actúa como score de relevancia entre 0 y 1. La conversión a GGUF se realizó con `convert_hf_to_gguf.py --outtype f16` en el commit `b1b770d90` de llama.cpp, sin modificar los pesos, solo transformando el formato.

El conversor almacena además la plantilla de prompt de reranking con la instrucción por defecto del modelo: "Given a web search query, retrieve relevant passages that answer the query". En llama.cpp, para esta arquitectura el pooling de ranking termina con una softmax, de modo que el score servido es la probabilidad de "yes" y no un logit en bruto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Reranking de pasajes: puntúa la relevancia de un documento respecto a una consulta y devuelve un score entre 0 y 1.
- Integración con pipelines RAG: pensado para la segunda etapa de recuperación, tras un retriever inicial.
- Salida probabilística calibrada: al aplicar softmax sobre las filas "yes"/"no", el score es directamente interpretable como probabilidad.
- Servicio HTTP compatible: expuesto en el endpoint `/v1/rerank` al arrancar llama-server con la opción `--reranking`.
- Plantilla de instrucción configurable: incorpora la instrucción por defecto del modelo base, modificable en el prompt.
- Compatibilidad con endpoints: etiquetado como `endpoints_compatible` en Hugging Face.
- No es un modelo generativo: no produce texto libre, solo puntuaciones de ranking.

## Casos de uso

- Reranking en pipelines RAG: tras recuperar, por ejemplo, 100 fragmentos con un retriever vectorial, el modelo reordena los candidatos por relevancia real antes de pasarlos al LLM generador, mejorando la calidad de las respuestas y reduciendo el contexto enviado.
- Búsqueda empresarial interna: reordenar resultados de un buscador corporativo sobre documentación, wikis o correos, usando la instrucción por defecto adaptada a consultas de búsqueda web o internas.
- Atención al cliente con base de conocimiento: seleccionar los artículos más pertinentes para una consulta de usuario antes de que un modelo generativo componga la respuesta, con latencia baja gracias al tamano reducido.
- Filtrado de candidatos en sistemas de preguntas y respuestas: descartar pasajes irrelevantes puntuando cada par consulta-pasaje y aplicando un umbral sobre la probabilidad de "yes".
- Despliegue local o en el borde: al caber en formato f16 en entornos con recursos limitados y ejecutarse con llama.cpp, es apto para estaciones de trabajo sin GPU dedicada o para servicios autoalojados.
- Evaluación de calidad de recuperación: usar los scores como métrica para comparar retrievers o ajustar parámetros de chunking en un sistema de búsqueda.
- Prototipado rápido con llama-server: arrancar el servidor con `--reranking` y consumir el endpoint `/v1/rerank` desde cualquier cliente HTTP sin infraestructura adicional.

## Benchmarks y rendimiento

La model card no publica tablas de benchmarks estándar (MMLU, HumanEval, etc.), ya que no es un modelo generativo. El único dato de rendimiento declarado es cualitativo: en los casos de calidad de búsqueda de lustre-scout, el modelo se sitúa dentro del 4 % de Qwen3-Reranker-4B empleando una sexta parte del tiempo.

| Comparacion | Resultado declarado |
|---|---|
| Calidad frente a Qwen3-Reranker-4B (casos de lustre-scout) | dentro del 4 % |
| Tiempo de inferencia frente a Qwen3-Reranker-4B | aproximadamente 1/6 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 1,2 GB en f16, por lo que la inferencia requiere del orden de 1,5 GB de memoria, incluyendo overhead.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas consumer como RTX 3060, RTX 4060 o superiores son suficientes. También puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp (llama-server con `--reranking`), y cualquier runtime compatible con GGUF que soporte el modo reranking.
- Latencia y throughput: no se dispone de cifras absolutas; la model card solo indica que es aproximadamente seis veces más rápido que Qwen3-Reranker-4B en las pruebas de lustre-scout.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-Reranker-0.6B-GGUF (este) | 595,8 M | no disponible | Apache 2.0 | GGUF f16 | Conversion para llama.cpp, reranking local |
| Qwen3-Reranker-4B | no disponible | no disponible | Apache 2.0 (segun modelo base) | safetensors / GGUF | Mayor calidad, ~6x mas lento segun la model card |
| Qwen3-Reranker-0.6B (original) | 595,8 M | no disponible | Apache 2.0 | safetensors | Pesos originales en Hugging Face, sin convertir |

## Limitaciones y advertencias

- Modelo especializado en ranking: no genera texto ni responde preguntas; solo puntúa pares consulta-pasaje.
- Sesgos: al no publicarse detalles del dataset de entrenamiento del modelo base, no es posible evaluar sesgos conocidos; se recomienda auditar con datos propios.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el score puede ser poco fiable en dominios muy alejados de los datos de entrenamiento.
- Idiomas: no se especifican los idiomas soportados; la instrucción por defecto está en inglés, lo que puede afectar al rendimiento en castellano si no se adapta el prompt.
- Contexto: no se dispone de la longitud máxima de contexto, lo que limita la planificación de pasajes largos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- Conversión: solo se ofrece f16; no hay cuantizaciones menores (Q4, Q8) en este repo, lo que puede limitar despliegues con muy poca memoria.
- Fecha de creación del repo: 2026-12-12, sin descargas ni likes registrados en el momento de la consulta, lo que sugiere poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vitalyff/Qwen3-Reranker-0.6B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Version 4B del mismo autor: https://huggingface.co/vitalyff/Qwen3-Reranker-4B-GGUF
- llama.cpp (conversor y servidor): https://github.com/ggerganov/llama.cpp
