# WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-all

## Resumen

El modelo `WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-all` es un artefacto distribuido en Hugging Face que empaqueta en un único GGUF el modelo denso Gemma 4 31B instruct de Google, entrenado con quantización consciente del entrenamiento (QAT) en Q4_0, su asistente de predicción multi-token (MTP) para decodificación especulativa y su torre de visión para entrada de imagen y vídeo. Lo publica el desarrollador independiente WaveCut dentro de su fork `iamwavecut/ninfer-all` del motor de inferencia NInfer, en la línea `master` que añade soporte específico para la familia Gemma 4 y los formatos `gguf_*`.

El artefacto no re-cuantiza nada: conserva los bloques ggml Q4_0 del GGUF original de Google y el motor los multiplica en su sitio, de modo que la fidelidad numérica respecto al modelo base es la del fichero de partida. Su relevancia práctica está en el rendimiento y en la integración de capacidades: con el asistente MTP activado (`--spec mtp`) alcanza 272 tok/s en una RTX 5090 y 169 tok/s en una RTX 4090, y con la torre de visión (`--vision`) procesa imágenes y vídeo junto a texto en una sola GPU.

El artefacto está etiquetado con licencia Apache 2.0, pero la propia model card enlaza a la licencia específica de Gemma 4 en `ai.google.dev`, lo que conviene verificar antes de un uso comercial. El repositorio ocupa 19,1 GB y la librería declarada para cargarlo es `ninfer`, no `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (60 bloques: 50 de ventana deslizante y 10 de atención completa), con MLP GeGLU denso de anchura 21.504; sin expertos enrutados |
| Parametros totales | 31B (según el nombre del modelo; el desglose exacto no está disponible) |
| Parametros activos | No aplica: modelo denso, sin expertos enrutados |
| Longitud de contexto | No disponible como número de tokens; la arquitectura combina 50 bloques de ventana deslizante y 10 de atención completa |
| Tipos de cuantizacion | Q4_0 en los bloques de las 60 capas y en el asistente MTP; Q6_K en la tabla de tokens y la cabeza atada; FP32 en normas y escalares de capa; BF16 en las matrices de la torre de visión; FP32 en la proyección de parches y tabla de posiciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 en el artefacto; la model card enlaza la licencia específica de Gemma 4 |
| Formato de pesos | GGUF (un único fichero con componentes de modelo, asistente `mtp` y `vision`); también disponible la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (cuda12.9 para Pascal y Volta) |

## Arquitectura y entrenamiento

El modelo es denso y de 60 bloques de anchura 5376, con 50 bloques de ventana deslizante y 10 de atención completa; las filas Q, K y V de cada bloque comparten un tensor padre, al igual que las filas gate y up del MLP, cuya anchura es 21.504. La tabla de tokens y la cabeza están atadas y almacenadas en Q6_K, mientras que normas y escalares de capa se conservan en FP32. Al no haber expertos enrutados, las opciones del motor `--expert-residency host|disk` y `--tensor-parallel` no son aplicables a este modelo.

Sobre el modelo base se acoplan dos componentes entrenados por Google y preservados por WaveCut. El asistente MTP ocupa cuatro bloques de anchura 1024 que leen la propia caché KV y los estados de 5376, con tabla de tokens Q4_0 como cabeza; es la pieza que habilita `--spec mtp`. La torre de visión es el `gemma-4-31B-it-mmproj.gguf` original (proyector `gemma4v` de llama.cpp), con 27 bloques de anchura 1152, matrices BF16, normas FP32, proyección de parches y tabla de posiciones en BF16 y proyección final a la anchura del modelo de texto. El tokenizador incorpora, desde el 27 de noviembre de 2026, la remediación de tokens defectuosos de Google: según la model card, al pedirle reproducir 30 cadenas afectadas repite 24 exactamente, frente a 16 de la versión anterior, sin cambios en los pesos. No se especifican en la información disponible el volumen de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto, razonamiento y código en un modelo instruct denso de 31B.
- Entrada multimodal de imagen y vídeo mediante la torre de visión (`--vision`), con pipeline `image-text-to-text`.
- Decodificación especulativa integrada con el asistente MTP (`--spec mtp`).
- Modo razonamiento en un canal separado cuando la petición activa el thinking; la model card menciona etiquetas think.
- Llamadas a herramientas: las tool calls escritas en el marcado de Gemma se devuelven como tool calls con esquema OpenAI.
- Salida estructurada.
- Servicio concurrente de una a 64 peticiones con reutilización de prefijo de prompt, incluidos los prefijos de imagen.
- Ejecución íntegra del modelo, visión y asistente en una única GPU.

## Casos de uso

- Atención al cliente multimodal: el modelo atiende conversaciones multi-turno y, con `--vision`, analiza capturas o fotos que el usuario adjunte (tickets, productos, errores de pantalla) en la misma sesión gracias a la caché KV compartida y a la reutilización de prefijo con imágenes.
- Análisis de vídeo en vigilancia o control de calidad: con la torre de visión en BF16 y un único fichero desplegado, se pueden describir secuencias y extraer eventos sobre material grabado; la reutilización de prefijo evita re-codificar las imágenes repetidas entre peticiones.
- Asistente de programación en local: las tool calls con esquema OpenAI permiten integrar el modelo en editores y pipelines de CI/CD; con el asistente MTP, la decodificación especulativa lleva la generación de código a 169 tok/s en una RTX 4090 y a 272 tok/s en una RTX 5090.
- Extracción de datos estructurados: la salida estructurada y las tool calls lo hacen adecuado para convertir documentos escaneados o capturas en JSON tipado que alimente un ETL.
- Despliegue on-premise o aire aislado: al ejecutarse en una sola GPU de 24 GB y distribuirse en GGUF, encaja en estaciones con RTX 4090 y en servidores con A100 o L40S sin depender de servicios externos.
- Agentes multi-paso: el modo razonamiento en canal propio más las tool calls permiten orquestar cadenas de llamadas dentro de una misma petición con salida OpenAI, sin claves propias del motor.
- Reproducción de cadenas técnicas: el tokenizador con la remediación de tokens defectuosos maneja mejor identificadores y literales; la model card reporta 24 de 30 cadenas repetidas exactamente en modo greedy sin thinking, útil en normalización de identificadores y pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única medición cuantitativa aportada es de velocidad de decodificación con borradores MTP activados sobre una solicitud de código, y de la propia model card se deduce además que el artefacto no modifica los pesos:

| Plataforma | Velocidad con `--spec mtp` |
|---|---|
| RTX 5090 | 272 tok/s |
| RTX PRO 6000 | 270 tok/s |
| RTX 4090 | 169 tok/s |
| A100, L40S | No disponibles para esta versión; la model card refiere filas anteriores sin borradores en la documentación de rendimiento de NInfer-all |

## Requisitos de hardware

- VRAM para inferencia: el repositorio pesa 19,1 GB y el modelo corre completo en una sola GPU con 24 GB (la model card menciona la RTX 4090 y la etiqueta `rtx-3090`), por lo que cabe holgadamente en una GPU de 24 GB; no se detalla la huella exacta de pico en VRAM.
- GPUs objetivo: RTX 4090 (169 tok/s con MTP), RTX 5090 (272 tok/s) y RTX PRO 6000 (270 tok/s); la documentación referida incluye A100 y L40S para builds sin borradores.
- Consumo de calidad: cabe en tarjetas de consumo de 24 GB; para RTX 3090 la compatibilidad aparece en las etiquetas pero no se publica cifra de rendimiento.
- Despliegue: exclusivamente con NInfer-all (`iamwavecut/ninfer-all`, rama `master`, desde el commit `acdad409`), bien desde sus releases de GitHub bien con la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (usar `cuda12.9` en Pascal y Volta). El NInfer estándar rechaza el fichero; no se menciona soporte para llama.cpp, vLLM, TGI, Ollama ni transformers.
- Servicio: soporta de una a 64 peticiones concurrentes con reutilización de prefijo de prompt, incluidas imágenes.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados dentro de la información proporcionada más allá de las referencias de la propia model card y de los artefactos base; se comparan únicamente las variantes conocidas del mismo modelo.

| Modelo | Parámetros | Vista / contexto | Licencia | Ejecución |
|---|---|---|---|---|
| WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-all (este) | 31B denso | GGUF con visión y MTP integrados; ventana deslizante + atención completa | Apache 2.0 (enlace a licencia Gemma 4) | Solo NInfer-all; 272 tok/s en RTX 5090 |
| google/gemma-4-31B-it-qat-q4_0-gguf | 31B denso | GGUF QAT Q4_0 sin asistente ni torre de visión empaquetados | Licencia Gemma 4 | Ecosistema llama.cpp/ggml |
| google/gemma-4-31B-it-qat-q4_0-unquantized-assistant | Asistente MTP (4 bloques de 1024) | Componente de decodificación especulativa | Licencia Gemma 4 | Se usa junto al modelo principal |
| unsloth/gemma-4-31B-it-qat-GGUF (`mtp-gemma-4-31B-it.gguf`) | 31B + asistente MTP | GGUF QAT con MTP por separado | Apache 2.0 / Gemma 4 | llama.cpp |

## Limitaciones y advertencias

- El artefacto solo funciona en NInfer-all: el NInfer upstream no soporta la familia Gemma 4 ni los formatos `gguf_*`, y las versiones anteriores al commit `acdad409` no admiten las anchuras del 31B.
- La infraestructura del motor es un fork mantenido por un desarrollador individual que declara buscar patrocinio a largo plazo por coste de alquiler de GPU; es un factor de riesgo de mantenimiento a considerar en producción.
- Licencia heterogénea: el repositorio declara Apache 2.0 pero enlaza a la licencia específica de Gemma 4, por lo que las condiciones reales de uso comercial deben verificarse en ese documento antes de desplegar.
- Los pesos están cuantizados en Q4_0; no se publican evaluaciones de degradación de calidad frente al modelo sin cuantizar.
- No se ofrecen datos de idiomas soportados, sesgos conocidos ni tasas de alucinación.
- La decodificación especulativa depende de un asistente auxiliar y no de los pesos principales; las cifras de 169-272 tok/s corresponden a una carga concreta (solicitud de código con borradores) y no son extrapolables a todo tipo de prompt.
- El tokenizador solo repite exactamente 24 de 30 cadenas de tokens afectadas por el defecto conocido, según la propia model card; en tareas de reproducción literal de identificadores puede haber imprecisiones.
- No hay cifras de longitud de contexto en tokens, por lo que el dimensionamiento de ventanas de contexto debe validarse en pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-all
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-gguf
- Asistente base: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized-assistant
- GGUF con MTP de Unsloth: https://huggingface.co/unsloth/gemma-4-31B-it-qat-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (fork de WaveCut): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit con soporte de anchuras del 31B: https://github.com/iamwavecut/ninfer-all/commit/acdad409f6c32d5634d714767e05f7e1af96d536
- Tabla de rendimiento en gguf-cards: https://iamwavecut.github.io/ninfer-all/docs/performance/gguf-cards-2026-11.html
- Contacto para patrocinio: https://selit.ski/#contact
