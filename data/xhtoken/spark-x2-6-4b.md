# XHToken/Spark-X2.6-4B

## Resumen

Spark-X2.6-4B es un modelo de lenguaje compacto de 4.112.079.360 parámetros desarrollado por XHToken, orientado al despliegue en dispositivo (on-device) para tareas de agente en el mundo real. Se trata de la evolución de Spark-X2.5-4B y mantiene exactamente la misma arquitectura que su predecesor, de modo que las mejoras de capacidad provienen íntegramente del post-entrenamiento: codificación, flujos agénticos, contexto largo, multilingüismo y razonamiento. El modelo base sobre el que se afina es XHToken/Spark-X2.6-4B-Base.

El modelo se distribuye bajo licencia Apache 2.0, con soporte para inglés y chino, y está pensado para integrarse en aplicaciones que necesitan un LLM pequeño con control explícito del presupuesto de razonamiento. Incorpora tres niveles configurables de pensamiento (ninguno, bajo, alto), lo que permite ajustar el equilibrio entre latencia y calidad según la tarea. Su relevancia actual radica en que compite con modelos de aproximadamente 9B parámetros en tareas agénticas y de ingeniería de software, según las afirmaciones del autor.

La ficha se basa exclusivamente en la información disponible en el repositorio de Hugging Face y en los enlaces referenciados en la model card; los datos no publicados se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (variante propietaria "spark2_5", requiere código de modelo publicado y `transformers==4.57.1`); detalles internos no disponibles |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona mejoras en contexto largo, sin cifra) |
| Tipos de cuantizacion | no disponible en la model card principal; existe repositorio GGUF (`XHToken/Spark-X2.6-4B-GGUF`) con variantes INT8 mencionadas en informes |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

Spark-X2.6-4B emplea una arquitectura transformer con un identificador de arquitectura propio ("spark2_5") que requiere el código de modelo publicado por el autor y no funciona con versiones arbitrarias de Transformers. La model card es explícita: la arquitectura es idéntica a la de Spark-X2.5-4B y todas las ganancias de capacidad provienen del post-entrenamiento, no de cambios estructurales. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO.

La innovación técnica más destacable es el presupuesto de pensamiento controlable: tres niveles (ninguno, bajo, alto) que permiten a la aplicación decidir cuánto razonamiento interno se genera antes de la respuesta final. La model card advierte de un detalle crítico de implementación: el razonamiento y el texto final comparten la misma asignación de generación, por lo que un presupuesto insuficiente puede producir una respuesta final vacía. Se recomienda iniciar las extracciones cortas con el pensamiento desactivado y verificar la razón de parada. El modelo utiliza etiquetas think para delimitar el razonamiento.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con presupuesto configurable (ninguno, bajo, alto) mediante etiquetas think.
- Codificación y tareas de ingeniería de software, con mejoras sustanciales respecto a X2.5 según el autor.
- Flujos agénticos: uso complejo de herramientas, planificación multi-paso y ejecución de subtareas.
- Soporte de tool calling / function calling orientado a agentes y subagentes.
- Contexto largo (mejora declarada, sin cifra publicada).
- Extracción estructurada de datos con verificación de evidencia y fuentes citadas.
- Capacidades multilingües limitadas a inglés y chino.
- Ejecución en runtime local (llama.cpp / llama-server, según los enlaces de la model card).

## Casos de uso

- Agentes de escritorio o móvil con razonamiento acotado: el modelo permite fijar el nivel de pensamiento en "ninguno" para respuestas rápidas o en "alto" para planificación multi-paso, lo que encaja en dispositivos con recursos limitados donde la latencia importa.
- Extracción estructurada de documentos: con el pensamiento desactivado y validación de la razón de parada, el modelo puede extraer campos de textos y devolver JSON verificable, apoyándose en los flujos de evidencia descritos en la FAQ del autor.
- Subagentes dentro de pipelines mayores: la model card documenta su uso como subagente con presupuesto de razonamiento independiente y comprobación de evidencias antes de aceptar la finalización.
- Asistencia de codificación en local: con mejoras declaradas en software engineering, puede integrarse en editores o CLI para autocompletado, generación de parches y revisión, ejecutándose en GGUF sobre hardware de consumo.
- Atención al cliente bilingüe inglés-chino: conversaciones multi-turno con contexto largo, adecuado para mercados que requieren ambos idiomas y despliegue on-premise por la licencia Apache 2.0.
- Automatización de verificación documental: el modelo puede resolver registros citados y comprobar artefactos guardados, un patrón que el autor documenta con validadores y códigos de salida.
- Prototipado rápido de aplicaciones LLM: al ser un modelo de 4B con licencia permisiva, sirve para iterar en local antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card incluye una imagen de comparación de benchmarks (`benchmark_spark26_4b.svg`) y afirma que el modelo iguala o supera a modelos de aproximadamente 9B parámetros en tareas agénticas, pero no se proporcionan cifras numéricas en la información disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada: en BF16, los 4.112.079.360 parámetros ocupan aproximadamente 8,2 GB solo en pesos; con overhead de KV cache y activaciones, se recomienda al menos 12 GB. En cuantizaciones GGUF de 8 bits o 4 bits, la huella baja a rangos aproximados de 4-6 GB (estimación, no publicada por el autor).
- GPU recomendadas: A100 o H100 para despliegue en BF16 con concurrencia; RTX 4090 (24 GB) para BF16 en una sola GPU.
- GPU de consumo: cabe en tarjetas de 12 GB o más en BF16 ajustado, y en 8 GB con cuantización GGUF de 4 bits.
- Despliegue: Transformers con `transformers==4.57.1` y el código de modelo publicado; llama.cpp / llama-server para GGUF (el autor publica smoke checks); vLLM, TGI y Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. La model card advierte que la versión `5.0.0` de Transformers produce repetición de tokens con caché activada y desactivada, por lo que debe usarse `4.57.1` o una revisión con el parche propuesto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B | 4,11B | no disponible | Apache 2.0 | en, zh | Presupuesto de pensamiento configurable; afirmación de igualar modelos ~9B en tareas agénticas |
| Spark-X2.5-4B | 4B (aprox.) | no disponible | Apache 2.0 (presumible) | en, zh | Predecesor con arquitectura idéntica; X2.6 mejora solo por post-entrenamiento |
| Modelos ~9B de referencia | ~9B | no disponible | no disponible | no disponible | Citados por el autor como referencia de rendimiento, sin identificar |

No se dispone de datos numéricos de benchmarks para establecer una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Riesgo de respuesta final vacía: el razonamiento consume el mismo presupuesto que el texto final; con presupuestos cortos y pensamiento activo, la generación puede terminar sin respuesta visible. Verificar siempre la razón de parada.
- Bucles de razonamiento: la model card reconoce que el modelo puede revisitar la misma decisión repetidamente; debe detenerse el paso repetido y reintentar contra la evidencia concreta.
- Compatibilidad frágil con Transformers: la versión `5.0.0` falla (repetición de tokens) y requiere `4.57.1` o una revisión con el parche en revisión (PR #69). Esto limita la integración en stacks que dependan de versiones más nuevas.
- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: la propia model card insiste en exigir evidencia verificable y validadores con código de salida 0 antes de aceptar resultados de subagentes, lo que sugiere tasas de error no despreciables en extracción y citas.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas.
- Cifras de benchmark no publicadas en texto: las afirmaciones de rendimiento del autor no son verificables numéricamente con la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XHToken/Spark-X2.6-4B
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Repositorio GGUF: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF
- Guía de presupuesto de pensamiento: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/blob/main/THINKING-BUDGET.md
- FAQ de extracción estructurada: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/blob/main/FAQ.md
- Problemas conocidos de subagentes: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/blob/main/SUBAGENT-KNOWN-ISSUES.md
- Discusión del parche de Transformers (PR #69): https://huggingface.co/XHToken/Spark-X2.6-4B/discussions/69
- Ejecución CI de cuatro versiones: https://github.com/FenjuFu/Spark-X2.5/actions/runs/47824610452
- Wiki y FAQ del proyecto: https://github.com/XHToken/Spark-X2.6/wiki/FAQ
- Runtimes locales: https://github.com/XHToken/Spark-X2.6/wiki/FAQ#local-runtimes
- Discord: https://discord.gg/kTDE2Hg8aw
- Slack: https://join.slack.com/t/tokenspark/shared_invite/zt-432qf8l2f-5~dLyXv8uETr0P0UuC07nw
- YouTube: https://www.youtube.com/@SparkLLM
- dev.to: https://dev.to/sparkllm
- Bluesky: https://bsky.app/profile/sparkllm.bsky.social
- X: https://x.com/sparkllm
- Zhihu: https://www.zhihu.com/people/zhiikz7qh7m
