# precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-4.42bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-4.42bpw es una cuantización mixta de precisión del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview (95,2B parámetros totales, 6,7B activos), desarrollada por el usuario precisit y optimizada específicamente para Apple Silicon mediante la librería MLX. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) multimodal con encoder de visión Pixtral de 30 capas, ventana de contexto de 1M tokens y una arquitectura de espina dorsal siempre activa (always-active spine) que combina atención DSA y Gated Delta Product.

El problema que resuelve esta variante es el desbordamiento de memoria del checkpoint nativo en equipos Mac de 64 GB: el modelo original ocupa 58,94 GiB en disco y alcanza 64,33 GiB en pico residente con 1K de activación, lo que impide su carga en un Mac de 64 GB. Esta cuantización reduce el tamaño a 49,00 GiB (−9,94 GiB), mantiene el 100% de los expertos enrutados (56/56) en su formato nativo QAT MXFP4 sin tocar, y logra un rendimiento de decodificación de 83,2 tok/s frente a 46,8 tok/s del modelo nativo (+78,5%) en Apple M5 Max.

Es relevante ahora porque demuestra que es posible ejecutar un modelo MoE multimodal de 95B parámetros con contexto de 1M tokens en hardware consumer Apple Silicon, con una pérdida de calidad mínima (KL de 0,01470 nats frente al profesor nativo) y sin necesidad de kernels personalizados: funciona con mlx-vlm estándar (PR #3013).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Mistral 5) con atención DSA, Gated Delta Product y encoder de visión Pixtral de 30 capas |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens (hasta 512K BF16 KV o 1M Q8 KV con ~7,0 GiB de headroom en 64 GB) |
| Tipos de cuantizacion | Mixta: MXFP4@32 (expertos enrutados), 4@128, 4@64, 5@64, 6@64, 8@64 (espina dorsal), 3@128 (embed_tokens), 8@64 (visión Pixtral); efectiva 4,42 bits/parámetro |
| Idiomas soportados | en, fr, de, es, sv, zh, ja (según tags de la model card) |
| Licencia | mistral-5-ecosystem (license: other con LICENSE.md) |
| Formato de pesos | safetensors (MLX), 12 shards, 2.242 tensores, 52.613.341.630 bytes (49,000 GiB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de Mistral con 95,2B parámetros totales y 6,7B activos por token. La arquitectura combina una espina dorsal siempre activa (6,7B densos: lm_head, expertos compartidos, capas FFN densas, atención Gated Delta Product y DSA) con 56 tensores de expertos enrutados. El encoder de visión es un Pixtral de 30 capas con 213 capas lineales. El modelo nativo se distribuye en formato MXFP4+MXFP8+BF16 (58,94 GiB) e incorpora QAT (Quantization-Aware Training) en los expertos enrutados.

Esta variante aplica una cuantización denominada SegKGB v2.5 (3 ejes: en, code, math; minimax O(1-layer)) sobre la espina dorsal siempre activa, usando 6 sondas de KL-Fisher VJP con ponderación por margen de decisión (β = 1,0). Todos los 56 tensores de expertos enrutados se mantienen byte-exactos en su formato nativo QAT MXFP4@32. La versión v2.5 (2026-12-21) añade escalado de canales AWQ absorbido con α=0,25 sobre la espina dorsal y lm_head, lo que reduce el KL en 32.768 tokens de −9,62% (0,01610 → 0,01455) sin sobrecoste de disco, RAM ni runtime. Los pesos originales v2.0 están fijados en el tag git v2.0. No se dispone de información sobre datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Razonamiento matemático y de nivel avanzado (GPQA-Diamond 79,8%, MATH-500 L4–5 82,5%).
- Generación y comprensión de código (HumanEval+ 89,0%).
- Capacidades multimodales de visión: entrada image-text-to-text con encoder Pixtral de 30 capas; 4/4 en evaluación de visión.
- Tool calling y function calling (12/12 en Tool-Call).
- Soporte de agentes y razonamiento multi-paso (etiquetas think mediante reasoning_effort).
- Contexto largo con recuperación de aguja en 64K con Q8-KV (PASS).
- Multilingüe: inglés, francés, alemán, español, sueco, chino y japonés según los tags.
- Cuantización sensible a la precisión con AWQ absorbido y QAT en expertos.

## Casos de uso

- Atención al cliente automatizada: el modelo soporta conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales largos y documentos de referencia sin truncar, con tool calling para consultar sistemas internos.
- Generación de código en producción: con 89,0% en HumanEval+ y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletar, revisar y reparar código.
- Asistente de razonamiento matemático y científico: los resultados de 79,8% en GPQA-Diamond y 82,5% en MATH-500 lo hacen adecuado para tutoría o verificación de cálculos.
- Análisis de documentos con imágenes: al ser multimodal image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto para extracción de información.
- Agentes autónomos en Apple Silicon: con razonamiento multi-paso y tool calling, puede ejecutarse localmente en Mac de 64 GB para tareas de automatización sin enviar datos a la nube.
- Búsqueda y recuperación sobre corpus extensos: la ventana de 1M tokens y la recuperación de aguja en 64K lo habilitan para RAG sin fragmentación agresiva.
- Despliegue local en entornos con privacidad estricta: al caber en 49 GiB residentes en un Mac de 64 GB, permite inferencia confidencial sin GPU dedicada.

## Benchmarks y rendimiento

Evaluación determinista greedy (temperature=0.0, reasoning_effort="low", max_tokens=2048) en Apple M5 Max (128 GB), mlx 0.33.0, frente al profesor nativo de 58,94 GiB:

| Modelo | Disco (GiB) | 16K Mean KLD | P99 KLD | P99.9 KLD | Top-1 | GPQA-Diamond (198) | MATH-500 L4–5 (120) | HumanEval+ (164) | Tool-Call (12) | Decodificación (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Native Ref (upstream MXFP4+FP8+BF16) | 58,94 | 0,00000 | 0,0000 | 0,0000 | 100,0% | 77,8% (154/198) | 81,7% (98/120) | 92,1% (151/164) | 12/12 (100%) | 46,8 |
| precisit 4.42bpw v2.5 (este modelo) | 49,00 | 0,01470 | 0,1225 | 0,3308 | 94,34% | 79,8% (158/198) | 82,5% (99/120) | 89,0% (146/164) | 12/12 (100%) | 83,2 |
| precisit 3.52bpw v2.5 | 39,00 | 0,08785 | 0,8402 | 2,5891 | 88,20% | 76,3% (151/198) | 80,8% (97/120) | 90,2% (148/164) | 12/12 (100%) | 84,2 |

## Requisitos de hardware

- VRAM/residentes estimados: 49,00 GiB residentes en disco y memoria; con 1K de activación el pico cabe en un Mac de 64 GB con ~7,0 GiB de headroom para KV.
- Hardware recomendado: Apple Silicon con 64 GB o más (probado en Apple M5 Max de 128 GB con tope de 56 GiB de memoria cableada).
- Cabe en equipos consumer: sí, en Mac de 64 GB; no está diseñado para GPUs NVIDIA/AMD.
- Opciones de despliegue: mlx-vlm estándar (PR #3013) con mlx 0.33.0; se indica soporte 100% stock de mlx-vlm con Mistral 5.
- Latencia y throughput: 83,2 tok/s de decodificación en Apple M5 Max frente a 46,8 tok/s del nativo (+78,5%); tráfico activo ≈3,53 GB/token frente a ≈8–10 GB/token del nativo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Native Ref (mistralai/NemoChonk-Nano-95B-A7B-Preview) | 95,2B totales / 6,7B activos | 1M | 100% Top-1 (referencia); GPQA 77,8%; HumanEval+ 92,1% | mistral-5-ecosystem | 58,94 GiB; no cabe en Mac de 64 GB con pico de 64,33 GiB |
| precisit 4.42bpw v2.5 (este modelo) | 95,2B totales / 6,7B activos | 1M | 94,34% Top-1; GPQA 79,8%; HumanEval+ 89,0% | mistral-5-ecosystem | 49,00 GiB; cabe en Mac de 64 GB |
| precisit 3.52bpw v2.5 | 95,2B totales / 6,7B activos | 1M | 88,20% Top-1; GPQA 76,3%; HumanEval+ 90,2% | mistral-5-ecosystem | 39,00 GiB; mayor compresión, mayor pérdida de KL |

## Limitaciones y advertencias

- Alucinación: riesgo inherente a modelos de lenguaje; la cuantización introduce un KL medio de 0,01470 nats y un 5,66% de tokens con top-1 distinto del profesor nativo.
- Sesgos: no hay información sobre sesgos conocidos en la documentación proporcionada.
- Contexto e idioma: el contexto nominal es de 1M tokens, pero en 64 GB solo hay headroom para 512K BF16 KV o 1M Q8 KV; los idiomas cubiertos son limitados a los siete listados.
- Licencia: mistral-5-ecosystem (license: other); revisar LICENSE.md antes de uso comercial, ya que las condiciones no están detalladas en la información disponible.
- Producción: los resultados de benchmarks son en hardware Apple Silicon con mlx 0.33.0; el rendimiento en otros entornos no está documentado.
- Los pesos v2.0 y v2.5 difieren; fijar la revisión o el tag git correspondiente si se requiere reproducibilidad.
- El aviso de parámetros sin verificar indica que no se inferió el tamaño de pesos a partir del recuento.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-4.42bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Tag v2.0: https://huggingface.co/precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-4.42bpw/tree/v2.0
- Variante 3.52bpw: https://huggingface.co/precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-3.52bpw
- Mapa de asignación de bits: https://tensorlens.dev/precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-4.42bpw
- Imagen de asignación de bits: https://og.tensorlens.dev/latest/og-v1/precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-4.42bpw.png
