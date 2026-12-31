# onemunanoyo/Qwen4-35B-A3B-Gyro-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Gyro-Abliterated-GGUF es una recopilación de cuantizaciones GGUF del modelo Qwen4-35B-A3B-Gyro, una variante de arquitectura MoE (mixture of experts) con 35.896.231.808 parámetros totales y 3.000 millones de parámetros activos por token según la nomenclatura A3B. La publica el usuario onemunanoyo en Hugging Face a partir del modelo base agentionai/Qwen4-35B-A3B-Gyro-GGUF, y añade un proceso de "abliteration" (eliminación selectiva de direcciones de pesos asociadas a rechazos) sobre las cuantizaciones existentes del upstream.

El problema que resuelve es doble: por un lado, ofrece versiones cuantizadas ligeras (16,89 GB y 12,19 GB) que caben en GPU de consumo y en equipos con poca VRAM; por otro, elimina parte de los comportamientos de rechazo típicos del modelo alineado. Es relevante ahora porque demuestra el flujo de trabajo de cuantización y modificación de pesos sobre modelos MoE de nueva generación, aunque el propio repositorio advierte de que el método de abliteration aplicado no está documentado tensor a tensor.

Los archivos publicados emplean el formato Gyro, un esquema de cuantización propietario que requiere un runtime con soporte de tipos de tensor Gyro y de la transformada de Hadamard Prism, además de una tabla n-gram (PLE) externa. No se dispone de información sobre el modelo original más allá de los metadatos del Hub y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts); detalles de capas y configuración no disponibles |
| Parametros totales | 35.896.231.808 (metadatos del Hub) |
| Parametros activos | 3.000 millones (según nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Gyro-L (16,89 GB) y Gyro-M (12,19 GB); variantes no-PLE que requieren tabla n-gram externa |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con tipos de tensor Gyro y transformada de Hadamard Prism) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de 35.896.231.808 parámetros totales, publicado por agentionai bajo el nombre Qwen4-35B-A3B-Gyro-GGUF. La nomenclatura sugiere 35.000 millones de parámetros totales y 3.000 millones activos, lo que permite inferencia con un coste computacional muy inferior al de un modelo denso del mismo tamaño. La model card no documenta el número de expertos, el número de capas, la dimensión oculta ni la longitud de contexto.

La contribución de este repositorio es la cuantización en formato Gyro, un esquema que combina cuantización de pesos con una transformada de Hadamard Prism para reducir el error de cuantización. Los archivos son variantes "no-PLE": no incluyen la tabla de n-gramas PLE (probablemente "prediction-level encoding" o similar), que debe cargarse por separado desde el repositorio agentionai/Qwen4-35B-A3B-AP-GGUF (archivo Q8_0-PLE.gguf recomendado). Sobre esta base se aplica un proceso de abliteration cuyos tensores editados, capas afectadas y pesos modificados aparecen como "Not recorded" en la model card; los tensores MTP (multi-token prediction) se conservan sin cambios respecto al upstream. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional (pipeline_tag: text-generation, tag "conversational").
- Razonamiento y generación de código: capacidades esperables de la familia Qwen, aunque no documentadas en la model card.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentado; el campo de idiomas figura como no disponible.
- Modo de razonamiento explícito (etiquetas think): no documentado.
- Visión, audio u otras modalidades: no disponibles.
- Comportamiento "abliterated": se reduce la tendencia a rechazar peticiones, aunque la model card no cuantifica el efecto ni documenta el método.

## Casos de uso

- Inferencia local en equipos con GPU de consumo: con 12,19 GB (Gyro-M) o 16,89 GB (Gyro-L), el modelo puede ejecutarse en tarjetas de 16 GB o 24 GB con el runtime adecuado, un caso típico para desarrollo y pruebas sin acceso a clústeres.
- Despliegue en servidores sin GPU dedicada: al ser GGUF y estar probado en llama.cpp (build b12977, CPU), permite servir el modelo en CPU para cargas de baja concurrencia o entornos air-gapped.
- Evaluación de cuantización y ablación: útil para investigadores que comparan el efecto de la cuantización Gyro y de la abliteration sobre perplejidad y calidad de generación, ya que el repositorio publica checksums y un archivo EVALUATION.md.
- Prototipado de asistentes conversacionales con menos restricciones: el proceso de abliteration reduce los rechazos, lo que puede interesar en entornos de investigación donde se requiere explorar respuestas sin filtros añadidos, siempre con revisión de contenido.
- Investigación sobre arquitecturas MoE: los 3.000 millones de parámetros activos permiten estudiar el comportamiento de modelos MoE grandes en hardware limitado.
- Integración en pipelines de generación de texto por lotes: el formato GGUF facilita el uso en herramientas como llama.cpp o wrappers compatibles con archivos cuantizados para tareas de transcripción, resumen o clasificación con prompts controlados.

## Benchmarks y rendimiento

La model card remite a EVALUATION.md para las tablas completas, pero la información proporcionada no incluye resultados numéricos de benchmarks (MMLU, HumanEval, GSM8K, perplejidad, etc.). Tampoco se ofrecen comparaciones con modelos similares.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los tamaños de archivo son 16,89 GB (Gyro-L) y 12,19 GB (Gyro-M) en GB decimales; la model card advierte de que no equivalen a requisitos de RAM o VRAM. En la práctica, añadir el contexto, la tabla PLE externa y el overhead del runtime eleva el consumo por encima del tamaño del archivo.
- GPU recomendadas: no disponibles explícitamente; como orientación basada en el tamaño, Gyro-M encaja en GPU de 16 GB (RTX 4080, RTX 4090) y Gyro-L requiere 24 GB (RTX 4090, A10G) o más, siempre que el runtime soporte Gyro.
- GPU de consumo: sí es viable con Gyro-M en tarjetas de 16 GB y con Gyro-L en tarjetas de 24 GB; no hay datos oficiales de rendimiento en estas tarjetas.
- Opciones de despliegue: llama.cpp con soporte de decodificación Gyro (build b12977 probado en CPU con MTP desactivado durante la evaluación de perplejidad). Se requiere soporte de tipos de tensor Gyro y de la transformada de Hadamard Prism. No hay información sobre soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La única referencia es que la evaluación se realizó en llama.cpp con compilación CPU y MTP desactivado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Gyro-Abliterated-GGUF (este) | 35.896.231.808 totales / 3.000 millones activos (según nomenclatura) | no disponible | Apache-2.0 | GGUF con cuantización Gyro | 5.645 descargas, 1 like; requiere runtime con soporte Gyro |
| agentionai/Qwen4-35B-A3B-Gyro-GGUF (base de este repositorio) | 35.896.231.808 totales | no disponible | Apache-2.0 | GGUF con cuantización Gyro | Upstream directo, sin abliteration |
| agentionai/Qwen4-35B-A3B-AP-GGUF | no disponible | no disponible | no disponible | GGUF con cuantización estándar Q8_0 y PLE | Repositorio de origen de la tabla PLE Q8_0 |

No se dispone de datos de benchmarks ni de otros modelos de la misma categoría para comparar rendimiento o contexto.

## Limitaciones y advertencias

- La model card no documenta qué tensores fueron editados por la abliteration ("Not recorded"): la magnitud del efecto sobre el modelo y el riesgo de degradación son desconocidos.
- La abliteration puede aumentar la tendencia a generar contenido no deseado o a ignorar instrucciones de seguridad; no debe usarse en producción sin filtros adicionales.
- No hay información sobre datos de entrenamiento, sesgos conocidos, idiomas ni contextos de uso previstos.
- La longitud de contexto no está documentada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el propio repositorio no ofrecen garantías sobre calidad, exactitud ni comportamiento.
- Los archivos no-PLE requieren la tabla n-gram PLE externa; sin ella, el modelo no puede cargarse correctamente.
- El formato Gyro exige un runtime compatible con sus tipos de tensor y con la transformada de Hadamard Prism; llama.cpp estándar sin ese soporte no servirá.
- El proceso de evaluación documentado usa CPU y MTP desactivado, por lo que no refleja el rendimiento típico en GPU ni con MTP activo.
- Los tamaños de archivo están en GB decimales y no equivalen a requisitos de memoria; es necesario añadir el overhead del contexto y de la tabla PLE.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Gyro-Abliterated-GGUF
- Modelo base: https://huggingface.co/agentionai/Qwen4-35B-A3B-Gyro-GGUF
- Repositorio de origen de la tabla PLE Q8_0: https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF
- Archivo Gyro-L: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Gyro-Abliterated-GGUF/blob/main/Qwen4-35B-A3B-Gyro-L-Abliterated-noPLE.gguf
- Archivo Gyro-M: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Gyro-Abliterated-GGUF/blob/main/Qwen4-35B-A3B-Gyro-M-Abliterated-noPLE.gguf
- Checksums: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Gyro-Abliterated-GGUF/blob/main/SHA256SUMS
- Manifiesto: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Gyro-Abliterated-GGUF/blob/main/MANIFEST.json
- Guía de uso mencionada en la model card: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Gyro-Abliterated-GGUF/blob/main/USAGE.md
- Evaluación mencionada en la model card: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Gyro-Abliterated-GGUF/blob/main/EVALUATION.md
- Apoyo al autor: https://ko-fi.com/onemunanoyo
