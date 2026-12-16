# wrinkle1146/BSB-Subtitle-Sponsor-Detector

## Resumen

BSB-Subtitle-Sponsor-Detector es un modelo de clasificación de tokens (token classification) para la detección de segmentos patrocinados embebidos en subtítulos de vídeos de Bilibili. Lo desarrolla el usuario wrinkle1146 como fine-tuning de `jhu-clsp/mmBERT-small`, un encoder bidireccional ModernBERT de 0,14B parámetros, y se distribuye exclusivamente en formato ONNX para inferencia en navegador mediante `@huggingface/transformers` (transformers.js) sobre WebGPU y WASM.

El modelo etiqueta cada token de un subtítulo concatenado como `non_sponsor` o `sponsor`, y el repositorio incluye un contrato de postprocesado (`postprocess.json`) con ventana deslizante de 1024 tokens, solapamiento de 128 y umbral recomendado de 0,90 para convertir las probabilidades por token en segmentos temporales. Su relevancia práctica radica en que permite ejecutar detección de patrocinios completamente en el dispositivo del usuario (extensión de navegador MV3), sin enviar subtítulos a servidores externos.

El modelo está pensado para el ecosistema chino de Bilibili (idiomas zh y en) y reporta métricas de cue F1 de 0,9328 y span F1 (IoU ≥ 0,50) de 0,8239 sobre 1.363 vídeos de test. La licencia de los pesos es MIT, pero las etiquetas de entrenamiento provienen de bases de datos de SponsorBlock con licencia CC BY-NC-SA 4.0, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT bidireccional (encoder transformer), `model_type: modernbert` |
| Parametros totales | 0,14B (heredados de `jhu-clsp/mmBERT-small`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; ventana de inferencia recomendada de 1024 tokens con solapamiento de 128 |
| Tipos de cuantizacion | q4f16 (híbrida: embeddings 4-bit `GatherBlockQuantized`, backbone 8-bit `MatMulNBits`, cabeza fp16), fp16, int8 dinámica, fp32 |
| Idiomas soportados | zh, en |
| Licencia | MIT (pesos); etiquetas de entrenamiento CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX únicamente (`model_q4f16.onnx`, `model_fp16.onnx`, `model_int8.onnx`, `model.onnx` + `.onnx_data`); sin `model.safetensors` de PyTorch |
| Tarea | Token classification (`id2label`: 0 = non_sponsor, 1 = sponsor) |
| Dimension oculta | 384 (`hidden_size`) |
| Tamano del repo | 3,6 GB |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder ModernBERT bidireccional de 0,14B parámetros y dimensión oculta 384, adaptado con una cabeza de clasificación de tokens de dos clases. Al ser un encoder bidireccional, el modelo ve el contexto completo de la ventana al estimar la probabilidad de patrocinio de cada token, lo que aprovecha la estructura de los subtítulos concatenados con `"\n"`.

El fine-tuning se realizó sobre subtítulos en chino de Bilibili: pistas oficiales/AI (`bili_cc`) y transcripciones generadas con `whisper-base`. Las etiquetas provienen de las bases de datos de segmentos de BilibiliSponsorBlock / SponsorBlock, que son anotaciones colaborativas. El texto de los subtítulos no se redistribuye ni en el repositorio ni en el dataset compañero. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a un encoder de clasificación).

La innovación técnica destacable está en el empaquetado para el navegador: cuatro variantes ONNX optimizadas para WebGPU y WASM, con una variante híbrida q4f16 de unos 103 MB que combina embeddings cuantizados a 4 bits, backbone en 8 bits y cabeza en fp16. El repositorio incluye además `postprocess.json`, que define el contrato de ventana deslizante (`window_size=1024`, `window_overlap=128`, `stitch_policy=bidirectional_max_margin`, `recommended_threshold=0.90`) para coser las predicciones por token entre ventanas.

## Capacidades

- Clasificación de tokens binaria (`non_sponsor` / `sponsor`) sobre subtítulos concatenados con saltos de línea.
- Detección de segmentos patrocinados embebidos en vídeos de Bilibili a partir de texto de subtítulos.
- Inferencia en navegador mediante `@huggingface/transformers` (transformers.js) sobre WebGPU y WASM, y también mediante `onnxruntime`.
- Soporte de cuantización híbrida (q4f16), fp16, int8 dinámica y fp32 con contratos de postprocesado incluidos.
- Capacidades multilingües limitadas a chino e inglés (entrenado principalmente en chino).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento (es un encoder de clasificación, no un modelo generativo).

## Casos de uso

- Detección de patrocinios en extensiones de navegador: el modelo se integra en un offscreen worker de Chromium MV3 (como en `wrinkle1146/BilibiliSponsorBlock`) para marcar segmentos patrocinados en vídeos de Bilibili sin enviar subtítulos a servidores externos, gracias a la variante q4f16 de ~103 MB y a la inferencia WebGPU de ~25 ms p50.
- Filtrado y resumen de contenido para usuarios: una aplicación puede usar los segmentos detectados para saltar automáticamente los patrocinios o generar un resumen de las partes no patrocinadas de un vídeo largo, usando la ventana de 1024 tokens con solapamiento para vídeos de duración arbitraria.
- Moderación y curación de catálogos de vídeos: plataformas o agregadores pueden procesar lotes de subtítulos de Bilibili para etiquetar automáticamente contenido patrocinado y priorizar o filtrar vídeos según reglas de negocio, con un umbral ajustable (0,90 por defecto, 0,95 para precisión conservadora).
- Investigación sobre publicidad encubierta: el dataset de etiquetas (sin texto de subtítulos) y el pipeline de evaluación permiten reproducir y comparar métodos de detección de patrocinios en contenido audiovisual en chino.
- Análisis de transcripciones de Whisper: el modelo puede aplicarse a transcripciones generadas por `whisper-base`, aunque con menor precisión (span F1@0,5 de 0,6712 frente a 0,8782 en `bili_cc`), por lo que es adecuado para escenarios donde no hay subtítulos oficiales.
- Despliegue en dispositivos con recursos limitados: la variante int8 dinámica (~171 MB) permite inferencia WASM multihilo (~848 ms p50 para secuencia de 1024 tokens) en equipos sin GPU dedicada, útil para aplicaciones de escritorio o extensiones que no pueden asumir WebGPU.
- Integración en pipelines de análisis de vídeo offline: mediante `onnxruntime` en servidor se pueden procesar lotes de subtítulos y aplicar el contrato de postprocesado (`window_size=1024`, `overlap=128`, `stitch_policy=bidirectional_max_margin`) para obtener segmentos temporales con fusión de huecos ≤ 2 s y descarte de spans < 5 s.

## Benchmarks y rendimiento

Métricas de test publicadas por el autor sobre 1.363 vídeos con umbral 0,90:

| Metrica | Valor | Notas |
|---|---|---|
| Cue F1 | 0,9328 | Precision 0,9759, Recall 0,8933 |
| Span F1 (IoU ≥ 0,50) | 0,8239 | `bili_cc` 0,8782, `whisper` 0,6712 |
| Span F1 (IoU ≥ 0,75) | 0,7292 | `bili_cc` 0,8170 |
| Boundary MAE | 2,755 s | `bili_cc` 2,144 s |
| Tasa de falsos positivos en vídeos limpios | 0,64 % | 2 / 314 en umbrales 0,80–0,95 |
| Latencia WebGPU en navegador (RTX 4070 Ti, q4f16, seq=1024) | 24,8 ms p50 / 34,9 ms p95 | mean \|Δp\| = 0,00075 |
| Latencia WASM 4 hilos (int8, longitud dinámica) | 848,3 ms p50 / 1.189,5 ms p95 | mean \|Δp\| = 0,00055 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; las métricas anteriores son específicas de la tarea de detección de patrocinios.

## Requisitos de hardware

- VRAM estimada para inferencia: no se reporta VRAM en el model card; por tamaño de fichero, la variante q4f16 ocupa ~103 MB, fp16 ~282 MB, int8 ~171 MB y fp32 ~563 MB en disco, lo que da una idea del presupuesto de memoria en ejecución.
- GPU recomendadas: el autor reporta latencias en navegador con una RTX 4070 Ti (WebGPU, q4f16, secuencia de 1024 tokens: 24,8 ms p50). No se proporcionan datos para A100, H100 ni otras GPU de datacenter.
- Cabe en GPU de consumo: sí; la variante q4f16 (~103 MB) es apta para GPU de consumo con WebGPU, y la variante int8 funciona en WASM multihilo sin GPU dedicada.
- Opciones de despliegue: `@huggingface/transformers` (transformers.js) en navegador con WebGPU o WASM; `onnxruntime` en servidor o escritorio. No es cargable con `transformers` + `torch` `from_pretrained` porque el repositorio no incluye `model.safetensors`.
- Latencia y throughput estimados: WebGPU q4f16 ~24,8 ms p50 / 34,9 ms p95 por ventana de 1024 tokens en RTX 4070 Ti; WASM int8 4 hilos ~848,3 ms p50 / 1.189,5 ms p95. No se reporta throughput agregado (tokens/s) ni latencias en otras GPU.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos alternativos de detección de patrocinios en subtítulos en la información proporcionada. Como referencia estructural, el modelo se basa en `jhu-clsp/mmBERT-small` (encoder ModernBERT de 0,14B, licencia MIT), pero no se han encontrado en la información disponible modelos comparables de la misma tarea con métricas publicadas para establecer una tabla comparativa.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BSB-Subtitle-Sponsor-Detector | 0,14B | Ventana de 1024 tokens (recomendada) | Token classification (sponsor) | MIT (pesos) / CC BY-NC-SA 4.0 (etiquetas) | Hugging Face, ONNX |
| `jhu-clsp/mmBERT-small` (base) | 0,14B | No disponible | Encoder generalista | MIT | Hugging Face |
| Alternativas de detección de patrocinios | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado sobre subtítulos en chino de Bilibili (`bili_cc` y transcripciones `whisper-base`); la precisión cae en transcripciones Whisper (span F1@0,5 de 0,6712 frente a 0,8782 en `bili_cc`).
- Los segmentos de patrocinio se definen a partir de anotaciones colaborativas de SponsorBlock, por lo que el modelo hereda su ruido y su definición de "sponsor".
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos; la tasa de falsos positivos en vídeos limpios es del 0,64 % (2/314) en umbrales 0,80–0,95.
- Restricciones de licencia: los pesos son MIT, pero las etiquetas de entrenamiento provienen de bases de datos con licencia CC BY-NC-SA 4.0 (no comercial, share-alike, atribución obligatoria). Para uso comercial es necesario obtener permiso de los proyectos upstream.
- El texto de los subtítulos no se redistribuye y pertenece a sus respectivos uploaders; el dataset compañero solo contiene etiquetas.
- No es una herramienta de moderación ni de cumplimiento legal; no debe usarse para hacer afirmaciones sobre creadores individuales.
- Solo se distribuyen pesos ONNX; no hay `model.safetensors` de PyTorch, por lo que no se puede cargar con `transformers` + `torch` `from_pretrained`.
- El modelo está orientado a Bilibili y a los idiomas zh/en; no se ha validado en otras plataformas ni idiomas.
- La longitud de contexto máxima del encoder no se especifica en la información disponible; el uso recomendado es ventana deslizante de 1024 tokens con solapamiento de 128.

## Enlaces

- Hugging Face: https://huggingface.co/wrinkle1146/BSB-Subtitle-Sponsor-Detector
- Repositorio de código, entrenamiento y evaluación: https://github.com/wrinkle1146/BSB-Subtitle-Sponsor-Detector
- Dataset de etiquetas (sin texto de subtítulos): https://huggingface.co/datasets/wrinkle1146/BSB-Subtitle-Sponsor-Detector
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Consumidor downstream (extensión BilibiliSponsorBlock): https://github.com/wrinkle1146/BilibiliSponsorBlock
- Informes de métricas: https://github.com/wrinkle1146/BSB-Subtitle-Sponsor-Detector/tree/main/docs
