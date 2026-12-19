# wrinkle1146/BSB-Subtitle-Sponsor-Detector

## Resumen

BSB-Subtitle-Sponsor-Detector es un modelo de clasificación de tokens (token-classification) desarrollado por wrinkle1146, un fine-tuning de `jhu-clsp/mmBERT-small` (encoder bidireccional ModernBERT de 0,14B parámetros) especializado en detectar segmentos patrocinados incrustados en subtítulos de vídeos de Bilibili. Resuelve un problema concreto: identificar automáticamente los tramos de patrocinio dentro de transcripciones de vídeo, para que herramientas de bloqueo de patrocinadores (tipo SponsorBlock) puedan saltarlos sin depender exclusivamente de anotaciones manuales de la comunidad.

El modelo se distribuye únicamente en formato ONNX y está empaquetado para inferencia en navegador mediante `@huggingface/transformers` (transformers.js), con soporte para WebGPU y WASM. Incluye cuatro variantes de cuantización (q4f16, fp16, int8 y fp32) que van de ~103 MB a ~563 MB, lo que permite ejecutarlo en el dispositivo del usuario sin servidor. Está entrenado sobre 26.911 vídeos y reporta un Span F1 (IoU ≥ 0,50) de 0,9267 sobre un conjunto de test de 1.363 vídeos, con una tasa de falsos positivos del 1,27 % en vídeos sin patrocinio.

Su relevancia actual radica en que demuestra un caso de uso práctico de modelos pequeños (0,14B) cuantizados a 4 bits ejecutándose en el navegador con latencias de ~24 ms en WebGPU, lo que abre la puerta a detección de contenido en cliente sin costes de infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT bidireccional (encoder), `model_type: modernbert`, `hidden_size: 384` |
| Parametros totales | 0,14B (140 millones, según la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la inferencia usa ventanas deslizantes de 1024 tokens con solapamiento de 128 |
| Tipos de cuantizacion | q4f16 (4-bit embeddings + 8-bit backbone + fp16 head), fp16, int8 dinámico, fp32 |
| Idiomas soportados | Chino (zh) e inglés (en); el entrenamiento se realizó sobre subtítulos en chino de Bilibili |
| Licencia | MIT (pesos); las etiquetas de entrenamiento derivan de bases de datos con licencia CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX exclusivamente (`model_q4f16.onnx`, `model_fp16.onnx`, `model_int8.onnx`, `model.onnx` + `.onnx_data`); no incluye `model.safetensors` de PyTorch |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `jhu-clsp/mmBERT-small`, un encoder ModernBERT bidireccional de 0,14B parámetros con `hidden_size` de 384. La tarea es de clasificación de tokens con dos etiquetas (`0: non_sponsor`, `1: sponsor`), lo que permite asignar una probabilidad de patrocinio a cada token del subtítulo. El pipeline de postprocesado, definido en `postprocess.json`, concatena las cues de subtítulo con `"\n"`, desliza ventanas de 1024 tokens con solapamiento de 128, cose las probabilidades por token con la política `bidirectional_max_margin`, promedia por cue y aplica un umbral recomendado de 0,90 (0,95 para precisión conservadora); después fusiona huecos de ≤ 6 s y descarta tramos de < 5 s.

El entrenamiento se realizó sobre 26.911 vídeos: 22.619 con pistas `bili_cc` (subtítulos oficiales o generados por IA de Bilibili) y 7.018 con transcripciones generadas mediante `faster-whisper large-v3-turbo` con decodificación VAD secuencial. Las etiquetas provienen de las bases de datos de segmentos de BilibiliSponsorBlock / SponsorBlock. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de alineación adicionales; se trata de un entrenamiento supervisado de clasificación de tokens. La innovación técnica destacable es el empaquetado para inferencia en navegador con WebGPU y WASM, con cuantización híbrida q4f16 que combina embeddings de 4 bits (`GatherBlockQuantized`), backbone de 8 bits (`MatMulNBits`) y cabeza en fp16.

## Capacidades

- Clasificación de tokens para detección de segmentos patrocinados en subtítulos, con probabilidad por token y por cue.
- Procesamiento de transcripciones en chino (principal) e inglés.
- Inferencia en navegador mediante transformers.js con WebGPU y WASM, sin servidor.
- Postprocesado integrado mediante contrato de ventana deslizante y cosido de cues (`window_size=1024`, `window_overlap=128`, `stitch_policy=bidirectional_max_margin`, `recommended_threshold=0.90`).
- Capacidad de fusionar huecos y descartar tramos cortos para producir spans de patrocinio utilizables por un bloqueador.
- No dispone de tool calling, function calling, modo de razonamiento (thinking), visión, audio ni capacidades de agente; es un encoder de clasificación, no un modelo generativo.

## Casos de uso

- Bloqueo automático de patrocinadores en Bilibili: el modelo se integra en una extensión de navegador (Chromium MV3, offscreen worker) que descarga los ONNX desde Hugging Face y detecta en el dispositivo los tramos de patrocinio para saltarlos, sin enviar subtítulos a un servidor.
- Detección en cliente sin costes de infraestructura: al ejecutarse con WebGPU (~24 ms p50 en RTX 4070 Ti con q4f16) o WASM (~894 ms p50 con int8), permite procesar vídeos en el navegador del usuario sin GPU en la nube.
- Análisis de archivos de subtítulos en lote: un pipeline offline con `onnxruntime` puede procesar transcripciones `bili_cc` o `whisper` y generar marcas de patrocinio para bases de datos o herramientas de curación.
- Investigación sobre detección de contenido promocional: el dataset de etiquetas (sin texto de subtítulos) y el pipeline de entrenamiento/evaluación publicados en GitHub permiten reproducir y extender el trabajo a otros idiomas o plataformas.
- Filtrado previo en sistemas de recomendación o resumen de vídeo: marcar tramos patrocinados para excluirlos de resúmenes automáticos o de índices de búsqueda.
- Evaluación comparativa de modelos pequeños cuantizados en navegador: sirve como referencia reproducible de latencia y precisión (Span F1@0,5 de 0,9267) para estudiar el compromiso entre cuantización y calidad en WebGPU/WASM.
- Moderación interna de catálogos de vídeo: detectar patrocinios no declarados en plataformas propias que usen subtítulos en chino, siempre que se respete la restricción de licencia de las etiquetas.

## Benchmarks y rendimiento

Evaluación sobre 1.363 vídeos con umbral 0,90:

| Metrica | Valor global | bili_cc | whisper |
|---|---|---|---|
| Cue F1 | 0,9432 (P 0,9765 / R 0,9122) | no disponible | no disponible |
| Span F1 (IoU ≥ 0,50) | 0,9267 | 0,9323 | 0,9087 |
| Span F1 (IoU ≥ 0,75) | 0,8872 | 0,8916 | no disponible |
| Boundary MAE | 1,905 s | 1,838 s | no disponible |
| False Positive Rate en vídeos limpios | 1,27 % (4/314) | no disponible | no disponible |

Latencia en navegador:

| Entorno | Variante | p50 | p95 | Diferencia media de probabilidad |
|---|---|---|---|---|
| WebGPU (RTX 4070 Ti, seq=1024) | q4f16 | 24,5 ms | 27,9 ms | 0,00074 |
| WebGPU (RTX 4070 Ti, seq=1024) | fp16 | 23,9 ms | 28,3 ms | 0,00020 |
| WASM 4 hilos (longitud dinámica) | int8 | 894,5 ms | 952,8 ms | 0,00072 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son específicas de la tarea de detección de patrocinadores.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo se ejecuta en navegador o con `onnxruntime`. El tamaño de los pesos va de ~103 MB (q4f16) a ~563 MB (fp32).
- GPU recomendadas: cualquier GPU con soporte WebGPU para la ruta acelerada; la model card reporta mediciones en una RTX 4070 Ti. En WASM funciona en CPU con 4 hilos.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño de 0,14B y las variantes cuantizadas de 103–282 MB; también en equipos sin GPU dedicada mediante WASM.
- Opciones de despliegue: `@huggingface/transformers` (transformers.js) en navegador con WebGPU o WASM; `onnxruntime` en servidor o escritorio. No es cargable con `transformers` + `torch` `from_pretrained` porque el repositorio no incluye pesos PyTorch.
- Latencia y throughput: WebGPU q4f16 ~24,5 ms p50 / 27,9 ms p95 por ventana de 1024 tokens; WASM int8 ~894,5 ms p50 / 952,8 ms p95. No se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BSB-Subtitle-Sponsor-Detector (este) | 0,14B | Ventana de 1024 tokens con solapamiento 128 | Clasificación de tokens (patrocinio en subtítulos) | MIT (pesos); etiquetas CC BY-NC-SA 4.0 | Hugging Face, solo ONNX |
| jhu-clsp/mmBERT-small (modelo base) | 0,14B | No disponible | Encoder multilingüe general | MIT | Hugging Face |
| Modelos de clasificación de tokens basados en BERT multilingüe | ~0,1–0,3B | Típicamente 512 tokens | Clasificación de tokens genérica | Variable | Hugging Face |

No se dispone en la información proporcionada de comparativas publicadas frente a otros detectores de patrocinadores; la comparación con el modelo base es la más directa, ya que este modelo es un fine-tuning de `jhu-clsp/mmBERT-small` con la misma arquitectura y tamaño.

## Limitaciones y advertencias

- Entrenado sobre subtítulos en chino de Bilibili; la precisión baja en transcripciones `whisper` (Span F1@0,5 de 0,9087 frente a 0,9323 en `bili_cc`).
- Los segmentos de patrocinio se definen por anotaciones colaborativas; el modelo hereda su ruido y su definición de "patrocinio".
- Licencia de pesos MIT, pero las etiquetas de entrenamiento provienen de bases de datos con licencia CC BY-NC-SA 4.0 (no comercial, share-alike, atribución); para uso comercial es necesario obtener permiso de los proyectos upstream.
- El texto de los subtítulos no se redistribuye; los derechos pertenecen a los uploaders originales.
- No es una herramienta de moderación ni de cumplimiento legal; no debe usarse para hacer afirmaciones sobre creadores individuales.
- Solo se distribuyen pesos ONNX; no hay `model.safetensors` de PyTorch, lo que impide cargarlo directamente con `transformers` + `torch`.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos (1,27 % en vídeos limpios) y de falsos negativos en patrocinios poco convencionales.
- El postprocesado (ventana deslizante, cosido, umbral 0,90, fusión de huecos y descarte de tramos cortos) es parte esencial del resultado; usarlo sin ese contrato degrada la precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wrinkle1146/BSB-Subtitle-Sponsor-Detector
- Código, entrenamiento y evaluación: https://github.com/wrinkle1146/BSB-Subtitle-Sponsor-Detector
- Dataset de etiquetas (sin texto de subtítulos): https://huggingface.co/datasets/wrinkle1146/BSB-Subtitle-Sponsor-Detector
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Informes de métricas: https://github.com/wrinkle1146/BSB-Subtitle-Sponsor-Detector/tree/main/docs
- Consumidor downstream (extensión de navegador): https://github.com/wrinkle1146/BilibiliSponsorBlock
