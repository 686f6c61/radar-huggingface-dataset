# Somainer/rein-2b-audio-live-v3-mlx

## Resumen

Rein-2B Audio Live v3 (MLX Mixed-Precision) es un modelo multimodal de audio y texto empaquetado en formato MLX de precisión mixta por el autor Somainer, orientado a inferencia en dispositivo (on-device) sobre Apple Silicon. El paquete, de 1,56 GiB repartidos en 12 archivos de ejecución, combina un codificador de audio AuT, un proyector MLP de dos capas, un backbone de texto Qwen3.5-2B con atención híbrida (lineal y completa) y una cabeza de predicción multi-token (MTP) para decodificación especulativa.

El modelo se deriva de dos bases de código abierto bajo Apache 2.0: Qwen/Qwen3.5-2B y Qwen/Qwen3-ASR-1.7B. Su propósito es la comprensión de audio en streaming con baja latencia y el soporte de decodificación especulativa en macOS e iOS dentro de un presupuesto de memoria de 8 GB de RAM en iPhone.

Es relevante porque demuestra una receta de cuantización mixta concreta (backbone en 4 bits, embeddings en 6 bits, codificador de audio y proyector en 8 bits) y una integración con `mlx-swift-lm` a partir de la versión 3.33.0, lo que permite ejecutar un modelo multimodal de audio en hardware de consumo y móvil sin servidores externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de texto Qwen3.5 con atención híbrida (lineal y completa), 24 capas, `hidden_size=2048`; codificador de audio AuT de 24 capas Transformer (`d_model=1024`, 16 cabezas); proyector MLP de 2 capas; cabeza MTP de 1 capa |
| Parametros totales | No disponible como cifra agregada; el codificador de audio declara 0,314B y la cabeza MTP 60,8M. El recuento de parámetros del paquete figura como no verificado |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX precisión mixta (receta `C6`): backbone 4-bit grupo 32 afín, `embed_tokens` 6-bit grupo 64 afín, cabeza MTP 4-bit grupo 32 afín, codificador de audio 8-bit grupo 64 afín, proyector 8-bit grupo 64 afín |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` en formato MLX (librería `mlx`); incluye `manifest.json` con tamaños y sumas SHA-256 |

## Arquitectura y entrenamiento

El paquete ensambla cuatro componentes. El codificador de audio `audio_encoder/` emplea una arquitectura AuT con 24 capas Transformer, `d_model=1024`, 16 cabezas de atención y entrada de espectrograma mel de 128 bins en disposición NHWC para `conv2d`. El proyector `audio_projector/` es un MLP de dos capas (`1024 -> 2048 -> 2048`) con activación GELU que alinea las características del codificador con el espacio oculto del backbone de texto. El backbone es Qwen3.5-2B (24 capas, `hidden_size=2048`, `vocab_size=248320`, embeddings ligados) y la cabeza MTP es una capa de 60,8M parámetros que comparte embeddings con el backbone (`mtp_use_dedicated_embeddings: false`).

La innovación técnica destacable es doble. Por un lado, la receta de cuantización mixta `C6` asigna precisión distinta por componente para minimizar la pérdida de calidad en las partes sensibles (codificador de audio y proyector en 8 bits, embeddings en 6 bits) mientras comprime el backbone a 4 bits. Por otro lado, la cabeza MTP habilita decodificación especulativa en Apple Silicon. La model card no aporta datos sobre el corpus de entrenamiento, volumen de tokens, composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO; esa información es no disponible. El paquete define tokens especiales de audio (`<|audio_start|>` 248070, `<|audio_end|>` 248071, `<|audio_pad|>` 248076) y tokens EOS en `generation_config.json` (248046, 248044).

## Capacidades

- Comprensión de audio en streaming y multimodalidad audio-texto mediante el codificador AuT y el proyector MLP.
- Generación de texto multilingüe heredada del backbone Qwen3.5-2B (idiomas concretos no especificados en la información disponible).
- Decodificación especulativa mediante la cabeza MTP, orientada a reducir latencia en Apple Silicon.
- Ejecución en dispositivo (on-device) en macOS e iOS con presupuesto de 8 GB de RAM en iPhone.
- Integración con `mlx-swift-lm >= 3.33.0` mediante `Qwen35TextModel`, `Qwen35MTPDraftModel` y `PerLayerQuantization`.
- Carga en Python con `mlx-lm` registrando el mapeo `qwen3_5_text -> qwen3_5`.
- Convenciones MLX documentadas para pesos: RMSNorm con `scale` desplazado +1, convoluciones 1D channels-last `[C, K, 1]` y convoluciones 2D NHWC `[O, kH, kW, I]`.
- No se documentan capacidades de visión, tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Subtitulado y transcripción en directo en macOS: el codificador de audio con espectrograma mel de 128 bins y el backbone de texto permiten transcribir y describir audio en streaming sin salir del equipo, con un presupuesto de 1,56 GiB en disco.
- Asistentes de voz en iPhone dentro del límite de 8 GB de RAM: el empaquetado mixto (4/6/8 bits) y la compatibilidad con `mlx-swift-lm` lo hacen adecuado para integrar un asistente local con reconocimiento de audio, sin depender de la nube.
- Clasificación y etiquetado de contenido de audio en lotes sobre portátiles Apple Silicon: cargando el paquete en Python con `mlx-lm` se pueden procesar archivos de audio para resumir o etiquetar llamadas, reuniones o grabaciones.
- Aplicaciones de accesibilidad para personas con discapacidad auditiva: la combinación de entrada de audio y generación de texto permite mostrar subtítulos o resúmenes en tiempo real en dispositivos móviles.
- Investigación en decodificación especulativa: la cabeza MTP de 60,8M parámetros y `route_b_config.json` ofrecen un banco de pruebas reproducible para medir aceleraciones de decodificación especulativa en MLX.
- Prototipado de agentes de voz locales para entornos sin conectividad: el despliegue on-device evita el envío de audio a servidores, lo que resulta útil en escenarios con requisitos de privacidad o redes aisladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento y memoria del paquete: 1,56 GiB (1.597,69 MiB) repartidos en 12 archivos; en memoria de trabajo hay que añadir los buffers de activaciones durante la inferencia, aunque la información disponible no cuantifica el pico de RAM.
- Hardware objetivo: Apple Silicon (macOS e iOS), con presupuesto declarado de 8 GB de RAM en iPhone.
- Cabe en GPU de consumo: sí, en GPUs integradas de Apple Silicon; no se documenta soporte para CUDA ni GPUs NVIDIA (A100, H100, RTX 4090) en la información disponible.
- Opciones de despliegue: MLX en Python (`mlx-lm` con el remapeo `qwen3_5_text -> qwen3_5`) y `mlx-swift-lm >= 3.33.0` para Swift. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Inferencia multimodal completa: requiere cargar `audio_encoder/` y `audio_projector/` junto a `model.safetensors`, usando `route_b_config.json` y `manifest.json`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| Rein-2B Audio Live v3 (MLX Mixed-Precision) | No agregado; codificador audio 0,314B y MTP 60,8M | No disponible | Apache 2.0 | Apple Silicon (MLX) | Precisión mixta 4/6/8 bits, 1,56 GiB, con cabeza MTP |
| Qwen/Qwen3.5-2B | 2B | No disponible | Apache 2.0 | Multiplataforma | Base del backbone de texto; no incluye audio en la información disponible |
| Qwen/Qwen3-ASR-1.7B | 1,7B | No disponible | Apache 2.0 | Multiplataforma | Base del componente de reconocimiento de voz |
| Otros modelos multimodal audio-texto on-device | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta análisis de sesgo.
- Riesgo de alucinación: no se documenta evaluación; al ser un modelo de 2B en backbone cuantizado a 4 bits, el riesgo de generación incorrecta en tareas de razonamiento debe considerarse en producción.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingüe sin verificarla.
- Longitud de contexto: no disponible; esto impide dimensionar casos de uso sobre audio o texto largo sin pruebas previas.
- Recuento de parámetros del paquete sin verificar según la propia model card; no inferir tamaño de memoria a partir de ese dato.
- La cuantización mixta (4 bits en el backbone) puede degradar la calidad respecto al modelo base en tareas sensibles; se recomienda validación previa.
- Restricciones de licencia: Apache 2.0, lo que permite uso comercial y modificación con atribución y conservación de avisos; verificar además las obligaciones derivadas de los modelos base (Qwen3.5-2B y Qwen3-ASR-1.7B), ambos Apache 2.0.
- El despliegue está limitado a Apple Silicon; no hay soporte documentado para servidores con GPU NVIDIA ni para motores de inferencia habituales como vLLM o TGI.
- El autor indica que se debe registrar el mapeo `qwen3_5_text -> qwen3_5` al cargar con `mlx-lm`; omitirlo impide cargar el backbone de texto.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación comunitaria ni benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Somainer/rein-2b-audio-live-v3-mlx
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
