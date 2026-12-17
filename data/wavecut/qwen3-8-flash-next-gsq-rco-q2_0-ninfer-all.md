# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-all

## Resumen

Este repositorio contiene un artefacto de inferencia en formato NInfer v3 del modelo Qwen3.8-Flash-Next, una mezcla de expertos (MoE) de 125.000 millones de parámetros desarrollada por Qwen y redistribuida por ISTA-DASLab en cuantización GSQ-RCO. El autor, WaveCut, publica una variante Q2_0 orientada a velocidad, con 2,40 bits por peso en los pesos del transformer y bloques ggml preservados byte a byte respecto al GGUF original.

El modelo combina 48 capas con 512 expertos enrutados (10 activos por token, unos 6.000 millones de parámetros activos), 36 capas Gated DeltaNet y 12 capas de atención dispersa (QSA), además de una torre de visión en BF16 de 0,9 GB y un bloque MTP con borrador DFlash2 para decodificación especulativa. Su relevancia radica en que permite ejecutar un MoE de 125B en GPU de consumo (RTX 3090, 4090, 5090, RTX Pro 6000) gracias a la cuantización extrema y a un motor de inferencia específico.

La contrapartida es que el artefacto solo funciona con NInfer-all, un fork de NInfer mantenido por el propio autor; las compilaciones estándar de NInfer rechazan estos ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 48 capas, 512 expertos enrutados, 36 capas Gated DeltaNet y 12 capas de atención dispersa (QSA), más bloque MTP |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | Aproximadamente 6.000 millones (10 de 512 expertos por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_0 (expertos enrutados), Q2_0/Q3_K/Q4_0/Q4_K/Q5_0/Q5_K/Q6_K/Q8_0/IQ4_XS/IQ4_NL (expertos compartidos y capas), Q5_K/Q3_K (cabeza de salida y tabla de tokens), BF16 (router), Q8_0 (proyecciones hyper-connection), BF16/FP32 (normas, convolución, A_log, dt_bias). Media de 2,40 bits por peso en los pesos del transformer |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF/NInfer v3; torre de visión en mmproj GGUF BF16 (0,9 GB) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos con 48 capas y 512 expertos enrutados, de los cuales se activan 10 por token, lo que da unos 6.000 millones de parámetros activos sobre un total de 125.000 millones. El diseño híbrido reparte las capas entre 36 capas Gated DeltaNet (atención lineal con estado recurrente) y 12 capas de atención dispersa QSA, lo que reduce el coste de atención en contextos largos. Incluye un bloque MTP (multi-token prediction) y un borrador DFlash2 para decodificación especulativa cuando se usan expertos en host.

En esta variante, los expertos enrutados se almacenan en formato Q2_0 con orden expert-major (cada experto ocupa un rango contiguo de bytes), los expertos compartidos conservan los bloques ggml originales con tipos mixtos, el router permanece en BF16 y las proyecciones hyper-connection se recuantizan de BF16 a Q8_0. Los controles de Gated DeltaNet (normas, convolución, A_log, dt_bias) se restauran en BF16/FP32 siguiendo las convenciones del exportador de llama.cpp. La torre de visión es la de Qwen3.5/3.6, con 27 bloques de anchura 1152 que fusionan parches 2×2 sobre los 2.560 del modelo de texto.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con un MoE de 125B y ~6B activos.
- Procesamiento de imagen y vídeo mediante la torre de visión BF16 incluida (pipeline image-text-to-text, preprocesadores de imagen y vídeo del checkpoint).
- Decodificación especulativa con borrador DFlash2 y bloque MTP para acelerar la generación.
- Salida estructurada (structured output) soportada por el motor NInfer-all.
- Hasta ocho peticiones concurrentes y reutilización de prefijo de prompt (prompt-prefix reuse) en NInfer-all.
- Componente n-gram externo (tabla publicada aparte) para decodificación asistida por n-gramas.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling y uso como agente: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE de 125B en GPU de consumo: con 2,40 bits por peso, el modelo cabe en una RTX 5090 o RTX Pro 6000 usando NInfer-all, lo que permite ejecutar un modelo de escala fronteriza sin clúster.
- Asistentes multimodales de imagen y vídeo: la torre de visión BF16 (27 bloques, anchura 1152) permite describir imágenes, extraer texto de capturas y responder preguntas sobre fotogramas de vídeo en aplicaciones de escritorio.
- Servicio de chat con concurrencia moderada: NInfer-all admite hasta ocho peticiones simultáneas con reutilización de prefijo, adecuado para equipos pequeños que comparten una GPU y repiten system prompts largos.
- Generación con salida estructurada (JSON, esquemas): el soporte de structured output del motor facilita integrar el modelo en pipelines que consumen respuestas parseables.
- Aceleración de latencia mediante decodificación especulativa: el borrador DFlash2 y el bloque MTP reducen el coste por token en tareas de generación larga, útil en resúmenes y traducción por lotes.
- Investigación en cuantización extrema: el artefacto preserva los bloques ggml byte a byte, lo que lo convierte en una referencia reproducible para estudiar el impacto de Q2_0 y de la recuantización Q8_0 de hyper-connections.
- Despliegue en contenedor: la imagen `ghcr.io/iamwavecut/ninfer-all` permite levantar el servicio en entornos Docker sin compilar el fork.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 294,5 GB, pero el artefacto Q2_0 está diseñado para ejecutarse con expertos en host; con 2,40 bits por peso sobre los pesos del transformer, la huella en GPU depende de cuántos expertos se residencien en VRAM. No se dispone de cifras exactas de VRAM en la información proporcionada.
- GPU objetivo declaradas en las etiquetas: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000.
- Cabe en GPU de consumo: sí, según las etiquetas del autor, en las cuatro GPU anteriores.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de `iamwavecut/ninfer-all`, commit `5395ec30b` o posterior; build compatible `2026-12-17.4`), o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las compilaciones estándar de NInfer rechazan estos ficheros.
- Latencia y throughput: no disponible. El autor indica que Q2_0 es la versión "construida para velocidad" porque evita formatos con tabla de búsqueda, y que DFlash2 se usa por defecto salvo que `--spec` indique lo contrario.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next GSQ-RCO Q2_0 (NInfer-all) | 125B | ~6B | No disponible | qwen-community-license-1.0 | Solo NInfer-all |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF (base) | 125B | ~6B | No disponible | No disponible | GGUF estándar |
| Qwen3.8-Flash-Next (original) | 125B | ~6B | No disponible | qwen-community-license-1.0 | No disponible en la búsqueda |

No se dispone de datos de rendimiento comparado ni de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total de NInfer-all: las compilaciones estándar de NInfer rechazan estos ficheros; el modelo y los formatos `gguf_*` solo existen en ese fork.
- La cuantización Q2_0 (2,40 bits por peso) implica una pérdida de calidad frente al modelo en BF16 que no está cuantificada en la información disponible.
- La tabla n-gram no está incluida en el repositorio: debe descargarse por separado (`WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all`) o sustituirse por otra con las mismas constantes hash y geometría.
- Licencia qwen-community-license-1.0: es necesario revisar sus términos antes de cualquier uso comercial.
- El autor solicita patrocinio para costear las GPU de desarrollo; el proyecto depende de un único mantenedor.
- Idiomas soportados, sesgos y riesgo de alucinación: no disponible en la información proporcionada.
- Longitud de contexto máxima: no disponible; conviene verificarla antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-all
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit mínimo: https://github.com/iamwavecut/ninfer-all/commit/5395ec30ba5653914ac59d265102414712a8721d
- Commit de soporte de tabla n-gram: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- NInfer upstream: https://github.com/Neroued/ninfer
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Contacto del autor: https://selit.ski/#contact
- Paper referenciado (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
