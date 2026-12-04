# stealth-model/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es el primer modelo de la familia Qwen 4 con pesos abiertos, publicado por Alibaba. Se trata de un transformer con arquitectura de mezcla de expertos (MoE) que cuenta con 35 mil millones de parámetros nominales, de los cuales solo unos 3 mil millones se activan por token, lo que permite ejecutarlo en hardware de consumo distribuyendo los expertos entre VRAM y RAM del sistema. El modelo acepta entradas de imagen y vídeo (pipeline image-text-to-text), dispone de una ventana de contexto de hasta 1 millón de tokens y permite configurar el esfuerzo de razonamiento mediante un parámetro de petición.

El repositorio que nos ocupa, `stealth-model/Qwen4-35B-A3B-GGUF`, es una cuantización GGUF del modelo base `Qwen/Qwen4-35B-A3B` preparada por Stealth Models para su uso con llama.cpp. Incluye cinco niveles de cuantización (Q8_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS e IQ3_XXS), un proyector multimodal `mmproj-F16` para entrada de imagen y vídeo, y una cabeza de predicción multi-token (MTP) integrada en todos los ficheros para decodificación especulativa.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo MoE de 35B con capacidades multimodales y contexto muy largo en equipos que van desde una GPU de 8 GB con 32 GB de RAM hasta un Mac de 64 GB o un DGX Spark, algo poco habitual en modelos de esta categoría.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parámetros totales | 56.376.690.560 (dato real de safetensors); nominalmente 35B según el autor |
| Parámetros activos | ~3B por token |
| Longitud de contexto | Hasta 1.000.000 de tokens (1M); configuraciones probadas a 128k y 256k |
| Tipos de cuantización | Q8_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, IQ3_XXS (GGUF); proyector mmproj-F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos partes por fichero; incluye tabla n-gram separada |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamaño del repo | 180,4 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 35B parámetros nominales y aproximadamente 3B activos por token. La ficha del autor menciona 40 capas de expertos, lo que permite distribuir parte de ellos en RAM del sistema mediante el parámetro `--n-cpu-moe` de llama.cpp. El modelo procesa entradas multimodales (imagen y vídeo) a través de un proyector `mmproj-F16`, y soporta una ventana de contexto de hasta 1 millón de tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica más destacable de esta cuantización es la inclusión de una cabeza de predicción multi-token (MTP) en todos los ficheros GGUF, que habilita decodificación especulativa mediante `--spec-type draft-mtp`. Además, cada fichero se divide en dos partes: la primera contiene los pesos del modelo y la segunda una tabla n-gram de 11,5 GB (21,8 GB en Q8_K_XL) que llama.cpp lee bajo demanda desde el SSD, de modo que no consume VRAM ni RAM de forma significativa. El autor reporta divergencias KL medias frente a BF16 sobre 11 conjuntos de texto: IQ3_XXS 0,076, IQ4_XS 0,053, Q4_K_XL 0,038, Q5_K_XL 0,028 y Q8_K_XL 0,017, con un aumento acusado por debajo de IQ3_XXS (Q2_K_XL 0,096, IQ1_S 0,301).

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable mediante `reasoning_effort` (valores `low`, `high` por defecto, `xhigh` y `off`).
- Comprensión de imágenes y vídeo a través del proyector multimodal `mmproj-F16`.
- Ventana de contexto de hasta 1 millón de tokens, adecuada para documentos extensos y conversaciones multi-turno largas.
- Decodificación especulativa mediante cabeza MTP integrada (`--spec-type draft-mtp`).
- Modo de razonamiento desactivable con `--reasoning off` para respuestas directas.
- Compatibilidad con el ecosistema llama.cpp y endpoints compatibles (tag `endpoints_compatible`).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con hasta 1M tokens de contexto, el modelo puede procesar contratos, informes o bases de código completas en una sola pasada sin necesidad de fragmentación.
- Asistencia sobre capturas y vídeo: gracias al proyector multimodal, puede describir interfaces, extraer texto de imágenes o resumir contenido de vídeo en flujos de accesibilidad o documentación.
- Despliegue en estaciones de trabajo modestas: con la cuantización IQ3_XXS (17,2 GB en memoria) cabe en un Mac de 24 GB, lo que permite ofrecer inferencia local de un MoE de 35B sin GPU dedicada de gama alta.
- Razonamiento con coste controlado: el parámetro `reasoning_effort` permite ajustar la profundidad de razonamiento por petición, útil en pipelines donde unas consultas requieren análisis profundo y otras respuestas rápidas.
- Generación aumentada por recuperación (RAG) de gran escala: la ventana de 1M tokens y la lectura bajo demanda de la tabla n-gram desde SSD facilitan indexar y consultar corpus amplios sin cargar todo en memoria.
- Prototipado e investigación en local: al ser GGUF con licencia Apache 2.0, sirve para experimentar con decodificación especulativa MTP y arquitecturas MoE en llama.cpp sin coste de API.
- Servicio de chat multi-turno en servidor: la configuración con `--n-cpu-moe` permite repartir expertos entre GPU y RAM, habilitando despliegues en un solo nodo con GPU de 16-24 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta divergencias KL frente a BF16 para cada cuantización (ver sección de arquitectura), que miden la pérdida de calidad relativa, no el rendimiento en tareas.

## Requisitos de hardware

- VRAM estimada (en memoria, según el autor):
  - IQ3_XXS: 17,2 GB (descarga 28,7 GB).
  - IQ4_XS: 20,5 GB (descarga 32,0 GB).
  - Q4_K_XL: 24,7 GB (descarga 36,2 GB).
  - Q5_K_XL: 27,8 GB (descarga 43,2 GB).
  - Q8_K_XL: 40,5 GB (descarga 62,3 GB).
  - Proyector multimodal mmproj-F16: 0,90 GB adicionales.
- GPU recomendadas por el autor:
  - 8-16 GB de VRAM con 32 GB de RAM: Q4_K_XL.
  - 24 GB (RTX 3090, RTX 4090, RX 7900 XTX): IQ4_XS.
  - 32 GB (RTX 5090): Q5_K_XL.
  - 48 GB o más: Q8_K_XL.
- Cabe en GPU de consumo: sí, desde una GPU de 8 GB combinada con 32 GB de RAM del sistema, o en una GPU de 24 GB con IQ4_XS.
- Mac: 24 GB con IQ3_XXS, 32-36 GB con IQ4_XS, 48 GB con Q5_K_XL, 64 GB o más con Q8_K_XL. En Mac puede ajustarse el límite de memoria cableada con `sudo sysctl iogpu.wired_limit_mb`.
- Plataformas integradas: AMD Strix Halo y NVIDIA DGX Spark con Q8_K_XL.
- Opciones de despliegue: llama.cpp (versión del 3 de diciembre de 2026 o posterior, PR #33626), con `llama-server` y `--jinja`. No se mencionan otras herramientas (vLLM, Ollama, TGI) en la información disponible.
- Parámetros de ajuste: `--n-cpu-moe` controla cuántas de las 40 capas de expertos quedan en RAM (valores recomendados por configuración en la model card); caché KV en 8 bits con `-ctk q8_0 -ctv q8_0`; `--load-mode mmap --lazy-mode on`; `-ot per_layer_token_embd=CPU`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Los datos de benchmarks y de rendimiento en tareas no están publicados; no es posible validar la calidad frente a alternativas.
- La cuantización introduce pérdida de calidad medible (divergencia KL de 0,017 a 0,076 según el nivel); por debajo de IQ3_XXS la degradación aumenta de forma acusada.
- El modelo base se distribuye bajo Apache 2.0, pero conviene verificar los términos del modelo base original antes de un uso comercial.
- La ventana de 1M tokens requiere configuraciones específicas de caché KV y memoria; a 256k en GPUs pequeñas puede ser necesario prescindir del proyector de visión.
- El funcionamiento óptimo depende de una versión reciente de llama.cpp (3 de diciembre de 2026 o posterior); versiones anteriores no soportan Qwen 4.
- El parámetro `reasoning_effort` debe enviarse como campo de nivel superior en la petición; si se incluye solo dentro de `chat_template_kwargs`, `llama-server` devuelve un error.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada.
- Idiomas soportados: no disponible, lo que impide garantizar cobertura multilingüe.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/stealth-model/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://stealthmodels.com
- PR de soporte Qwen 4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Imagen social del repo: https://huggingface.co/stealth-model/Qwen4-35B-A3B-GGUF/resolve/main/panels/social-card.png
