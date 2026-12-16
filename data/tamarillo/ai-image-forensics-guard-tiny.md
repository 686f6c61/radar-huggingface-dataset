# Tamarillo/ai-image-forensics-guard-tiny

## Resumen

Tamarillo/ai-image-forensics-guard-tiny (v3) es un clasificador de imágenes de 21,8 millones de parámetros diseñado para detectar imágenes generadas por IA (deepfakes e imágenes sintéticas de difusión). Desarrollado por Tamarillo, se basa en el backbone WinKawaks/vit-small-patch16-224 (ViT-S/16) con embeddings posicionales interpolados bicubicamente para entradas de 384×384, y se entrena mediante destilación de conocimiento (Feature-KD + Logit-KD) desde un modelo profesor de 316,3 millones de parámetros basado en SigLIP2-Large-384.

Su valor está en el despliegue en el borde y en el navegador: pesa solo 43,9 MB en FP16 ONNX, funciona de forma nativa en Transformers.js vía WebAssembly sin código remoto, y ofrece el mejor EER entre los baselines probados de menos de 25M de parámetros en evaluación externa OOD de 4 suites (24,53 % EER, 0,811 AUC). Es relevante para moderation pipelines, verificación de contenido y detección de deepfakes donde la latencia y el tamaño importan más que la precisión máxima.

Para mayor precisión en servidor, la familia ofrece variantes small (92,9M, 18,69 % 4Z EER) y base (316,3M, 18,19 % 4Z EER, primer puesto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViTForImageClassification (ViT-S/16, patch16, 384×384) |
| Parametros totales | 21.812.354 (21,8M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificador de imágenes; entrada 384×384 RGB) |
| Tipos de cuantizacion | FP16 (ONNX, 43,9 MB), FP32 (ONNX, 87,5 MB), safetensors |
| Idiomas soportados | No disponible (modelo de clasificación de imágenes, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y FP16) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer pequeño (ViT-S/16) adaptado para entradas de 384×384 mediante interpolación bicubica nativa de los embeddings posicionales, con dos clases de salida: 0 (artificial) y 1 (humana). No requiere `trust_remote_code`, lo que simplifica su integración en entornos de producción y navegador.

El entrenamiento emplea warm-start sobre el backbone preentrenado y destilación de conocimiento en dos frentes: KD de características penúltimas en 1024 dimensiones y KD de logits, desde un profesor de 316,3M de parámetros (SigLIP2-Large-384 con método Effort-SVD). El corpus de entrenamiento consta de 80.000 imágenes cubriendo 86 generadores, procedente de los datasets abiertos `Tamarillo/ai-image-forensics-bfree-2026` y `Tamarillo/dit-image-forensics-2026`.

## Capacidades

- Clasificación binaria de imágenes: artificial (generada por IA) frente a humana (real).
- Detección de imágenes sintéticas de generadores de difusión frontier (2025–2026) en escenarios zero-shot OOD.
- Robustez parcial a compresión social: evaluado sobre imágenes reescaladas a 512px con JPEG Q45 y WebP Q55.
- Despliegue en navegador vía WebAssembly con Transformers.js (`@huggingface/transformers`), con paridad de salida verificada al 100 % en 64 muestras para el ONNX FP16.
- Inferencia en CPU: 88,4 ms con 4 hilos (ONNX FP32).
- No soporta tool calling, agentes, ni capacidades multimodales de texto: es exclusivamente un clasificador de imágenes.

## Casos de uso

- Moderación de contenido en plataformas web: integración directa en el navegador con Transformers.js para prefiltrar imágenes subidas por usuarios antes de enviarlas al backend, sin coste de servidor.
- Verificación de imágenes en extensiones de navegador: el tamaño de 43,9 MB FP16 permite análisis local de imágenes vistas en redes sociales sin enviar datos a terceros, útil para privacidad.
- Filtrado en pipelines de ingesta de datos: depuración de datasets de entrenamiento eliminando imágenes sintéticas antes de entrenar otros modelos.
- Detección de deepfakes en formularios y KYC ligero: primera barrera de screening en flujos de verificación de identidad, aunque no como única evidencia.
- Análisis forense en dispositivos de borde (edge): despliegue en hardware con recursos limitados gracias a los 88,4 ms de inferencia en CPU de 4 hilos.
- Clasificación masiva de archivos históricos: su bajo consumo permite barrer grandes colecciones de imágenes en CPU sin GPUs dedicadas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). EER: menor es mejor.

| Benchmark | Metrica | Valor |
|---|---|---|
| 4-Suite External OOD [4Z] | EER medio | 24,53 % |
| 4-Suite External OOD [4Z] | ROC-AUC medio | 0,81124 |
| OOD OpenFake Core (n=2.000) | EER | 33,10 % |
| OOD OpenFake Reddit (n=1.600) | EER | 29,81 % |
| OOD Synthbuster (n=1.200) | EER | 9,50 % (AUC 0,959) |
| OOD Social-Recompressed (n=1.700) | EER | 25,71 % |
| Held-Out CommFor-Eval (86+ generadores, n=2.000) | EER | 26,70 % |
| Shuttle-3 2026 | EER | 0,38 % (AUC 0,9999) |

Comparativa declarada frente a modelos de tamaño similar o superior (4Z EER):

| Modelo | Parametros | 4Z EER |
|---|---|---|
| Tamarillo/ai-image-forensics-guard-tiny v3 | 21,8M | 24,53 % |
| CommFor/vit-small-patch16-224 | 22M (224px) | 29,78 % |
| Organika/sdxl-detector | 87M | 36,64 % |
| umm-maybe/AI-image-detector | 86M | 37,76 % |
| Tamarillo/ai-image-forensics-guard-small v3 | 92,9M | 18,69 % |
| Tamarillo/ai-image-forensics-guard-base v3 | 316,3M | 18,19 % |

Tasas de falsos positivos en fotos reales a umbral 0,50: OpenFake Core 6,6 %, OpenFake Reddit 8,1 %, Synthbuster 0,5 %, Social-Recompressed 24,7 %.

## Requisitos de hardware

- VRAM estimada: no aplicable para despliegue típico; el modelo funciona en CPU. En GPU, 43,9 MB (FP16) caben sobradamente en cualquier GPU moderna.
- Consumer GPUs: cualquier GPU con soporte ONNX Runtime o transformers basta (incluso integradas); el modelo está pensado para CPU y navegador WASM.
- CPU: 88,4 ms por imagen con 4 hilos (ONNX FP32); el FP16 en WASM es la vía recomendada para navegador.
- Despliegue: Transformers.js (`@huggingface/transformers`) en navegador, ONNX Runtime (Node, Python, móvil), biblioteca `transformers` de Hugging Face en Python. No se menciona soporte para vLLM, TGI ni Ollama (no aplicable, no es un LLM).
- SDK y scripts: repositorio `duoi-bt/tamarillo-guardrails` en GitHub.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | 4Z EER | Licencia | Formatos |
|---|---|---|---|---|---|
| Tamarillo/ai-image-forensics-guard-tiny v3 | 21,8M | 384×384 | 24,53 % | Apache-2.0 | safetensors, ONNX FP16/FP32 |
| CommFor/vit-small-patch16-224 | 22M | 224×224 | 29,78 % | no disponible | no disponible |
| Organika/sdxl-detector | 87M | no disponible | 36,64 % | no disponible | no disponible |
| Tamarillo/ai-image-forensics-guard-small v3 | 92,9M | 224×224 | 18,69 % | Apache-2.0 (familia) | no disponible |

Entre los baselines probados de menos de 25M de parámetros, tiny v3 ofrece el mejor EER OOD, y supera a detectores 4 veces mayores como sdxl-detector. Si se necesita mayor precisión en servidor, la variante small (92,9M) reduce el EER a 18,69 %.

## Limitaciones y advertencias

- EER medio del 24,53 % en OOD: en escenarios adversarios reales, roughly una de cada cuatro imágenes se clasifica erróneamente al umbral de igual error; no apto como única fuente de verdad en decisiones críticas.
- FPR elevado en imágenes sociales recomprimidas (24,7 % a umbral 0,50): las fotos reales comprimidas con JPEG/WebP agresivo generan muchos falsos positivos; se recomienda subir el umbral de decisión para alertado de baja FPR.
- Rendimiento desigual por generador: excelente en Synthbuster (9,50 %) y Shuttle-3 (0,38 %), pero débil en OpenFake Core (33,10 %).
- Ligera regresión frente a v2.1 en OpenFake Core limpio (31,40 % → 33,10 %) y en AUC de CommFor-Eval (0,829 → 0,811).
- Métricas declaradas por el autor y no verificadas de forma independiente (campo `verified: false`).
- Los generadores futuros no vistos en el corpus de 86 generadores pueden degradar el rendimiento; la detección de imágenes sintéticas es una carrera constante.
- Sin limitaciones de licencia: Apache-2.0 permite uso comercial, modificación y distribución.

## Enlaces

- Model card: https://huggingface.co/Tamarillo/ai-image-forensics-guard-tiny
- Modelo profesor (base): https://huggingface.co/Tamarillo/ai-image-forensics-guard-base
- Variante small: https://huggingface.co/Tamarillo/ai-image-forensics-guard-small
- Backbone: https://huggingface.co/WinKawaks/vit-small-patch16-224
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/ai-image-forensics-bfree-2026
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/dit-image-forensics-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/ai-image-forensics-guard-demo
- Suite forense multimodal: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK y scripts: https://github.com/duoi-bt/tamarillo-guardrails
