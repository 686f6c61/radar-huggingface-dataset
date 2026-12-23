# staccs/Qwen3.5-0.8B-MoE-A0.6B-int4-mlx

## Resumen

Qwen3.5-0.8B-MoE-A0.6B-int4-mlx es una cuantización affine de 4 bits del modelo bayliner1980/Qwen3.5-0.8B-MoE-A0.6B, publicada por el usuario staccs. El modelo base es un transformer de arquitectura híbrida con mezcla de expertos (MoE) de 24 capas: 18 capas Gated DeltaNet (atención lineal) y 6 capas de atención completa, con 28 expertos y top-14 enrutamiento. La cuantización se ha realizado con la herramienta `tools/quantize_checkpoint.py` del proyecto FreeToken-metal (PR #27) en formato MLX affine, grupo de 64, reduciendo el checkpoint de 1,41 GB en BF16 a 423,5 MB de pesos cuantizados (directorio de 450 MB).

El objetivo de esta variante es maximizar el rendimiento de decodificación en Apple Silicon (Metal) a costa de una pérdida de calidad visible: el propio autor advierte que la coincidencia top-1 frente a BF16 es de 15/20 en prompts de siguiente token y que ninguna de las 5 continuaciones greedy de 48 tokens coincide exactamente. Se recomienda para escenarios donde la velocidad de decodificación prima sobre la exactitud, y se remite a la variante int8 para calidad casi sin pérdida. La licencia es Apache-2.0 y el modelo base está orientado a inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 24 capas (18 Gated DeltaNet + 6 atención completa), 28 expertos, top-14 |
| Parametros totales | 0,8B (según nombre del modelo base; no verificado) |
| Parametros activos | 0,6B (según nombre del modelo base; no verificado) |
| Longitud de contexto | No disponible en la información proporcionada (se menciona evaluación con KV cache int8 a 64K) |
| Tipos de cuantizacion | MLX affine int4, group size 64; también existe variante int8 de referencia |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que combina 18 capas de Gated DeltaNet (atención lineal con estado recurrente) y 6 capas de atención completa, con un vocabulario de 248.320 tokens y LM-head con pesos atados (tied). La capa MoE utiliza 28 expertos con enrutamiento top-14. Esta combinación busca reducir el coste de atención en contextos largos manteniendo capacidad expresiva mediante la mezcla de expertos.

La cuantización int4 se aplica sobre embeddings/LM-head atados, expertos enrutados, proyecciones de atención/GDN y proyecciones gate/up del experto compartido. Los routers, gates, normas, convoluciones y proyecciones `in_proj_a`/`in_proj_b` se mantienen en BF16 por su pequeña huella. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento y matemáticas básicas, aunque con deriva observable en int4 (errores aritméticos en pruebas puntuales).
- Arquitectura MoE con enrutamiento top-14, orientada a eficiencia de decodificación.
- Soporte de contexto largo mediante KV cache (evaluado con KV int8 a 64K en el proyecto FreeToken-metal).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.
- No se documenta modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo está pensado para ejecutarse con FreeToken-metal en Mac con GPU Metal (M5 Pro, M3 Pro), aprovechando kernels fusionados de decodificación MoE affine para alcanzar cientos de tokens por segundo.
- Servidores de chat de baja latencia en inglés: con concurrencia acotada (`--max-running-requests 32`) el rendimiento agregado escala de ~210 tok/s a ~453 tok/s entre concurrencia 1 y 32, adecuado para asistentes conversacionales donde la exactitud no es crítica.
- Prototipado rápido de pipelines de generación de texto: el tamaño reducido (423,5 MB) permite cargar el modelo en memoria en segundos y iterar sobre prompts y plantillas.
- Evaluación de técnicas de cuantización: el repositorio incluye métricas comparativas int4 vs int8 vs BF16 (KL divergence, coincidencia top-1, prefijo común), útil como referencia para investigar el impacto de la cuantización en modelos MoE.
- Generación de continuaciones creativas o brainstorming: tareas donde la variabilidad de la salida es aceptable y prima la velocidad de decodificación.
- Benchmarking de kernels Metal: el checkpoint se usó para medir el impacto de PR #29 (fused affine MoE decode) con mejoras de +15,5% a +13,4% sobre la ruta previa.

## Benchmarks y rendimiento

Calidad frente a BF16 (20 prompts de siguiente token + 5 continuaciones greedy de 48 tokens):

| Métrica | int4 | int8 (referencia) |
|---|---:|---:|
| Coincidencia top-1 vs BF16 | 15 / 20 | 20 / 20 |
| KL divergence (bits) media / máx | 0,2374 / 1,284 | 0,0114 / 0,066 |
| Continuaciones greedy de 48 tokens idénticas | 0 / 5 | 2 / 5 |
| Prefijo común medio | 6,6 / 48 tokens | 28,2 / 48 tokens |

Rendimiento de decodificación (greedy, CommandGraph activado, MacBook Pro M5 Pro 24 GB):

| Pesos | @2048 tok/s | @8192 tok/s | @32768 tok/s |
|---|---:|---:|---:|
| BF16 | 149,9 | 143,2 | 119,4 |
| int8 | 222,6 (+48,5%) | 205,3 (+43,4%) | 164,9 (+38,1%) |
| int4 (este repo) | 302,2 (+101,6%) | 267,3 (+86,7%) | 202,8 (+69,8%) |

Con el kernel fusionado de PR #29 (`quant-moe-kernel`): int4 alcanza 386,5 tok/s @2048 y 337,7 tok/s @8192 en M5 Pro. En M3 Pro 36 GB: 180,8 tok/s @2048 y 162,6 tok/s @8192 (BF16: 76,7 / 71,0).

Barrido de concurrencia (M5 Pro, prompts de ~890 tokens): decodificación agregada int4 de 209,9 / 273,9 / 328,5 / 397,8 / 426,6 / 453,1 tok/s a concurrencia 1/2/4/8/16/32. A concurrencia 1, int4 rinde 341,2 tok/s por petición frente a 169,5 de BF16.

Contexto largo con KV cache int8 a 64K: int4 con KV int8 alcanza 195,7 tok/s frente a 152,3 tok/s con KV automático (+28,5%; 1,83× BF16 auto).

## Requisitos de hardware

- VRAM/RAM: el directorio de pesos ocupa 450 MB (423,5 MB cuantizados), por lo que cabe en cualquier GPU consumer y en Mac con memoria unificada.
- GPU recomendadas: Apple Silicon con Metal (medido en M5 Pro 24 GB y M3 Pro 36 GB). No se han publicado mediciones en GPU NVIDIA.
- Cabe en GPU consumer: sí, por tamaño; pero el formato MLX está orientado a Apple Silicon, no a CUDA.
- Opciones de despliegue: FreeToken-metal (`ftm serve --model-path ... --port 1934`), rama `quant-moe-kernel` (PR #29) con kernels affine. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (hasta 386,5 tok/s en M5 Pro con kernel fusionado; 453,1 tok/s agregados a concurrencia 32).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-MoE-A0.6B-int4-mlx (este) | 0,8B totales / 0,6B activos (no verificado) | No disponible (evaluado a 64K con KV int8) | 302,2 tok/s @2048 en M5 Pro (386,5 con kernel PR #29) | Apache-2.0 | Hugging Face, MLX |
| Qwen3.5-0.8B-MoE-A0.6B-int8 (referencia del autor) | 0,8B / 0,6B | No disponible | 222,6 tok/s @2048 en M5 Pro | Apache-2.0 | Hugging Face, MLX |
| bayliner1980/Qwen3.5-0.8B-MoE-A0.6B (BF16) | 0,8B / 0,6B | No disponible | 149,9 tok/s @2048 en M5 Pro | Apache-2.0 | Hugging Face |
| Qwen3.5-0.8B denso (original) | No disponible | No disponible | No evaluado en la información | No disponible | No disponible |

## Limitaciones y advertencias

- Pérdida de calidad visible: coincidencia top-1 de 15/20 frente a BF16, KL divergence media de 0,2374 bits, y 0/5 continuaciones greedy idénticas. El autor lo etiqueta explícitamente como "speed-first mode — visible quality loss".
- Deriva observada en pruebas de chat: aritmética incorrecta (17 × 23 = 399; el propio BF16 responde 389), frases geográficas erróneas y colores primarios mezclados. No usar donde la exactitud importe.
- Solo inglés: el modelo está etiquetado únicamente con `en`; no hay soporte multilingüe documentado.
- Restricción de plataforma: formato MLX affine, orientado a Apple Silicon; no hay rutas de despliegue CUDA documentadas.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y la cuantización deben cumplir las condiciones de atribución.
- Mediciones limitadas a una sola máquina (M5 Pro 24 GB / M3 Pro 36 GB) y no evaluadas frente al Qwen3.5-0.8B denso original.
- El KV cache int8 a 64K es lossy y no es la configuración por defecto.
- Riesgo de alucinación incrementado por la cuantización agresiva; se recomienda validar salidas en producción.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen3.5-0.8B-MoE-A0.6B-int4-mlx
- Modelo base: https://huggingface.co/bayliner1980/Qwen3.5-0.8B-MoE-A0.6B
- Repositorio FreeToken-metal: https://github.com/FlashML-org/FreeToken-metal
- Fork con kernel quant-moe-kernel: https://github.com/staccDOTsol/FreeToken-metal
