# qwegnai/Qwen4-35B-A3B-QAT-QWP_4

## Resumen

Qwen4-35B-A3B-QAT-QWP_4 es un pack de cuantización con entrenamiento consciente de cuantización (QAT, Quantization-Aware Training) publicado por el usuario qwegnai sobre el modelo base Qwen/Qwen4-35B-A3B. Se distribuye en el formato propietario QWP1 del runtime Qwegn, pensado para inferencia local en Apple Silicon (M1 a M5) sin dependencias de Python ni C en tiempo de ejecución. El modelo base es un transformer híbrido de tipo MoE con 40 capas que combina 30 capas Gated DeltaNet con gating sigmoide de salida y 10 capas QSA con Key-Pool comprimido, 256 expertos enrutados con 8+1 activos, Hyper-Connections de 4 ramas, MTP nativo de 1 token y un ViT propio de Qwen4.

El interés de esta ficha está en el proceso de cuantización: no es un PTQ convencional, sino un ajuste QAT de 90 pasos con LoRA (rango 16, alpha 32) sobre memoria unificada de Apple Silicon, con destilación self-KL contra logits BF16 del profesor y una receta de pérdidas que combina cross-entropy, stop_guard y direct_anchor. El resultado se empaqueta en HQ4_G64 para el backbone y VQ2_G32 para la tabla PLE, con un total de 31,25 GiB.

La relevancia práctica es doble: por un lado, demuestra que es viable afinar la cuantización de un MoE de 35B en hardware de consumo Apple con pico de 41,90 GiB de UMA y 52,6 minutos de entrenamiento; por otro, el autor reporta mejoras medibles frente a la versión PTQ en razonamiento, latencia y tasa de decodificación especulativa. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas (30 Gated DeltaNet con gating sigmoide + 10 QSA con Key-Pool comprimido), Hyper-Connections de 4 ramas (hc_lowrank=256), MTP nativo de 1 token, ViT Qwen4 |
| Parámetros totales | 35B (según denominación del modelo base; no se detalla desglose exacto) |
| Parámetros activos | 3B (8+1 expertos activos de 256 enrutados) |
| Longitud de contexto | 1M tokens máximo; selección coarse e-means-4096 por encima de 262.144 tokens |
| Tipos de cuantización | HQ4_G64 (4 bits, grupo 64) en backbone; VQ2_G32 para tabla PLE; KV cache q4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 (model.qwp, 20,35 GiB) + tabla QNGRAM v3 VQ2_G32 (10,90 GiB); total 31,25 GiB |

## Arquitectura y entrenamiento

El backbone es un MoE híbrido de 40 capas que alterna 30 capas Gated DeltaNet (atención lineal con compuerta sigmoide de salida) y 10 capas QSA con Key-Pool comprimido, lo que reduce el coste de atención en contextos largos. Incorpora 256 expertos enrutados con 8+1 activos por token, Hyper-Connections de 4 ramas con rango bajo 256, predicción multi-token nativa de 1 paso y una tabla PLE (probablemente Product Lookup Embedding o similar) en la capa 2 con 160.003.584 filas de 128 dimensiones. El modelo base incluye un ViT de Qwen4 para entrada image-text-to-text.

El proceso QAT se ejecutó con Qwegn-Gym en 90 pasos sobre memoria unificada Apple (pico 41,90 GiB, 52,6 minutos). Se entrenaron 43.292.672 parámetros con LoRA rango 16 y alpha 32, cubriendo atención, MLP, experto compartido, Hyper-Connections, PLE y 4 capas coda. La cuantización fake de HQ4_G64 se aplicó con 12 pasos de warmup y exclusión del router. La pérdida combina forward_kl de autodestilación contra los top-64 logits BF16 cacheados del profesor (2.286 filas y 1.419.118 tokens supervisados), cross-entropy con peso 0,12, stop_guard con peso 0,5 y direct_anchor con peso 1,0. El resultado se empaquetó en 1.335 tensores: 583 planos cuantizados (incluidos 82 stacks 3D expert_hq4) y 752 tensores en BF16 para normas, embeddings, routers y visión.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo thinking nativo (etiquetas think) y modo directo.
- Razonamiento matemático y resolución de problemas tipo olimpiada.
- Generación de código en Python y otros lenguajes, evaluado con HumanEval y MBPP.
- Visión image-text-to-text mediante el ViT Qwen4, con opción de descarga selectiva (--no-load-vision).
- Contexto largo de hasta 1M tokens con QSA comprimido y selección coarse por encima de 262.144 tokens.
- Decodificación especulativa con MTP de 1 token, con tasas medidas de 426,7 tok/s en modo predecible y 181,8 tok/s en modo novedoso.
- Servidor HTTP local compatible con APIs OpenAI, Anthropic y Ollama (chat, responses, messages), con conformidad 89/89 en pruebas del autor.
- Streaming de n-gramas (--stream-ngrams) para reducir residencia de memoria.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de razonamiento local en Mac: el modelo puede ejecutarse íntegramente en un Mac con 48 GB o más de memoria unificada, gestionando cadenas de pensamiento con etiquetas think y respondiendo en modo directo cuando no se requiere razonamiento explícito. El autor reporta 100% de acierto en pruebas pareadas A/B de razonamiento.
- Análisis de documentos largos: con 1M de contexto y QSA comprimido, es adecuado para resumir o extraer información de contratos, informes o bases de código extensas sin truncar.
- Generación de código en pipelines locales: las evaluaciones EvalPlus (90,2% en HumanEval, 87,8% en MBPP) y la integración con servidor compatible OpenAI permiten usarlo como backend de asistentes de código o revisores automáticos en CI/CD.
- Procesamiento de imágenes con texto: el ViT permite describir capturas, extraer texto de imágenes o responder preguntas sobre diagramas, con la opción de descargar el módulo de visión si no se necesita.
- Despliegue de servidor de inferencia local: `qwg serve` expone endpoints compatibles con OpenAI, Anthropic y Ollama, lo que facilita sustituir APIs en prototipos o entornos con requisitos de privacidad.
- Investigación en cuantización: el pack sirve como referencia reproducible de QAT sobre MoE en Apple Silicon, con métricas de fidelidad (cosine 0,9961, SQNR 21,05 dB) y receta de entrenamiento documentada.
- Evaluación comparativa de modelos: al incluir métricas pareadas frente a la versión PTQ, es útil para estudiar el impacto del QAT en latencia, tasa de acierto y longitud de pensamiento.

## Benchmarks y rendimiento

Datos medidos por el autor en Apple M5 Max, 128 GB UMA, Qwegn v0.48.2, `--kv-mode q4 --temperature 0`:

| Benchmark / métrica | PTQ (no QAT) | QAT | Delta |
|---|---|---|---|
| Precisión de razonamiento pareada A/B (24 × 2 rondas) | 88,89% | 100,00% | +11,11 pp |
| Tokens de pensamiento medios | 351,3 | 193,5 | -44,92% |
| Tiempo de razonamiento pareado | 91,80 s | 72,79 s | 1,26× más rápido |
| Paridad en modo directo | 83,33% (7,16 s) | 83,33% (6,05 s) | -15,5% de tiempo |
| Decodificación especulativa predecible | 419,7 tok/s (7,25 tok/step) | 426,7 tok/s (7,38) | +1,7% |
| Decodificación especulativa novedosa | 152,5 tok/s | 181,8 tok/s | +19,2% |
| Decodificación concurrente 4 streams | 257,5 tok/s | 263,6 tok/s | +2,4% |
| llmprobe-hard50 (MMLU-Pro, Olympiad, Live, Juliet) | 37/50 (74,0%, 762,7 s) | 42/50 (84,0%, 414,5 s) | +10,0 pp, 1,84× más rápido |
| OlympiadBench (subconjunto hard50) | 3/10 (30,0%) | 6/10 (60,0%) | 2,00× |
| llmprobe-code100 (HumanEval + MBPP) | 71/100 | 74/100 | +3,0 pp |
| EvalPlus HumanEval (n=164, sin thinking) | 147/164 (89,6%, 297,0 s) | 148/164 (90,2%, 193,5 s) | +0,6 pp, 1,53× más rápido |
| EvalPlus MBPP (n=378, sin thinking) | 332/378 (87,8%, 757,2 s) | 332/378 (87,8%, 610,8 s) | 1,24× más rápido |
| Conformidad de API (chat, responses, messages) | 89/89 (100%) | 89/89 (100%) | Idéntica |

Métricas de fidelidad frente al BF16 original:

| Métrica | BF16 original | PTQ HQ4_G64 | QAT HQ4_G64 |
|---|---|---|---|
| KL vs original (eval 24 filas) | 0,0000 | 0,0658 | 0,0950 (0,0774 en paso 90) |
| NLL de calibración | 0,9805 | 0,9816 | 0,8316 |
| Perplejidad de calibración | 2,666 | 2,669 | 2,297 (-13,9% vs PTQ) |
| Cosine sim / SQNR de pesos | 1,0000 | — | 0,9961 / 21,05 dB |

## Requisitos de hardware

- VRAM/UMA estimada: 31,25 GiB para el modelo completo (20,35 GiB backbone + 10,90 GiB PLE); 20,48 GiB de admisión UMA con plan qwg.
- Memoria recomendada: 48 GB o más de memoria unificada para residencia completa con caché KV q4; 32 GB o más con `--stream-ngrams --no-load-vision`.
- GPU compatibles: Apple Silicon M1 a M5; M5 (Apple10) habilita prefill con tensores cooperativos Metal 4 NAX; M1 a M4 usan kernels simdgroup-matrix de Metal 3.2.
- GPU NVIDIA: no disponible; el runtime Qwegn está orientado a Apple Silicon.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada suficiente; no se documenta soporte para GPUs discretas de consumo.
- Opciones de despliegue: Qwegn v0.48.2 o superior (`qwg run`, `qwg serve`); no se documenta soporte para vLLM, llama.cpp, Ollama nativo ni TGI (aunque el servidor emula APIs compatibles con Ollama).
- Latencia y throughput: 426,7 tok/s en decodificación especulativa predecible, 181,8 tok/s en novedosa y 263,6 tok/s con 4 streams concurrentes en M5 Max con 128 GB.
- Sistema operativo: macOS 26.2 o superior recomendado.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-QAT-QWP_4 (este) | 35B | 3B | 1M | Apache 2.0 | QWP1 (Apple Silicon) | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B | 3B | 1M | Apache 2.0 | safetensors | Hugging Face |
| Qwen4-35B-A3B-QWP_4 (PTQ del mismo autor) | 35B | 3B | 1M | Apache 2.0 | QWP1 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de otros fabricantes en la información proporcionada. La comparación más directa es contra el modelo base BF16 y contra la variante PTQ del mismo autor, con los resultados de la tabla de benchmarks.

## Limitaciones y advertencias

- El formato QWP1 es propietario del runtime Qwegn y no es compatible con ecosistemas estándar como transformers, vLLM o llama.cpp; el uso queda ligado a Apple Silicon y a la versión 0.48.2 o superior.
- El modelo está cuantizado a 4 bits (HQ4_G64) con tabla PLE VQ2_G32; aunque el QAT reduce la degradación, la fidelidad frente al BF16 no es perfecta (KL 0,0950, cosine 0,9961).
- El QAT se entrenó con solo 2.286 filas y 1.419.118 tokens supervisados, lo que puede limitar la generalización a dominios no cubiertos por la calibración.
- Los benchmarks reportados son del autor, con 24 filas de evaluación en algunas métricas y sin validación independiente; deben interpretarse con cautela.
- Riesgo de alucinación inherente a los modelos generativos, no cuantificado en la información disponible.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingüe homogéneo.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el formato y runtime propietarios pueden condicionar el despliegue en producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- La fecha de creación (2026-12-06) es posterior a la información de referencia disponible; verificar la vigencia del runtime y del modelo base antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-QWP_4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Qwegn: https://github.com/qwegnai/qwegn
- Documentación de cuantización: https://github.com/qwegnai/qwegn/blob/main/docs/quantization.md
