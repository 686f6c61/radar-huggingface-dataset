# wrinkle1146/BSB-Subtitle-Sponsor-Detector

## Resumen

BSB Subtitle Sponsor Detector es un modelo de clasificación de tokens (token-classification) obtenido mediante fine-tuning de `jhu-clsp/mmBERT-base`, un encoder bidireccional ModernBERT de 0,31 mil millones de parámetros. Lo desarrolla el usuario wrinkle1146 y su propósito es detectar segmentos patrocinados incrustados en subtítulos de vídeos de Bilibili, es decir, identificar qué partes de una transcripción corresponden a publicidad o menciones comerciales dentro del contenido.

El modelo se distribuye exclusivamente en formato ONNX y está empaquetado para inferencia en el navegador mediante `@huggingface/transformers` (transformers.js) con aceleración WebGPU. Incluye cuatro variantes de pesos (q4f16 híbrida, fp16, int8 dinámica y fp32 de referencia) y un contrato de postprocesado con ventana deslizante de 1024 tokens, solapamiento de 128 y umbral recomendado de 0,90. Su consumidor principal es una extensión de navegador (BilibiliSponsorBlock, Chromium MV3) que ejecuta la detección en el dispositivo.

Es relevante porque demuestra un caso práctico de modelo pequeño, cuantizado y desplegable íntegramente en el cliente, sin servidor, con latencias de decenas de milisegundos por ventana. La licencia de los pesos es MIT, pero las etiquetas de entrenamiento proceden de bases de datos con licencia CC BY-NC-SA 4.0, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT bidireccional (encoder transformer), fine-tuning para token-classification |
| Parametros totales | 0,31 mil millones (base mmBERT-base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de inferencia de 1024 tokens con solapamiento de 128 (contexto nativo del base no especificado en la informacion disponible) |
| Tipos de cuantizacion | q4f16 hibrida (embeddings 4-bit + backbone 8-bit + cabeza fp16), fp16, int8 dinamica, fp32 |
| Idiomas soportados | chino (zh) e ingles (en); entrenado sobre subtitulos en chino de Bilibili |
| Licencia | MIT (pesos); etiquetas de entrenamiento CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX unicamente (no incluye safetensors de PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-base`, un encoder ModernBERT bidireccional de 0,31 mil millones de parámetros, y se ajusta como clasificador de tokens con dos etiquetas: `non_sponsor` (0) y `sponsor` (1). La cabeza de clasificación produce una probabilidad por token que después se agrega por cue de subtítulo mediante un contrato de postprocesado definido en `postprocess.json`: concatenación de cues con salto de línea, ventanas deslizantes de 1024 tokens con solapamiento de 128, costura con política `bidirectional_max_margin`, promedio por cue, umbral de 0,90 (0,95 para minimizar falsos positivos en vídeos limpios) y fusión de huecos menores o iguales a 2 segundos descartando spans de menos de 5 segundos.

El entrenamiento se realizó sobre subtítulos en chino de Bilibili, combinando pistas oficiales y automáticas (`bili_cc`) con transcripciones generadas con `whisper-base`. Las etiquetas provienen de las bases de datos de segmentos de BilibiliSponsorBlock y SponsorBlock, de naturaleza colaborativa. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; al tratarse de una tarea de etiquetado de tokens, el ajuste es supervisado. El texto de los subtítulos no se redistribuye.

## Capacidades

- Detección de segmentos patrocinados en subtítulos: clasifica cada token como patrocinio o no patrocinio y agrega el resultado por cue de subtítulo.
- Procesamiento de transcripciones largas mediante ventana deslizante de 1024 tokens con solapamiento de 128 y costura bidireccional.
- Inferencia en navegador con WebGPU y también en WASM, gracias a los formatos ONNX y a la integración con transformers.js.
- Cuantización agresiva (q4f16 de ~232 MB) que permite ejecución en el cliente con latencias de decenas de milisegundos.
- Capacidad multilingüe limitada a chino e inglés, con entrenamiento efectivo centrado en chino.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio: es un encoder de clasificación de tokens.

## Casos de uso

- Extensión de navegador para saltar patrocinios: el modelo se integra en un offscreen worker de Chromium MV3 y detecta en el dispositivo los tramos publicitarios de un vídeo de Bilibili antes de reproducirlos, sin enviar subtítulos a un servidor.
- Filtrado previo de contenido en pipelines de moderación de vídeo: permite marcar automáticamente tramos comerciales para revisión humana, usando el umbral conservador de 0,95 para reducir falsos positivos.
- Generación de índices de capítulos: a partir de los spans detectados se pueden construir marcas de capítulo o descripciones con timestamps de los bloques patrocinados.
- Análisis de densidad publicitaria en catálogos de creadores: procesar lotes de subtítulos para medir la proporción de contenido patrocinado por vídeo o por canal, con la cautela de no emitir juicios sobre creadores individuales.
- Herramienta de accesibilidad: ocultar o resaltar visualmente los tramos comerciales en reproductores con subtítulos, mejorando la experiencia de usuarios que no desean publicidad.
- Investigación sobre detección de patrocinios en discurso: servir como línea base reproducible (métricas publicadas, dataset de etiquetas y pipeline de evaluación en el repositorio de código) para comparar enfoques de clasificación de tokens.
- Procesamiento por lotes en servidor con onnxruntime: aunque el modelo está pensado para el navegador, las variantes fp16 e int8 pueden ejecutarse en CPU o GPU para anotar grandes volúmenes de transcripciones.

## Benchmarks y rendimiento

Métricas de test publicadas por el autor sobre 1.363 vídeos con umbral 0,90:

| Metrica | Valor |
|---|---|
| Cue F1 | 0,9365 |
| Cue Precision | 0,9743 |
| Cue Recall | 0,9015 |
| Span F1 (IoU >= 0,50) | 0,8073 |
| Span F1 (IoU >= 0,50), bili_cc | 0,8607 |
| Span F1 (IoU >= 0,50), whisper | 0,6555 |
| Span F1 (IoU >= 0,75) | 0,7142 |
| Span F1 (IoU >= 0,75), bili_cc | 0,8019 |
| Boundary MAE | 2,882 s |
| Tasa de falsos positivos en vídeos limpios | 1,27 % (4/314); 0,96 % con umbral 0,95 |
| Latencia WebGPU en navegador (RTX 5070 Ti, q4f16) | 43,9 ms p50 / 45,9 ms p95 por ventana de 1024 tokens |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~232 MB con q4f16, ~368 MB con int8, ~616 MB con fp16 y ~1,23 GB con fp32 (tamaños de los ficheros ONNX indicados por el autor).
- GPU recomendadas: cualquier GPU con soporte WebGPU para la variante q4f16; el autor reporta latencias con una RTX 5070 Ti. Para servidor, GPU con onnxruntime (por ejemplo, A100, H100 o RTX 4090) para lotes grandes.
- Cabe en GPU de consumo: sí, todas las variantes caben holgadamente en GPUs de consumo modernas e incluso en iGPU con WebGPU; la variante int8 y fp16 pueden ejecutarse en CPU vía WASM.
- Opciones de despliegue: `@huggingface/transformers` (transformers.js) en navegador con WebGPU o WASM, y `onnxruntime` en servidor. No es compatible con `transformers` + `torch` `from_pretrained` porque el repositorio no incluye pesos PyTorch.
- Latencia y throughput: 43,9 ms p50 y 45,9 ms p95 por ventana de 1024 tokens en WebGPU con q4f16 sobre RTX 5070 Ti; no se dispone de cifras de throughput para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BSB Subtitle Sponsor Detector | 0,31 B | ventana de 1024 tokens | Clasificacion de tokens (patrocinio) | MIT en pesos; etiquetas CC BY-NC-SA 4.0 | ONNX en Hugging Face |
| jhu-clsp/mmBERT-base (base) | 0,31 B | no disponible | Encoder multilingue general | MIT | safetensors y otros en Hugging Face |
| ModernBERT-base | ~0,15 B | 8192 tokens | Encoder general | Apache 2.0 | safetensors en Hugging Face |

La comparación con alternativas específicas de detección de patrocinios no está disponible en la información proporcionada. El modelo base mmBERT-base y ModernBERT-base sirven como referencia de arquitectura y tamaño, pero no realizan la tarea de clasificación de patrocinios sin un ajuste adicional.

## Limitaciones y advertencias

- Entrenado sobre subtítulos en chino de Bilibili; la precisión cae notablemente con transcripciones de Whisper (Span F1@0,5 de 0,6555 frente a 0,8607 con `bili_cc`).
- Las etiquetas provienen de anotaciones colaborativas y el modelo hereda su ruido y su definición particular de "patrocinio".
- Riesgo de alucinación y de falsos positivos: la tasa en vídeos limpios es del 1,27 % con umbral 0,90; se recomienda el umbral 0,95 para reducirla al 0,96 %.
- Licencia de pesos MIT, pero las etiquetas de entrenamiento son CC BY-NC-SA 4.0 (no comercial, compartir igual, atribución); para uso comercial es necesario obtener permiso de los proyectos upstream.
- El texto de los subtítulos no se redistribuye y sigue siendo propiedad de sus respectivos autores.
- No es una herramienta de moderación ni de cumplimiento legal; no debe usarse para emitir afirmaciones sobre creadores individuales.
- Solo se distribuyen pesos ONNX; no es cargable con `transformers` + `torch` de forma directa.
- Idiomas limitados a chino e inglés, con rendimiento efectivo centrado en chino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wrinkle1146/BSB-Subtitle-Sponsor-Detector
- Repositorio de código, entrenamiento y evaluación: https://github.com/wrinkle1146/BSB-Subtitle-Sponsor-Detector
- Dataset de etiquetas (sin texto de subtítulos): https://huggingface.co/datasets/wrinkle1146/BSB-Subtitle-Sponsor-Detector
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Consumidor downstream (extensión): https://github.com/wrinkle1146/BilibiliSponsorBlock
- Informes de métricas (carpeta docs del repositorio): https://github.com/wrinkle1146/BSB-Subtitle-Sponsor-Detector/tree/main/docs
