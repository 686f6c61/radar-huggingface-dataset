# WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3

## Resumen

DeepSeek-V4.1-Flash-1017 es un modelo de mezcla de expertos (MoE) de 763.000 millones de parámetros desarrollado por DeepSeek, del que esta ficha cubre una cuantización extrema de terceros: el artefacto `WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3`, publicado por WaveCut sobre el GGUF GSQ-RCO de ISTA-DASLab. El modelo base combina 40 bloques de 384 expertos enrutados (6 activos por token) más un experto compartido, hiperconexiones de cuatro flujos, atención latente sobre una ventana de 128 posiciones con latentes comprimidos seleccionados por indexador, dos bloques Engram que añaden filas de una tabla de n-gramas de 196.600 millones de parámetros y una torre de visión que convierte cada imagen en un tramo de posiciones de prompt.

La relevancia de este artefacto concreto es de ingeniería de despliegue: comprime el backbone de 551.900 millones de parámetros a 1,75 bits por peso (tipos IQ1_S, IQ1_M, IQ2_XXS e IQ2_S repartidos por bloques de expertos), de modo que el motor NInfer-all puede servirlo en una única GPU de 24 GB manteniendo los expertos enrutados en memoria de host fijada o en streaming desde el archivo. Incluye además el drafter DSpark en STQ para decodificación especulativa y soporte de visión.

Es un artefacto experimental y muy específico de motor: solo funciona con el fork NInfer-all (la rama `master` de iamwavecut/ninfer-all), no con NInfer estándar ni con llama.cpp, vLLM u Ollama. El repositorio ocupa 505,8 GB y requiere descargar por separado la tabla Engram en IQ4_NL.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención latente, hiperconexiones de cuatro flujos y bloques Engram; torre de visión |
| Parámetros totales | 763.000 millones (backbone de 551.900 millones; tabla Engram de 196.600 millones en archivo aparte) |
| Parámetros activos | 6 de 384 expertos enrutados por token y bloque (40 bloques) más experto compartido; total activo no disponible |
| Longitud de contexto | No disponible (atención latente sobre ventana de 128 posiciones más latentes comprimidos seleccionados por indexador; longitud total no especificada) |
| Tipos de cuantización | Backbone a 1,75 bits por peso: IQ1_S (55 de 80 bancos), IQ1_M (12), IQ2_XXS (11), IQ2_S (2); expertos compartidos Q5_K; atención latente Q8_0/Q5_K; router, compresores, indexadores e hiperconexiones FP32; norma y attention sinks FP32; proyecciones Engram Q5_K; tabla Engram IQ4_NL (archivo aparte); drafter DSpark en STQ |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (motor NInfer v3 / NInfer-all), bloques ggml por tensor |

## Arquitectura y entrenamiento

El modelo base es un MoE de 763.000 millones de parámetros con 40 bloques, cada uno con 384 expertos enrutados de los que se activan 6 por token, más un experto compartido por bloque. Emplea hiperconexiones de cuatro flujos, atención latente que opera sobre una ventana de 128 posiciones combinada con latentes comprimidos seleccionados mediante un indexador, y dos bloques Engram que incorporan filas de una tabla de n-gramas de 196.600 millones de parámetros. La torre de visión proyecta cada imagen a un tramo de posiciones del prompt.

Esta ficha describe una cuantización, no el entrenamiento original: no se dispone de datos sobre número de tokens, composición del dataset ni si hubo RLHF o DPO. La innovación técnica del artefacto es la representación mixta de precisión por tensor (GSQ-RCO): el GGUF asigna un tipo de cuantización ggml a cada tensor y este artefacto conserva los bloques ggml byte a byte, multiplicándolos el motor en el sitio. Los expertos enrutados se almacenan como rangos contiguos de bytes (filas gate seguidas de filas up), lo que permite streaming selectivo de expertos. Incluye además un drafter DSpark en STQ para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento (etiquetas think) según la model card.
- Comprensión de imágenes: pipeline `image-text-to-text`, activable con la opción `--vision`.
- Llamadas a herramientas: las llamadas DSML se devuelven como tool calls en formato OpenAI.
- Salida estructurada (structured output).
- Decodificación especulativa con drafter DSpark (`--spec dspark`) y drafting por búsqueda en contexto.
- Servicio concurrente de hasta 8 peticiones con reutilización de prefijo de prompt.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no detalladas en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con reutilización de prefijo de prompt y hasta 8 peticiones concurrentes en una sola GPU de 24 GB, lo que reduce el coste de servir un asistente con razonamiento activado.
- Asistente de código con tool calling: las llamadas DSML se traducen a tool calls de OpenAI, de modo que puede integrarse en pipelines de CI/CD o en IDE que esperen ese formato sin capa de adaptación propia.
- Análisis de documentos con imágenes: la torre de visión convierte cada imagen en posiciones de prompt, permitiendo preguntas sobre capturas, diagramas o scans junto con texto en una misma conversación.
- Generación con salida estructurada: útil para extracción de datos (JSON con esquema fijo) en backends de procesamiento de facturas, formularios o registros, aprovechando el soporte nativo de structured output.
- Evaluación e investigación de cuantizaciones extremas: el artefacto permite medir la degradación de un MoE de 763.000 millones a 1,75 bits por peso frente al GGUF de origen, con decodificación especulativa activada.
- Prototipado local en estación de trabajo: con expertos enrutados en memoria de host fijada y streaming desde disco, un equipo con una RTX 4090, RTX 3090, RTX 5090 o RTX Pro 6000 puede ejecutar un modelo de esta escala sin clúster.
- Servicio de inferencia con presupuesto de VRAM ajustado: el reparto entre GPU (experto compartido, atención, router) y CPU/host (expertos enrutados) permite desplegar en una sola tarjeta de 24 GB con throughput limitado pero funcional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una imagen comparativa de decode y prefill entre NInfer y Strata sobre el mismo host con RTX 4090, pero sin cifras textuales en la información proporcionada.

## Requisitos de hardware

- VRAM: el artefacto está diseñado para servirse en una única GPU de 24 GB, con los expertos enrutados en memoria de host fijada o en streaming desde el archivo GGUF. La tabla Engram (IQ4_NL, descarga aparte) se lee desde disco y ocupa espacio de disco, no de VRAM.
- GPU objetivo declaradas en los tags: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000.
- Almacenamiento: el repositorio ocupa 505,8 GB, más el archivo Engram separado; se recomienda almacenamiento NVMe por el streaming de expertos.
- CPU: con expertos en host, hilos de CPU calculan parte de los expertos faltantes de cada llamada de decode mientras la GPU copia el resto; se necesita RAM suficiente para la memoria fijada.
- Motor de despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all), build desde el commit `673e3e618` o posterior, o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. No es compatible con NInfer estándar, llama.cpp, vLLM, TGI ni Ollama.
- Opciones de ejecución: `--vision` para imágenes, `--spec dspark` para borradores especulativos, hasta 8 peticiones concurrentes y reutilización de prefijo de prompt.
- Latencia y throughput: no disponibles en cifras; dependen fuertemente del ancho de banda de disco y de la memoria de host.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Motor |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (original) | 763.000 M (MoE) | No disponible | BF16/F16 nativo | No disponible en la información | Cualquiera compatible con el formato original |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | 763.000 M (MoE) | No disponible | GGUF GSQ-RCO mixto | No disponible en la información | NInfer-all (base de esta cuantización) |
| Este artefacto (WaveCut IQ1_M NInfer-v3) | 763.000 M (MoE) | No disponible | 1,75 bits/peso en backbone, mixto por tensor | MIT | NInfer-all v3 |
| WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all | Tabla Engram de 196.600 M | No aplica | IQ4_NL | No disponible en la información | NInfer-all (complemento obligatorio) |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: las builds estándar de NInfer rechazan el archivo; solo funciona con el fork NInfer-all desde el commit `673e3e618`. Es un riesgo de mantenimiento para producción.
- Cuantización extrema: 1,75 bits por peso en el backbone implica una degradación de calidad no cuantificada en la información disponible; no hay benchmarks publicados que la midan.
- Dependencia de disco y host: el streaming de expertos y la memoria de host fijada hacen que el throughput dependa del almacenamiento y de la RAM, no solo de la GPU.
- Descarga adicional obligatoria: la tabla Engram debe descargarse por separado en IQ4_NL; es el único formato de fila que NInfer-all lee para este modelo.
- Licencia MIT en el artefacto de cuantización, pero la licencia y las condiciones de uso del modelo base DeepSeek-V4.1-Flash-1017 no se detallan en la información proporcionada; conviene verificarlas antes de uso comercial.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe más allá de lo que declare el modelo base.
- Longitud de contexto total no disponible: la atención latente usa ventana de 128 posiciones más latentes comprimidos por indexador, pero no se especifica el máximo efectivo.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; en un MoE cuantizado a 1,75 bits es esperable mayor tasa de error en tareas de precisión.
- Artefacto de autor individual con petición explícita de patrocinio para costes de alquiler de GPU; la continuidad del soporte del motor no está garantizada.
- El repositorio de 505,8 GB y el requisito de NVMe limitan el despliegue a infraestructura con almacenamiento rápido.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3
- GGUF base (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Tabla Engram (descarga separada): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- Motor NInfer-all: https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit con soporte de drafter STQ: https://github.com/iamwavecut/ninfer-all/commit/673e3e6186e16d145d76ecbfd17d1097c5868a1c
- Motor NInfer original: https://github.com/Neroued/ninfer
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Contacto del autor: https://selit.ski/#contact
- Referencias arXiv citadas en los tags: arxiv:2604.18556, arxiv:2605.00649
