# Tenvor/Qwen3Guard-Gen-4B-Tenvor-GGUF

## Resumen

Tenvor Guard · Qwen3Guard-Gen-4B · Q4_K_M es una cuantización en formato GGUF del modelo Qwen/Qwen3Guard-Gen-4B, publicada por Tenvor Compute LLC. Se trata de una conversión directa de los pesos originales mediante llama.cpp, sin fine-tuning ni adaptadores posteriores, orientada a moderación de contenido: el modelo clasifica mensajes con las etiquetas de seguridad nativas del modelo base (Safe y Unsafe, entre otras). El resultado se distribuye con licencia Apache 2.0 y está pensado para su uso con runtimes compatibles con llama.cpp.

El modelo base Qwen3Guard-Gen-4B pertenece a la familia Qwen3Guard de Alibaba/Qwen, especializada en clasificación de seguridad y moderación conversacional. Con 4.411.424.256 parámetros (aproximadamente 4,4 mil millones), es un modelo de tamaño medio que puede ejecutarse en hardware de consumo cuando se cuantiza a Q4_K_M, como es el caso de esta publicación. El repositorio ocupa 2,7 GB y está etiquetado como compatible con endpoints y conversacional.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un moderador de contenido local y de código abierto, sin depender de APIs externas. No obstante, la verificación realizada por el publicador es limitada: solo se comprobaron dos mensajes de prueba en CPU y la concordancia del medidor de tokens local con el runtime nativo, lo que no constituye una evaluación de precisión. Los datos de arquitectura detallada, contexto e idiomas del modelo base no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3Guard-Gen-4B; arquitectura detallada no especificada en la información proporcionada) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única cuantización publicada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base Qwen3Guard-Gen-4B más allá de su naturaleza generativa y su uso para moderación con etiquetas de seguridad nativas. El publicador indica que la conversión se realizó con llama.cpp sobre los pesos originales de Qwen, sin aplicar fine-tuning ni adaptadores, y que el archivo provenance.json contiene los hashes de los ficheros, la revisión de origen, los ajustes del conversor y las versiones de las dependencias. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

La innovación técnica destacable de esta publicación es la propia cuantización Q4_K_M, que reduce el modelo a un tamaño de repositorio de 2,7 GB y permite su ejecución en CPU y en GPUs de consumo mediante llama.cpp. El publicador incluye un fichero SHA256SUMS para verificar la integridad del GGUF, la documentación, la licencia y la procedencia.

## Capacidades

- Moderación de contenido: clasificación de mensajes con las etiquetas de seguridad originales del modelo base (Safe y Unsafe, según la verificación del publicador).
- Conversacional: el repositorio está etiquetado como conversacional y compatible con endpoints.
- Ejecución local: al estar en formato GGUF, puede ejecutarse con llama.cpp y runtimes derivados sin conexión a servicios externos.
- Plantilla de prompt a cargo del llamador: el modelo requiere que el usuario proporcione la plantilla de prompt de Guard; no se incluye una plantilla fija en la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el publicador recomienda revisar los resultados en contexto, especialmente en idiomas poco familiares.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Moderación de comentarios en foros y comunidades: el modelo puede clasificar mensajes entrantes con las etiquetas de seguridad nativas y filtrar contenido no deseado antes de su publicación, ejecutándose localmente con llama.cpp.
- Filtrado previo en pipelines de atención al cliente: integrado como paso de clasificación sobre los mensajes de usuario, permite derivar casos marcados como Unsafe a revisión humana, con la ventaja de no enviar datos a APIs externas.
- Moderación de contenido generado por usuarios en aplicaciones móviles o de escritorio: al ocupar 2,7 GB en Q4_K_M, puede desplegarse en entornos con recursos limitados y funcionar en CPU.
- Cumplimiento y auditoría interna: permite clasificar lotes de mensajes históricos con etiquetas de seguridad reproducibles, usando el fichero SHA256SUMS para garantizar la integridad del modelo empleado en la auditoría.
- Prototipado de sistemas de seguridad para investigación: investigadores pueden evaluar el comportamiento del modelo base Qwen3Guard-Gen-4B en distintos dominios sin depender de infraestructura de GPU, gracias a la cuantización Q4_K_M.
- Despliegue en endpoints compatibles: el repositorio está etiquetado como endpoints_compatible, por lo que puede servirse como servicio de moderación detrás de una API interna con runtimes compatibles con GGUF.
- Segunda capa de defensa en asistentes conversacionales: combinado con otras comprobaciones, el modelo puede revisar respuestas y mensajes en busca de contenido marcado como inseguro antes de mostrarlos al usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La verificación del publicador se limita a dos mensajes de prueba en CPU que produjeron las etiquetas esperadas (Safe y Unsafe) y a la concordancia del medidor de tokens local con el runtime nativo; el propio publicador indica que no es una evaluación de precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con un repositorio de 2,7 GB en Q4_K_M, la huella de pesos ronda esos 2,7 GB, a lo que hay que sumar el espacio para el contexto y el runtime.
- GPU recomendadas: no disponible en la información proporcionada; al ser un GGUF de ~4,4 mil millones de parámetros en Q4_K_M, es plausible su ejecución en GPUs de consumo, pero no se confirma en la documentación.
- ¿Cabe en GPU de consumo?: no confirmado oficialmente; el tamaño del repositorio (2,7 GB) sugiere que sí en GPUs con suficiente VRAM, pero no hay datos publicados.
- Opciones de despliegue: llama.cpp (runtime usado para la conversión y verificado en CPU por el publicador); el repositorio está etiquetado como endpoints_compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Verificación limitada: las comprobaciones del publicador se reducen a dos mensajes de prueba y a la concordancia del tokenizador; no constituyen una evaluación de precisión ni de robustez.
- Resultados dependientes del contexto: el publicador recomienda revisar los resultados en contexto, especialmente en casos ambiguos y en idiomas poco familiares.
- Plantilla de prompt a cargo del llamador: el modelo no incluye una plantilla fija; un uso incorrecto de la plantilla de Guard puede degradar la clasificación.
- Idiomas soportados no documentados: no hay lista oficial de idiomas en la información disponible, lo que limita la confianza en despliegues multilingües.
- Riesgo de alucinación y falsos negativos: al ser un modelo generativo de moderación, puede producir etiquetas incorrectas; no se han publicado métricas de precisión, recall ni tasas de error.
- Sesgos: no disponible; no se documentan sesgos conocidos en la información proporcionada.
- Licencia: Apache 2.0, que permite uso comercial, pero la licencia del repositorio es la del modelo original y debe revisarse junto con la model card original para conocer las condiciones completas.
- Integridad: se recomienda ejecutar `sha256sum -c SHA256SUMS` desde el directorio del repositorio descargado antes de usar el modelo en producción.
- Procedencia: el publicador es Tenvor Compute LLC, no el equipo original de Qwen; conviene contrastar con la model card original para conocer el entrenamiento y las limitaciones del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tenvor/Qwen3Guard-Gen-4B-Tenvor-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- Revisión de origen de los pesos: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B/tree/6ec42827da0c1ff11e7a49dc269d2e810d27e108
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Revisión de llama.cpp usada en la conversión: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
