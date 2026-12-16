# thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T0

## Resumen

ThinkingCap-Qwen4-35B-A3B-WSQ-T0 es una cuantización de precisión mixta del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, una variante de Qwen4-35B-A3B con razonamiento acortado y capacidad multimodal (texto e imagen). El autor de la cuantización es thelogicalgate, y el resultado está empaquetado específicamente para Apple Silicon mediante la librería MLX y el servidor MLX-Serve.

El modelo emplea una arquitectura MoE (mixture of experts) con 35.000 millones de parámetros totales y 3.000 millones activos, e incluye un codificador de visión BF16 (Qwen3-VL ViT) y una cabeza de decodificación especulativa nativa (MTP) en 8 bits. La cuantización WSQ-T0 comprime los bancos de expertos enrutados a 2,15 bits y mantiene las capas sensibles (atención, GDN, expertos compartidos, `lm_head`) en 8 bits, logrando un tronco efectivo de 3,13 bits por peso y un tamaño en disco de 27,4 GB.

Su relevancia radica en que permite ejecutar un modelo multimodal de 35B en Macs de 16 a 24 GB de RAM unificada con un consumo activo estimado de ~15,4 GiB a 64K de contexto, algo inviable con pesos en BF16 o incluso en cuantizaciones de 8 bits convencionales. La contrapartida es que requiere un plugin nativo propietario (`wsq.dylib`) para que MLX-Serve pueda decodificar los bancos de expertos WSQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atención densa, GDN, expertos compartidos y cabeza MTP; codificador de visión Qwen3-VL ViT |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 64K (referencia de RAM activa medida a 64K); no se especifica máximo adicional |
| Tipos de cuantizacion | WSQ-T0: MoE enrutado a 2,15 bits; capas densas/atención/MTP en 8 bits g64; visión y embeddings en BF16; tabla n-gram en 4 bits g32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |
| Tamano en disco | 27,4 GB (13,7 GB tronco LM + 0,89 GB visión BF16 + 12,8 GB tabla n-gram 4 bits) |
| RAM activa estimada | ~15,4 GiB a 64K de contexto (+0,83 GiB con visión) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura subyacente es `qwen4_moe`, un transformer con mezcla de expertos en el que los bancos de expertos enrutados se comprimen agresivamente con WSQ (Weight-Scaled Quantization) a 2,15 bits, mientras que las capas críticas para la estabilidad numérica —atención densa, GDN (gated delta network), expertos compartidos, `lm_head` y la cabeza MTP— se mantienen en 8 bits con grupo g64. Los embeddings, routers, normas y el codificador de visión Qwen3-VL ViT se conservan en BF16 exacto. La tabla de n-gramas de 4 bits (12,8 GB) se mapea en memoria desde CPU bajo demanda y no ocupa VRAM de GPU salvo que se active la opción de PLE en GPU.

El modelo base es la variante "shorter-thinking" de Bottlecap AI sobre Qwen4-35B-A3B, que incorpora una cabeza de decodificación especulativa MTP (multi-token prediction) nativa, aquí conservada en 8 bits para permitir decodificación especulativa exacta en MLX-Serve. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" acortado (variante shorter-thinking del modelo base).
- Generación de código, verificado en pruebas de humo con generación de código Python sin errores.
- Recuperación en contexto largo (needle retrieval) verificado a 64K de contexto.
- Salida JSON estricta, verificado sin errores.
- Capacidad multimodal de imagen a texto: OCR de imágenes verificado en pruebas de humo.
- Decodificación especulativa nativa mediante cabeza MTP en 8 bits.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente local en Mac con 16 GB de RAM: el modelo cabe con ~15,4 GiB activos a 64K de contexto usando `--no-vision` para liberar 0,83 GiB adicionales, permitiendo un asistente de chat y razonamiento totalmente local sin conexión a la nube.
- Procesamiento de documentos con OCR: el codificador de visión BF16 permite extraer texto de imágenes y capturas dentro de un flujo image-text-to-text, útil para digitalizar recibos, formularios o documentos escaneados en local.
- Generación de código en editor o pipeline local: el modelo produce código Python verificado y puede integrarse en flujos de autocompletado o revisión en un Mac de desarrollo, aprovechando la decodificación especulativa MTP para reducir latencia.
- Extracción estructurada de datos: la salida JSON estricta verificada permite usar el modelo para transformar texto o imágenes en registros JSON validables en procesos de ETL o ingesta de datos.
- Análisis de repositorios o documentos largos: con 64K de contexto y recuperación needle verificada, el modelo puede resumir o responder preguntas sobre contratos, informes o ficheros de código extensos en una sola pasada.
- Servidor de inferencia local con MLX-Serve: el formato MLX y la integración con MLX-Serve permiten exponer el modelo como servicio HTTP en una máquina Apple Silicon para uso compartido en red local por varios clientes.
- Prototipado de agentes multimodales en investigación: al combinar visión, contexto largo y decodificación especulativa en un único paquete de 27,4 GB, es adecuado para experimentar con pipelines de razonamiento visual en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona benchmarks de referencia WSQ de 376 ítems sobre la arquitectura `qwen4_moe` en el repositorio `github.com/thelogicalgate/wsq-mlx-serve` (medidos en Apple M5 Max, 40 GPU, 128 GB), pero no se incluyen cifras concretas en la información proporcionada. La variante calibrada WSQ-Cal reporta una divergencia KL de 0,199 en 40 capas retenidas, dato que corresponde a otro paquete y no a este T0.

## Requisitos de hardware

- VRAM/RAM unificada estimada: ~15,4 GiB activos a 64K de contexto sin visión; ~16,2 GiB con el codificador de visión BF16 activado (+0,83 GiB).
- La tabla n-gram de 4 bits (12,8 GB / 11,9 GiB) se mapea desde CPU por defecto y no consume VRAM de GPU salvo que se active PLE en GPU.
- GPU recomendadas: Apple Silicon exclusivamente (MLX). La model card referencia medidas en Apple M5 Max con 40 núcleos GPU y 128 GB; el objetivo declarado es Macs de 16 GB a 24 GB de RAM unificada.
- Cabe en Mac de 16 GB con `--no-vision` (o desactivando visión en MLX-Serve) para obtener margen adicional; en Mac de 24 GB cabe con visión activada.
- Despliegue: MLX-Serve v26.12.4 o v26.12.2 (macOS arm64) con el plugin nativo `wsq.dylib v1.0.3`. Sin ese plugin, MLX-Serve no puede decodificar los bancos de expertos WSQ.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual, al estar empaquetado en formato MLX con cuantización WSQ propietaria.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-WSQ-T0 (este) | 35B totales / 3B activos | 64K | WSQ-T0, 2,15 bits MoE, 27,4 GB | Apache-2.0 | Hugging Face, MLX-Serve + plugin `wsq.dylib` |
| ThinkingCap-Qwen4-35B-A3B-WSQ-T1 | 35B / 3B | 64K | WSQ-T1, 2,65 bits MoE, 29,5 GB | Apache-2.0 | Hugging Face, mismo plugin |
| ThinkingCap-Qwen4-35B-A3B-WSQ-T2 | 35B / 3B | 64K | WSQ-T2, 3,15 bits MoE, 31,5 GB | Apache-2.0 | Hugging Face, mismo plugin |
| ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T0 | 35B / 3B | 64K | WSQ-Cal-T0 calibrado, KL 0,199 | Apache-2.0 | Hugging Face, mismo plugin |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B (base) | 35B / 3B | no disponible | BF16 (tamano no disponible) | Apache-2.0 | Hugging Face |

Frente a las variantes T1 y T2 del mismo autor, T0 sacrifica precisión en los expertos enrutados (2,15 bits frente a 2,65 y 3,15 bits) a cambio de reducir el consumo activo a ~15,4 GiB y el tamaño en disco a 27,4 GB, lo que lo hace viable en Macs de 16 GB. La variante WSQ-Cal-T0 añade calibración de activaciones con la misma velocidad y plugin, a costa de un proceso de calibración previo.

## Limitaciones y advertencias

- Requiere un plugin nativo propietario y precompilado (`wsq.dylib v1.0.3`) que se ejecuta en proceso con permisos de usuario; el propio autor advierte de instalarlo bajo responsabilidad del usuario y recomienda verificar SHA-256, librerías enlazadas (`otool -L`) y símbolos importados (`nm -u`).
- La cuantización a 2,15 bits en los expertos enrutados puede degradar la calidad frente a T1, T2 o el modelo base en tareas sensibles a precisión numérica; no se han publicado métricas comparativas en la información disponible.
- El modelo base es una variante "shorter-thinking", por lo que el razonamiento puede ser menos profundo que en la versión estándar de Qwen4-35B-A3B.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se dispone de datos específicos de tasas de alucinación.
- Idiomas soportados no disponibles; no se puede garantizar el rendimiento multilingüe.
- Restricción de plataforma: solo Apple Silicon con MLX; no hay soporte para GPUs NVIDIA, AMD ni despliegues en servidores x86 convencionales.
- La licencia Apache-2.0 del modelo base permite uso comercial, pero la dependencia del plugin binario propietario añade una capa de auditoría y riesgo operativo en producción.
- En Macs de 16 GB es necesario desactivar la visión (`--no-vision`) para disponer de margen de memoria; con visión activada el consumo activo puede acercarse al límite del sistema.
- No se dispone de información sobre sesgos conocidos ni de composición del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T0
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Variante calibrada: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T0
- Variante T1: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T1
- Variante T2: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T2
- Repositorio del plugin: https://github.com/thelogicalgate/wsq-mlx-serve
- Release del plugin para MLX-Serve v26.12.4: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.4
- Release del plugin para MLX-Serve v26.12.2: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.2
- Benchmarks de referencia WSQ: https://github.com/thelogicalgate/wsq-mlx-serve#live-measured-benchmarks-apple-m5-max-40-gpu-128-gb
- MLX-Serve: https://github.com/ddalcu/mlx-serve
