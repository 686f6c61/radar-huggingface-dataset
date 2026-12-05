# SourceHat-Labs/SenseNova-Loop-9B-EXL3-8.0bpw

## Resumen

SenseNova Loop 9B EXL3 8.0 bpw es una cuantización del checkpoint original SenseNova Loop 9B, un modelo multimodal de tipo image-text-to-text desarrollado por Sensetime (SenseNova) y publicado en Hugging Face por SourceHat-Labs. El modelo base resuelve tareas de conversación multimodal con entrada de imagen y texto, y esta variante concreta está pensada para servir el modelo con la librería ExLlamaV3 en GPUs de 64 GiB, manteniendo el decodificador en 8.0 bits por peso.

La cuantización aplica EXL3 de 8.0 bpw a las 200 capas lineales del decodificador, mientras que el embedding de entrada, el codificador de visión y el draft nativo permanecen en 8 bits y la cabeza de salida se mantiene en BF16. El RoPE original no se modifica. El resultado es un repositorio de 10,7 GB con pesos en safetensors y licencia Apache 2.0, lo que facilita su uso comercial.

Aunque el nombre comercial indica 9B, el recuento real de parámetros en los safetensors es de 5.857.825.408 (aproximadamente 5,86 mil millones), un dato relevante a la hora de planificar VRAM. La información pública disponible sobre el modelo base es escasa: no se detallan idiomas soportados, composición del dataset ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con draft nativo; cuantización EXL3 sobre ExLlamaV3 |
| Parámetros totales | 5.857.825.408 (≈5,86 B en safetensors) |
| Parámetros activos | no disponible |
| Longitud de contexto | 524.288 tokens de techo por petición (según la model card); pool compartido de 1.048.576 tokens Q8 en la verificación |
| Tipos de cuantización | EXL3 8.0 bpw en 200 lineales del decodificador; embedding de entrada, visión y draft en 8 bits; cabeza de salida en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal que acepta imagen y texto y genera texto. La variante EXL3 conserva la arquitectura original y sustituye los pesos del decodificador por cuantizaciones EXL3 de 8.0 bpw en las 200 capas lineales, manteniendo en 8 bits el embedding de entrada, el codificador de visión y el draft nativo, y en BF16 la cabeza de salida. El RoPE original se mantiene sin cambios, lo que preserva el comportamiento posicional del checkpoint de referencia.

La model card no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones de entrenamiento del modelo base. La aportación técnica de esta publicación es la propia cuantización: se verificó en una GPU de 64 GiB con oleadas acotadas de cuatro y ocho peticiones, un pool compartido de 1.048.576 tokens Q8 y el techo original de 524.288 tokens por petición. El repositorio incluye un fichero `RELEASE-VERIFICATION.json` con memoria y tiempos medidos, un perfil de referencia (`runtime/REFERENCE-PROFILE.json`) con las rutas residuales y de router medidas, y una guía de servicio (`runtime/SERVING.md`).

## Capacidades

- Generación de texto conversacional multi-turno con entrada de imagen (pipeline image-text-to-text).
- Comprensión de imágenes combinada con instrucciones en lenguaje natural.
- Razonamiento multi-paso dentro de una misma conversación, apoyado en el techo de 524.288 tokens por petición.
- Decodificación especulativa mediante el draft nativo incluido en el checkpoint (mantenido en 8 bits en esta cuantización).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito, audio u otras modalidades: no disponible en la información proporcionada.

## Casos de uso

- Asistencia sobre documentación técnica con capturas: el modelo puede recibir una imagen de una pantalla o diagrama junto con una pregunta y responder en la misma conversación, aprovechando el contexto largo para encadenar varias capturas y preguntas de seguimiento.
- Análisis de interfaces y QA visual: revisión automatizada de maquetas o pantallas de aplicación para detectar elementos faltantes o inconsistencias, con el modelo actuando como revisor multimodal en un pipeline de CI.
- Extracción de información de imágenes en atención al cliente: el usuario envía una foto de un recibo, producto o error en pantalla y el modelo responde con instrucciones o datos extraídos, manteniendo el hilo conversacional durante varios turnos.
- Procesamiento de documentos escaneados en lote: servir el modelo con ExLlamaV3 en una GPU de 64 GiB y procesar páginas con texto e imágenes, usando el pool de tokens Q8 compartido para amortizar memoria entre peticiones concurrentes.
- Asistentes internos sobre repositorios de capturas: indexación y consulta de imágenes de dashboards o informes, donde el contexto de 524.288 tokens permite incluir historiales largos de conversación sin truncar.
- Prototipado de agentes multimodales: el draft nativo y el soporte de ExLlamaV3 permiten construir agentes que alternan observación de imágenes y generación de acciones, con decodificación especulativa para reducir latencia.
- Evaluación comparativa de cuantizaciones: el perfil de referencia y el fichero de verificación permiten reproducir las condiciones medidas (oleadas de 4 y 8 peticiones) y comparar el rendimiento de esta cuantización con el checkpoint BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye mediciones de memoria y tiempos de servicio en una GPU de 64 GiB con oleadas de cuatro y ocho peticiones, recogidas en `RELEASE-VERIFICATION.json`, pero no se detallan cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 10,7 GB en disco; la verificación se realizó en una GPU de 64 GiB con un pool compartido de 1.048.576 tokens Q8, por lo que el consumo real de VRAM depende de la longitud de las peticiones y del pool configurado.
- GPU recomendadas: una GPU de 64 GiB (por ejemplo, A100 80 GB o H100 80 GB con margen) para reproducir las condiciones de la model card; no se documenta funcionamiento en GPUs de 24 GB o 48 GB.
- GPU de consumo: no hay datos que confirmen que quepa en una RTX 4090 (24 GB) con el pool de contexto completo; el peso de los safetensors (10,7 GB) sí cabría, pero el pool de 1.048.576 tokens Q8 excede con holgura esa memoria.
- Opciones de despliegue: ExLlamaV3 es la librería indicada; el repositorio incluye el código de servicio (`runtime/exllamav3-sensenova-source.tar.gz`), un perfil de referencia y una guía de servicio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras concretas; la model card remite a `RELEASE-VERIFICATION.json` para los tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SenseNova Loop 9B EXL3 8.0 bpw (este) | 5,86 B | 524.288 tokens por petición | Apache 2.0 | safetensors EXL3 | Cuantización para ExLlamaV3 en GPU de 64 GiB |
| SenseNova Loop 9B (base) | no disponible en la información | no disponible en la información | Apache 2.0 (según tag del base) | safetensors | Checkpoint original sin cuantizar |
| Otras cuantizaciones EXL3 del mismo base | no disponible | no disponible | Apache 2.0 | safetensors EXL3 | No se han identificado en la información proporcionada |

No se dispone de datos de benchmarks ni de modelos comparables de otros autores en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El recuento real de parámetros (5,86 B) difiere del "9B" del nombre comercial; conviene ajustar las estimaciones de memoria y coste en consecuencia.
- La model card advierte de que las pruebas de verificación no llenaron el pool con historiales de peticiones largos, por lo que el comportamiento en el límite de 524.288 tokens por petición no está validado.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad del modelo base.
- No se especifican los idiomas soportados; el rendimiento en castellano no está garantizado ni medido.
- La cuantización EXL3 de 8.0 bpw puede introducir degradación respecto al checkpoint BF16; no se publican métricas de calidad comparativas.
- El despliegue está atado a ExLlamaV3 y a GPUs de 64 GiB según la guía del autor; no se documenta compatibilidad con otros runtimes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus dependencias deben verificarse por separado.
- El repositorio tiene 148 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/SourceHat-Labs/SenseNova-Loop-9B-EXL3-8.0bpw
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Código de servicio: `runtime/exllamav3-sensenova-source.tar.gz` (incluido en el repositorio)
- Perfil de referencia: `runtime/REFERENCE-PROFILE.json` (incluido en el repositorio)
- Guía de servicio: `runtime/SERVING.md` (incluida en el repositorio)
- Verificación de la release: `RELEASE-VERIFICATION.json` (incluido en el repositorio)
