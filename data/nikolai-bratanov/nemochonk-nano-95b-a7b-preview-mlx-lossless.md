# nikolai-bratanov/NemoChonk-Nano-95B-A7B-Preview-MLX-lossless

## Resumen

NemoChonk-Nano-95B-A7B-Preview MLX lossless es una conversión a formato MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, una variante multimodal (image-text-to-text) de la familia Mistral Large 5 con arquitectura de mezcla de expertos. La conversión la mantiene el usuario nikolai-bratanov y está pensada para el runtime oMLX en macOS, con el objetivo de ofrecer un binario bit a bit fiel a los pesos que sirve el stack de referencia de Mistral, sin recuantización adicional.

El modelo conserva tanto la torre de visión como la cabeza MTP (multi-token prediction) del checkpoint original. El peso total del repositorio es de 61,9 GB en 12 shards, y oMLX reporta 57,7 GB de memoria para el modelo cargado, con una caché KV en BF16 que añade aproximadamente 10 GiB por millón de tokens de contexto, permitiendo ventanas de hasta 1.048.576 tokens en Macs de 128 GB.

Su relevancia reside en ser una alternativa de alta fidelidad frente a packs cuantizados como oQ4e-mtp: mantiene exactamente los valores FP8/MXFP4/MXFP8 del release original, a costa de una velocidad de decodificación menor (28-33 tokens/s con MTP en un M5 Max, frente a unos 100 tokens/s del pack cuantizado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), atención lineal, torre de visión y cabeza MTP |
| Parametros totales | 95B (según el nombre del checkpoint) |
| Parametros activos | 7B (según el nombre del checkpoint) |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (tensores con `qscale_weight`), BF16 (resto); no recuantizado respecto al release |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other") |
| Formato de pesos | safetensors MLX (12 shards, 61,86 GB / 57,61 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es la variante NemoChonk-Nano-95B-A7B-Preview de Mistral Large 5, con arquitectura MoE de 95B parámetros totales y 7B activos, atención lineal en determinadas capas, torre de visión para entradas image-text-to-text y una cabeza MTP (multi-token prediction) para decodificación especulativa. El release original almacena el tronco en BF16, con expertos enrutados en MXFP4 (escalas E8M0 por bloque de 32) y ciertos tensores (expertos compartidos, capas FFN densas, proyecciones MQA `qkv_proj` y `o_proj`, indexer `wq_b`, `eagle_linear` de MTP) en FP8 E4M3 con escalas UE8M0 por bloque de 1x32.

La conversión de nikolai-bratanov reproduce exactamente esos valores: 58 tensores MXFP4, 94 tensores MXFP8 y 1.053 tensores en punto flotante (BF16/F32). No se ha recuantizado nada; cada tensor MXFP8 se decontrajo durante la build para verificar que coincide con el peso FP8 del release (94 de 94 asserts superados). Los nombres de tensores, fusiones y el "FP8 snap" provienen del sanitizador de Mistral Large 5 de oMLX (`omlx/patches/mistral_large5/oq.py`), y el chat template se toma del pack oQ4e-mtp, manteniendo siempre el razonamiento previo. No se dispone de información sobre el dataset de entrenamiento, número de tokens o técnicas de alineamiento (RLHF/DPO) empleadas en el modelo original.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 1.048.576 tokens).
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text) mediante la torre de visión incluida.
- Razonamiento y cadena de pensamiento, con conservación del razonamiento previo en el chat template.
- Decodificación especulativa mediante MTP, con aceptación del 58-92% de tokens redactados en cargas de trabajo de agentes según las pruebas del autor.
- Soporte de tool calling / function calling verificado en oMLX 0.8.10.dev1 (las llamadas a herramientas se parsean correctamente).
- Capacidades multilingües: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente de agentes con contexto extenso: el modelo admite hasta 1.048.576 tokens de ventana y tool calling, lo que permite mantener estado de conversación prolongado y encadenar llamadas a herramientas en flujos multi-paso.
- Análisis de documentos largos con imágenes: al combinar torre de visión y ventana de un millón de tokens, puede procesar informes extensos con figuras o capturas integradas en una sola pasada.
- Generación de código asistida por contexto de repositorio: con 1M tokens de contexto puede ingerir múltiples ficheros y mantener coherencia en tareas de refactorización o revisión.
- Investigación sobre cuantización y fidelidad numérica: al ser una conversión lossless verificada tensor a tensor, sirve como referencia para comparar el impacto de esquemas cuantizados (oQ4e, 8-bit afín) frente al stack FP8 original de Mistral.
- Evaluación de runtimes MLX en Apple Silicon: permite medir el rendimiento de atención lineal, MTP y capas MXFP8/MXFP4 dentro de oMLX sin la distorsión de una recuantización adicional.
- Despliegue local en Mac de 128 GB para flujos confidenciales: el modelo cabe en memoria en un M5 Max de 128 GB con hasta 1M tokens de contexto, permitiendo inferencia local sin salida de datos.
- Benchmarking de decodificación especulativa: la cabeza MTP incluida permite estudiar tasas de aceptación de borradores y comparar configuraciones con y sin MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor sí reporta métricas de rendimiento operativo:

| Metrica | Valor |
|---|---|
| Velocidad de decodificación (M5 Max, 128 GB, MTP activo, contexto 8K-57K) | 28-33 tokens/s |
| Velocidad de referencia del pack oQ4e-mtp en el mismo equipo | ~100 tokens/s |
| Tasa de aceptación de tokens MTP en carga de agentes | 58-92% |
| Memoria del modelo cargado (oMLX) | 57,7 GB |
| Caché KV BF16 por millón de tokens | ~10 GiB |
| Diferencia frente a oQ4e-mtp en 217 tensores 8-bit afín | 0,57% RMS relativo (mediana; máx. 1,31%) |

## Requisitos de hardware

- Memoria: 57,7 GB reportados por oMLX para el modelo cargado; con caché KV BF16 de ~10 GiB por millón de tokens, la ventana completa de 1.048.576 tokens cabe en un Mac de 128 GB.
- Equipo recomendado: Apple Silicon con 128 GB unificados (probado en M5 Max).
- GPU consumer: no está pensado para GPUs NVIDIA; los pesos están en formato MLX y el runtime es oMLX sobre macOS. No se dispone de datos para CUDA.
- Opciones de despliegue: exclusivamente oMLX 0.8.10.dev1 o superior (runtime `mistral_large5`); no probado en otros runtimes MLX como mlx-lm.
- Latencia y throughput: 28-33 tokens/s con MTP en un M5 Max (128 GB) con oMLX 0.8.10.dev1; la decodificación se ve penalizada por las proyecciones de atención lineal en BF16 y por `lm_head`, que aproximadamente duplican los bytes leídos por token, y por la ausencia de fast paths afín 8-bit para las capas BF16 y MXFP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Comentario |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview MLX lossless (este) | 95B totales / 7B activos | 1.048.576 | MLX mxfp4/mxfp8/BF16 | Mistral 5 Ecosystem Open-Weight | Fiel al stack FP8 de Mistral; ~28-33 tok/s en M5 Max |
| mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | 95B totales / 7B activos | no disponible | MLX 4-bit (oQ4e) | Mistral 5 Ecosystem Open-Weight (presumible) | ~100 tok/s en el mismo equipo; 0,57% RMS de error en 217 tensores |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95B totales / 7B activos | no disponible | safetensors BF16/FP8 | Mistral 5 Ecosystem Open-Weight | Stack de referencia de Mistral; requiere runtime propio |

## Limitaciones y advertencias

- Licencia restrictiva: la Mistral 5 Ecosystem Open-Weight License exige una licencia comercial separada de Mistral para negocios de Model-as-a-Service y para empresas con más de 1.000 millones de dólares de ingresos anuales (sección 2).
- Conversión no oficial: este repositorio no está afiliado ni respaldado por Mistral AI; es una build independiente realizada por el usuario nikolai-bratanov.
- Compatibilidad limitada: solo se ha probado en oMLX 0.8.10.dev1 (app de macOS); no se garantiza funcionamiento en otros runtimes MLX.
- Sesgos y alucinaciones del modelo base: no hay datos publicados específicos en la información disponible, pero se aplican los riesgos habituales de un modelo de lenguaje grande en producción.
- Idiomas soportados no documentados; ningún dato sobre cobertura multilingüe.
- Rendimiento de decodificación notablemente inferior al pack oQ4e-mtp por la fidelidad de pesos, la atención lineal en BF16 y la falta de fast paths para capas BF16/MXFP8.
- Sin benchmarks publicados: no hay resultados de MMLU, HumanEval, GSM8K ni similares para evaluar rendimiento comparativo objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nikolai-bratanov/NemoChonk-Nano-95B-A7B-Preview-MLX-lossless
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pack cuantizado de referencia: https://huggingface.co/mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Runtime oMLX: https://github.com/jundot/omlx
- Licencia: LICENSE.md del repositorio (Mistral 5 Ecosystem Open-Weight License)
