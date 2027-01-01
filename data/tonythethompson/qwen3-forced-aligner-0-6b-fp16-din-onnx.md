# tonythethompson/qwen3-forced-aligner-0.6b-fp16-din-onnx

## Resumen

Qwen3-ForcedAligner-0.6B es un modelo de alineacion forzada (forced alignment) de 0,6 mil millones de parametros desarrollado por Alibaba Qwen. Su tarea consiste en, dado un audio y su transcripcion, devolver las marcas temporales a nivel de palabra, un paso intermedio imprescindible en subtitulado, doblaje, sincronizacion labial y pipelines de TTS.

La ficha que nos ocupa no es el modelo original, sino un paquete derivado exportado a ONNX en FP16 por el usuario tonythethompson mediante la herramienta NVIDIA/din-deploy. El objetivo de esta exportacion es ofrecer un bundle listo para inferencia en ONNX Runtime con aceleracion TensorRT-RTX, sin dependencias de operadores contrib de ONNX y con pesos fijados a una revision concreta del modelo upstream, lo que facilita la reproducibilidad en produccion.

Es relevante ahora porque demuestra una practica creciente: publicar artefactos de despliegue pre-cuantizados y "pinned" a partir de modelos de pesos abiertos, con metricas de latencia y deriva medidas frente a la referencia FP32. Aun asi, el repositorio es muy reciente (creado el 1 de enero de 2027), sin descargas ni likes, y la informacion disponible sobre el propio modelo es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), exportado a grafo ONNX opset 24 con operador `ai.onnx::Attention` |
| Parametros totales | 0,6 mil millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (unico formato publicado en este repositorio) |
| Idiomas soportados | en, zh, yue, fr, de, it, ja, ko, pt, ru, es (11 idiomas segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (FP16, opset 24); tamano del repositorio 1,9 GB |

## Arquitectura y entrenamiento

El modelo procede de la familia Qwen3, con arquitectura transformer de 0,6 mil millones de parametros y una tarea especifica: alineacion forzada entre audio y transcripcion textual para producir marcas temporales por palabra. El repositorio publicado no contiene informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, el uso de RLHF/DPO ni detalles del tokenizador o del codificador de audio.

Como innovacion destacable a nivel de despliegue, la exportacion se ha realizado con NVIDIA/din-deploy (revisiones `6bd9a2a9` y `6bd9a2a9d7d671b72a37b502ad64ab28fe31cce4`) a partir de la revision upstream `c7cbfc2048c462b0d63a45797104fc9db3ad62b7`. El grafo resultante emplea el operador estandar `ai.onnx::Attention` de ONNX opset 24, con cero operadores contrib, lo que favorece la portabilidad entre motores compatibles con ONNX. Precisamente por esa ausencia de operadores contrib, algunas peculiaridades de la exportacion (por ejemplo, dinamicas de atencion no soportadas por TensorRT-RTX en FP16) pueden explicar la deriva descrita en `NOTICE.md`, detalle que conviene revisar antes de adoptar el artefacto.

## Capacidades

- Alineacion forzada de audio contra una transcripcion dada, devolviendo marcas temporales por palabra.
- Soporte multilingue en 11 idiomas (en, zh, yue, fr, de, it, ja, ko, pt, ru, es).
- Inferencia optimizada en ONNX Runtime con backend TensorRT-RTX para GPU NVIDIA.
- Encaje en pipelines de reconocimiento automatico del habla (pipeline declarado: automatic-speech-recognition).
- Capacidad de ejecutarse en FP32 sobre CPU como referencia (se reportan metricas de deriva frente a una linea base FP32 CPU).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni etiquetas think en la informacion disponible.

## Casos de uso

- Subtitulado automatico: tras obtener una transcripcion con un sistema ASR, este modelo alinea cada palabra con su marca temporal para generar subtitulos SRT/VTT. La latencia medida (97,2 ms para 24,5 s de audio en GPU) lo hace apto para flujos de post-procesado en casi tiempo real.
- Doblaje y sincronizacion labial: asignar a cada palabra de la transcripcion su intervalo exacto permite ajustar la duracion de locuciones generadas por TTS o editar pistas de audio sin reescuchar manualmente.
- Anotacion de corpus de voz: etiquetar automáticamente miles de horas de audio con marcas temporales por palabra para entrenar modelos de ASR, TTS o reconocimiento de emociones.
- Busqueda y recorte preciso de audio: extraer el segmento exacto de una grabacion asociado a una palabra/frase para búsqueda en archivos de medios o edición no lineal.
- Evaluacion de calidad de TTS/ASR: comparar las marcas temporales predichas con las de referencia permite medir desviaciones (drift) por sistema y detectar errores de alineacion.
- Pipelines web de transcripcion en produccion: gracias a ONNX Runtime y al grafo sin operadores contrib, puede integrarse con backends estándar (ONNX Runtime Server, Triton con backend ONNX) y desplegarse sobre GPUs NVIDIA ya existentes.
- Inferencia en servidor de bajo consumo: los 0,6B en FP16 (~1,2 GB de pesos) permiten servir en GPUs de gama media o incluso compartir GPU con otros servicios.

## Benchmarks y rendimiento

Los únicos datos públicos del repositorio son las mediciones de calificación Trackdub en una RTX 5070 con TensorRT-RTX 1.8.1:

| Clip | Latencia en caliente | Throughput | Deriva vs FP32 CPU (mediana / p95 / max) |
|---|---:|---:|---:|
| EN (10,005 s, 10 palabras) | 51,2 ms | 195,4x tiempo real | 0 / 0 / 0 ms |
| ES (24,488 s, 76 palabras) | 97,2 ms | 252,0x tiempo real | 0 / 80 / 240 ms |

No se han publicado resultados de benchmarks académicos (MMLU, WER, DER, entre otros) en la informacion disponible. Nótese que la deriva p95/max en español (80 ms y 240 ms) es sustancial y probablemente debida a la ausencia de atención dinámica en el grafo exportado.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 1,9 GB; los pesos en FP16 son aproximadamente 1,2 GB, de forma que caben con holgura en GPUs con 8-12 GB de VRAM.
- GPUs recomendadas: RTX 5070 (configuración medida con TensorRT-RTX 1.8.1); son válidas otras GPUs NVIDIA compatibles con TensorRT-RTX (por ejemplo, series RTX Ada o Blackwell); para un patrón más general se puede usar ONNX Runtime CUDA o CPU.
- Cabe en GPU de consumo: sí, al tratarse de un modelo de 0,6B en FP16, encaja en RTX 3060 12 GB o superiores; también es viable en CPU con ONNX Runtime en FP32.
- Opciones de despliegue: ONNX Runtime (CPU/CUDA), TensorRT-RTX con backend ONNX, Triton Inference Server (backend ONNX). No se mencionan GGUF, llama.cpp, Ollama, vLLM ni TGI para este artefacto.
- Latencia y throughput: 51,2 ms para 10 s de audio (195x tiempo real) y 97,2 ms para 24,5 s (252x tiempo real) en RTX 5070; la deriva frente a FP32 CPU puede alcanzar 240 ms en un clip español.

## Comparativa con modelos similares

No se han publicado en la información disponible modelos comparables en la misma categoría (forzado de alineación audio-texto). Como referencia indirecta, el propio repositorio apunta a su modelo base:

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3-ForcedAligner-0.6B (upstream) | 0,6B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| tonythethompson/qwen3-forced-aligner-0.6b-fp16-din-onnx | 0,6B | no disponible | 195-252x tiempo real (RTX 5070, FP16) | Apache-2.0 | Hugging Face (nuevo, 0 descargas) |

No se detallan alternativas de la misma categoría (por ejemplo, otros alineadores forzados) en la información proporcionada.

## Limitaciones y advertencias

- La deriva máxima frente a FP32 es de 240 ms en el clip español medido; conviene validar los resultados en cada idioma antes de usarlo en producción, especialmente donde la sincronización precisa sea crítica.
- El repositorio es de autor individual (tonythethompson), muy reciente (creado el mismo día de 2027-01-01) y sin descargas ni likes; no está claro que se mantenga actualizado frente a versiones del modelo base.
- Los pesos están fijados a una revisión concreta del upstream y a una versión de NVIDIA/din-deploy y de TensorRT-RTX; la compatibilidad con otras versiones de runtime no se garantiza.
- Solo se ofrece FP16 (opset 24), lo que implica que en hardware sin soporte adecuado (algunas CPUs y GPUs antiguas) puede degradarse el rendimiento o requerir conversiones manuales.
- La información de contexto máximo, tamaño de segmentos admitidos y probabilidades de alucinación/escoramiento no está publicada.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar `LICENSE.Apache-2.0` y `NOTICE.md` del repositorio, especialmente los avisos sobre derivas y soporte de operadores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tonythethompson/qwen3-forced-aligner-0.6b-fp16-din-onnx
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- Exportador NVIDIA/din-deploy: https://github.com/NVIDIA/din-deploy
