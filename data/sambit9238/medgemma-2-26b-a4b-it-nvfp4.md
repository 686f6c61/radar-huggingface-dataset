# sambit9238/medgemma-2-26B-A4B-it-NVFP4

## Resumen

MedGemma 2 26B-A4B-it NVFP4 es una versión cuantizada en FP4 (W4A4) del modelo médico multimodal MedGemma 2 26B-A4B-it de Google, publicada por el usuario sambit9238. Se trata de un checkpoint derivado, no de un modelo original: aplica la receta de cuantización de NVIDIA ModelOpt sobre los 128 expertos enrutados de la arquitectura MoE, manteniendo en BF16 la atención, el MLP denso, el router, la torre de visión y el `lm_head`. El resultado reduce el tamaño del checkpoint de 51,6 GB a 18,8 GB y acelera la decodificación aproximadamente 1,96× en vLLM sobre hardware Blackwell.

El modelo resuelve un problema práctico: desplegar un modelo médico multimodal de gran tamaño en GPUs con memoria limitada (DGX Spark, RTX 50xx, B200/GB200) sin degradar de forma significativa la precisión clínica. La calibración se realizó exclusivamente con datos médicos, lo que lo diferencia de la receta genérica de NVIDIA. Según la model card, la precisión agregada en texto cae 0,9 puntos y en imagen cerrada sube 0,3 puntos respecto al BF16 original.

Es relevante ahora porque combina tres tendencias: modelos médicos especializados, arquitecturas MoE eficientes y formatos de cuantización de cuarta generación (NVFP4) soportados nativamente por vLLM en Blackwell. El checkpoint está pensado para inferencia en producción con vLLM, no para entrenamiento ni para fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gemma 4), visión + lenguaje |
| Parametros totales | 14.386.941.232 (~14,4 mil millones, según safetensors) |
| Parametros activos | 4 mil millones aproximados (denominación A4B del modelo base; no confirmado en la información disponible) |
| Longitud de contexto | Hasta 16.384 tokens en la configuración de ejemplo de vLLM (el máximo del modelo base no se especifica) |
| Tipos de cuantizacion | NVFP4 (E2M1, bloque 16, escalas FP8-E4M3, escala global FP32) en expertos; BF16 en atención, MLP denso, router, normas, embeddings, torre de visión y `lm_head`; caché KV en FP8 E4M3 |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (health-ai-developer-foundations) |
| Formato de pesos | Safetensors (transformers), cuantización ModelOpt para vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de tipo image-text-to-text con arquitectura Gemma 4. La variante 26B-A4B indica 26 mil millones de parámetros totales con 4 mil millones activos por token, distribuidos en 30 capas con 128 expertos enrutados por capa (11.520 lineales de expertos en total: 30 × 128 × 3 proyecciones gate/up/down). Incluye una torre de visión para procesamiento de imágenes y un `lm_head` compartido.

Esta versión concreta no se ha entrenado: es una cuantización post-entrenamiento (PTQ) del checkpoint google/medgemma-2-26B-A4B-it. Se usó NVIDIA Model Optimizer 0.48.0 con la receta `nvfp4_experts_only-kv_fp8_cast`, idéntica en estructura a la empleada por NVIDIA para Gemma-4-26B-A4B-NVFP4. Solo se cuantizan los expertos enrutados; el resto de componentes permanece bit-idéntico al original en BF16. La calibración empleó 512 muestras de chat médico (≤4096 tokens) procedentes de medical-o1-reasoning-SFT, MedQA-USMLE train, MedMCQA train, PubMedQA, ChatDoctor-HealthCareMagic y Medical Meadow WikiDoc, sin usar ítems de evaluación. La caché KV se castea a FP8 E4M3 con escala constante 1.0. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto médico y razonamiento clínico con cadena de pensamiento (el parser `gemma4` de vLLM procesa la salida de razonamiento).
- Comprensión de imágenes médicas: pipeline image-text-to-text, admite entradas `image_url` estilo OpenAI.
- Respuesta a preguntas de opción múltiple (MedQA, MedMCQA, MMLU médico).
- Respuesta a preguntas visuales abiertas y cerradas (SLAKE-EN, PathVQA, MedXpertQA MM).
- Razonamiento multi-paso con hasta 2.048 tokens nuevos en las evaluaciones publicadas.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Triaje clínico asistido: el modelo puede responder preguntas de opción múltiple sobre casos clínicos (MedQA-USMLE) con una precisión del 88,1 % en NVFP4, adecuado para sistemas de apoyo a la decisión que requieren baja latencia.
- Interpretación de imágenes médicas en entornos con GPU limitada: al ocupar 18,1 GiB de VRAM en vLLM, cabe en una DGX Spark o en una RTX 5090, permitiendo análisis de radiografías o histología en estaciones de trabajo locales.
- Segunda opinión automatizada en radiología y patología: con precisión de 84,2 % en SLAKE-EN yes/no y 66,7 % en PathVQA, útil como herramienta de pre-lectura que marca casos para revisión humana.
- Despliegue en producción con vLLM: throughput de 431 tok/s a 32 peticiones concurrentes y 73 minutos para 5.923 ítems de benchmark, adecuado para servicios de inferencia con múltiples usuarios.
- Procesamiento de literatura biomédica: la ventana de 16.384 tokens permite resumir artículos o extraer entidades de documentos largos, aunque la licencia restringe el uso a términos de Health AI Developer Foundations.
- Investigación en cuantización: sirve como referencia reproducible para estudiar el impacto de NVFP4 en modelos médicos, con métricas de fidelidad teacher-forced (95,0 % de acuerdo top-1 en texto) y tasas de flip de respuesta del 0,6 %.
- Evaluación comparativa de modelos médicos: el conjunto de benchmarks publicado (MedQA, MedMCQA, MMLU médico, SLAKE, PathVQA, MedXpertQA) permite integrarlo en pipelines de evaluación estandarizados.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando BF16 frente a NVFP4 sobre el mismo conjunto de ítems con decodificación greedy:

| Benchmark | n | BF16 | NVFP4 | Δ (pt) |
|---|---|---|---|---|
| MedQA-USMLE (4 opciones, test) | 1273 | 88,9 | 88,1 | −0,8 |
| MedMCQA (validación, 2.000 muestreados) | 2000 | 75,4 | 73,5 | −1,9 |
| MMLU médico (6 asignaturas, test) | 1089 | 90,2 | 91,2 | +1,0 |
| SLAKE-EN yes/no (test) | 355 | 83,7 | 84,2 | +0,6 |
| SLAKE-EN abierto (test), exacto / recall | 706 | 38,0 / 51,8 | 38,2 / 51,3 | +0,3 |
| PathVQA yes/no (test, 1.000 muestreados) | 1000 | 66,1 | 66,7 | +0,6 |
| MedXpertQA MM (test, 500 muestreados) | 500 | 44,8 | 44,4 | −0,4 |
| Todos texto (agregado) | 4362 | 83,0 | 82,2 | −0,9 |
| Todas imagen cerrada (agregado) | 1855 | 63,7 | 64,0 | +0,3 |

Métricas de fidelidad teacher-forced (500 ítems, 300 texto y 200 imagen): acuerdo top-1 con BF16 del 95,0 % en texto y 94,7 % en imagen; KL media por token de 0,036 y 0,030; tasa de flip de letra de respuesta del 0,0 % en texto y 1,5 % en imagen. El ruido de decodificación entre ejecuciones BF16 contra sí mismo es del 5,0 % de respuestas cambiadas en MedQA, por lo que algo más de la mitad de los flips observados son ruido, no cuantización.

## Requisitos de hardware

- VRAM estimada: 18,1 GiB de pesos en memoria GPU con vLLM (frente a ~48 GiB en BF16).
- GPU recomendadas: NVIDIA Blackwell con soporte NVFP4 nativo (B200, GB200, RTX 50xx, GB10/DGX Spark). Imprescindible una GPU con capacidad NVFP4.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) y previsiblemente en RTX 5080 (16 GB) con contexto reducido; en DGX Spark (GB10) está probado con `--max-model-len 16384`.
- Opciones de despliegue: vLLM (`vllm/vllm-openai:nightly`, CUDA 13, aarch64 probado); selecciona automáticamente los kernels `FLASHINFER_CUTLASS` NVFP4 MoE y caché KV FP8. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 431 tok/s en decodificación a 32 peticiones concurrentes (1,96× frente a BF16); 73 minutos para el benchmark completo de 5.923 ítems (1,6× más rápido que BF16).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sambit9238/medgemma-2-26B-A4B-it-NVFP4 | ~14,4 mil millones (A4B) | hasta 16.384 en vLLM | NVFP4 expertos + FP8 KV | Health AI Developer Foundations | Hugging Face |
| google/medgemma-2-26B-A4B-it (BF16) | ~14,4 mil millones (A4B) | no disponible | BF16 | Health AI Developer Foundations | Hugging Face |
| nvidia/Gemma-4-26B-A4B-NVFP4 | ~14,4 mil millones (A4B) | no disponible | NVFP4 expertos + FP8 KV | según modelo base Gemma | Hugging Face |

El modelo de NVIDIA comparte receta de cuantización pero está calibrado con datos genéricos, no médicos. El BF16 original sirve como referencia de precisión pero requiere ~48 GiB de VRAM. No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada para contrastar rendimiento.

## Limitaciones y advertencias

- Licencia Health AI Developer Foundations: restringe el uso comercial y exige aceptar los términos de Google; no es una licencia open source permisiva.
- Modelo derivado sin entrenamiento propio: hereda los sesgos y limitaciones del modelo base, sobre los que no se aporta información.
- Riesgo de alucinación clínica: aunque obtiene buenas cifras en benchmarks, no es un dispositivo médico y no debe usarse para diagnóstico sin supervisión profesional.
- Precisión degradada en MedMCQA (−1,9 puntos) y MedQA (−0,8 puntos) respecto a BF16; la caída agregada en texto es de 0,9 puntos.
- Idiomas soportados no documentados; el rendimiento fuera del inglés no está evaluado.
- Requiere hardware Blackwell con soporte NVFP4; no funciona en GPUs Ampere o Ada sin conversión previa.
- Solo se cuantizan los expertos; el resto del modelo permanece en BF16, por lo que el ahorro de memoria es parcial.
- La decodificación con cadena de pensamiento no es bit-determinista en vLLM; el ruido entre ejecuciones es del 5 % en MedQA.
- No hay información sobre tool calling, agentes o capacidades multilingües verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/sambit9238/medgemma-2-26B-A4B-it-NVFP4
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Receta de referencia de NVIDIA: https://huggingface.co/nvidia/Gemma-4-26B-A4B-NVFP4
- Licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
