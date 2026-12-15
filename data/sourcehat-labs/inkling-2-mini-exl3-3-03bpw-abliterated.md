# SourceHat-Labs/Inkling-2-Mini-EXL3-3.03bpw-abliterated

## Resumen

Inkling-2-Mini-EXL3-3.03bpw-abliterated es una cuantización EXL3 a 3,03 bits por peso (bpw) efectivos del modelo post-entrenado Inkling 2 Mini de Thinking Machines, publicada por SourceHat-Labs. El checkpoint aplica además una ablación de rechazos (abliteration) mediante el modificador ARA de Heretic sobre las proyecciones de salida de atención (`o_proj`) de las capas 2 a 20, con el objetivo de reducir la tasa de negativas del modelo. La conversión no añade entrenamiento: parte de un origen ya empaquetado en NVFP4 y MXFP8 mixtos y lo reempaqueta en expertos enrutados EXL3 a 2,0/2,5/4,0 bpw más una cabeza de salida INT8 agrupada.

El interés práctico de esta ficha radica en que se trata de un checkpoint solo de pesos pensado para servir peticiones de hasta 262.144 tokens en una GPU física de 16 GiB, lo que lo sitúa en el nicho de modelos de contexto largo desplegables en hardware de consumo o de gama media. Sin embargo, no es un checkpoint estándar: requiere un runtime específico de Inkling para el decodificador de tres pasadas, los expertos EXL3, la visión y el borrador nativo DSpark, y ni Transformers estándar ni ExLlamaV3 lo cargan directamente.

La relevancia es limitada por el momento: el repositorio tiene 0 descargas y 0 likes, el runtime necesario no se distribuye con los pesos y las mediciones de servicio y evaluación están separadas de la publicación. Debe tratarse como un artefacto técnico de nicho, no como un modelo listo para producción sin infraestructura propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Inkling 2 (`inkling2_loop`), decodificador de tres pasadas con expertos enrutados (MoE) y borrador nativo DSpark; detalles completos no disponibles |
| Parámetros totales | no disponible (el recuento de parámetros del repo no está verificado y no se debe inferir del tamaño de los pesos) |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens (objetivo de servicio declarado por el autor) |
| Tipos de cuantización | EXL3 con expertos enrutados a 2,0/2,5/4,0 bpw; cabeza de salida INT8 agrupada; 3,030017 bpw efectivos; origen en NVFP4 y MXFP8 mixtos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, sujeta a la Model Acceptable Use Policy de Thinking Machines |
| Formato de pesos | safetensors (`support.safetensors` y tensores EXL3), más borrador DSpark en INT8 nativo |

## Arquitectura y entrenamiento

El modelo base es Inkling 2 Mini, un modelo post-entrenado de Thinking Machines con un decodificador de tres pasadas fijas, expertos enrutados y capacidad de visión, según los requisitos de runtime descritos en la model card. El checkpoint publica únicamente pesos: no se ha realizado ningún entrenamiento adicional durante la conversión. El origen ya estaba empaquetado en NVFP4 y MXFP8 mixtos, y la conversión lo reempaqueta en expertos EXL3 a 2,0/2,5/4,0 bpw y una cabeza de salida INT8 agrupada, con un payload de tensores de 9.993.910.864 bytes a 3,030017 bpw efectivos. El borrador DSpark en INT8 nativo añade 327.863.072 bytes de tensores.

La innovación destacable de esta publicación es la abliteración, ejecutada con el modificador ARA (Arbitrary-Rank Ablation) de Heretic sobre las proyecciones de salida de atención (`o_proj`) de las capas 2 a 20. Se seleccionó el ensayo 43 de un estudio de 100 ensayos, con una tasa de rechazo del 4 % frente a un 80 % de línea base y una divergencia KL de 0,0026. Los 19 tensores `wo_ud` abliterados sustituyen a los tensores estándar correspondientes en `support.safetensors`; el resto de pesos es idéntico byte a byte a la versión estándar de 3,03 bpw. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en contexto largo, con un objetivo de servicio de 262.144 tokens por petición.
- Capacidad de visión declarada en los requisitos de runtime del checkpoint.
- Decodificación especulativa mediante el borrador nativo DSpark en INT8.
- Expertos enrutados (MoE) cuantizados en EXL3, con asignación variable de bits por experto (2,0/2,5/4,0 bpw).
- Comportamiento con rechazos reducidos: la abliteración baja la tasa de negativas del 80 % al 4 % en el estudio de selección.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Audio: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos en una sola pasada: con 262.144 tokens de contexto, el modelo puede procesar contratos, informes anuales o expedientes completos sin troceado ni recuperación externa, siempre que se disponga del runtime de Inkling y de una GPU de 16 GiB o más.
- Revisión de repositorios de código completos: el contexto largo permite cargar varios ficheros y el historial de un repositorio para tareas de revisión o explicación, aunque la ausencia de datos verificados sobre tool calling obliga a validar esa integración antes de usarla en pipelines de CI/CD.
- Asistencia conversacional multi-turno con memoria larga: la ventana de 262.144 tokens permite mantener sesiones prolongadas con historial completo, útil en atención técnica especializada donde el coste de resumir el contexto es alto.
- Procesamiento de documentos con imágenes: la capacidad de visión declarada permite extraer información de capturas, diagramas o páginas escaneadas dentro de flujos de digitalización, sujeto a la disponibilidad del runtime con soporte de visión.
- Generación con decodificación especulativa de baja latencia: el borrador DSpark en INT8 está pensado para acelerar la generación en el mismo checkpoint, adecuado para entornos interactivos donde la latencia por token es crítica.
- Investigación sobre alineación y abliteración: el checkpoint documenta un estudio de 100 ensayos con métricas de tasa de rechazo y divergencia KL, lo que lo convierte en un material útil para reproducir y comparar técnicas de ablación de rechazos.
- Evaluación de cuantización EXL3 en MoE: al publicar bpw efectivos y tamaños de tensor exactos, sirve como referencia para medir la degradación de calidad de EXL3 frente al modelo base en tareas de contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas del proceso de abliteración (tasa de rechazo del 4 % frente al 80 % de línea base y divergencia KL de 0,0026) y tamaños de tensor; no incluye MMLU, HumanEval, GSM8K ni evaluaciones comparativas de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el payload de tensores es de 9.993.910.864 bytes (unos 9,99 GB) más 327.863.072 bytes del borrador DSpark (unos 0,33 GB), lo que da un total de pesos de aproximadamente 10,32 GB. El autor advierte que son tamaños de peso, no mediciones de memoria CUDA, por lo que la VRAM real será mayor.
- Objetivo de servicio declarado: una petición de 262.144 tokens en una GPU física de 16 GiB.
- GPU recomendadas: no disponibles en la información proporcionada; el único dato concreto es el objetivo de 16 GiB.
- Cabe en GPU de consumo: sí, según el objetivo de 16 GiB declarado, lo que incluye tarjetas de 16 GB o más; no se especifican modelos concretos.
- Opciones de despliegue: requiere un runtime específico de Inkling para el decodificador de tres pasadas, los expertos EXL3, la visión y el borrador DSpark. El runtime no se incluye. Transformers estándar y ExLlamaV3 no cargan este paquete directamente.
- Latencia y throughput estimados: no disponibles. Las mediciones de servicio y evaluación están separadas de la publicación de pesos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-EXL3-3.03bpw-abliterated | no disponible | 262.144 tokens | sin benchmarks publicados | Apache 2.0 + política de uso aceptable | 0 descargas, 0 likes; requiere runtime propio |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | Apache 2.0 + política de uso aceptable | modelo base referenciado en la model card |
| Versión estándar EXL3 3,03 bpw | no disponible | no disponible | no disponible | Apache 2.0 | referenciada como origen byte a byte de los pesos no abliterados |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos de terceros de la misma categoría; la información proporcionada solo permite comparar con el modelo base y con la versión estándar EXL3 del mismo checkpoint.

## Limitaciones y advertencias

- La abliteración modifica el comportamiento de rechazo de forma deliberada: la tasa de negativas cae del 80 % al 4 % en el estudio de selección, lo que puede reducir la fiabilidad de los filtros de seguridad del modelo en producción.
- La divergencia KL de 0,0026 indica un cambio medido en la distribución de salida, pero no se han publicado evaluaciones de calidad posteriores a la ablación en tareas estándar.
- No es un checkpoint autónomo: requiere un runtime de Inkling que no se distribuye con los pesos, y ni Transformers ni ExLlamaV3 lo cargan directamente.
- Los tamaños de tensor publicados no son mediciones de memoria CUDA; la VRAM real para servir 262.144 tokens en 16 GiB debe validarse en el entorno de destino.
- No hay información sobre idiomas soportados, sesgos conocidos ni riesgos de alucinación específicos de este checkpoint.
- La licencia Apache 2.0 va acompañada de la Model Acceptable Use Policy de Thinking Machines, que puede imponer restricciones adicionales al uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y el recuento de parámetros no está verificado; no se debe inferir el tamaño del modelo a partir de los pesos.
- Las mediciones de servicio y evaluación están separadas de la publicación de pesos, por lo que el rendimiento en producción no está respaldado por datos publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SourceHat-Labs/Inkling-2-Mini-EXL3-3.03bpw-abliterated
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Heretic (herramienta de abliteración ARA): https://github.com/pewdiwoldmann/heretic
- Política de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
