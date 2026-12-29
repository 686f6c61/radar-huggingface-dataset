# Xylolabs/Qwen3-4B-Tenstorrent-Tensix

## Resumen
Qwen3-4B-Tenstorrent-Tensix es una distribución cuantizada y empaquetada de Qwen3-4B, creada por Xylolabs, pensada para ejecutarse sobre la arquitectura Tensix de Tenstorrent (en concreto tarjetas Blackhole como la TT-QuietBox 2). No es un modelo nuevo: es el transformer denso de 4.000 millones de parámetros de Qwen3, recompilado a representaciones de bloque con punto flotante (BFP) `bfloat4_b` y `bfloat8_b` para que los kernels de `tt-metal`/`ttnn` puedan operar sobre los tensores nativos de las unidades Tensix.

El problema que resuelve es la falta de pesos optimizados y empaquetados para hardware de Tenstorrent: los checkpoints estándar en BF16 de Qwen3-4B no se aprovechan directamente en Tensix y aquí se ofrecen tres variantes (BFP4, BFP4-mlp y BFP8) con tamaños empaquetados de 3,612 GB, 4,083 GB y 5,428 GB respectivamente. Es relevante porque el ecosistema de IA abierta sobre aceleradores alternativos a NVIDIA continúa dependiendo de este tipo de ports de la comunidad, y este incluido benchmarks detallados de KL y rendimiento en Blackhole.

El contexto nativo del modelo base es de 32.768 tokens, ampliable a 131.072 con YaRN, y la licencia es Apache 2.0. Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 KV |
| Parámetros totales | 4.000 millones (3.600 millones sin embeddings) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantización | Block floating-point: `bfloat4_b` y `bfloat8_b` (variantes BFP4, BFP4-mlp y BFP8), empaquetadas para Tensix |
| Idiomas soportados | No disponible en la ficha (el modelo base Qwen3 declara soporte de más de 100 idiomas y dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados (carpetas `bfp4-packed`, `bfp4-mlp-packed`, `bfp8-packed`); decodificación a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento
La arquitectura corresponde íntegramente a Qwen3-4B: transformer causal denso con normalización, 36 bloques, atención con Grouped-Query Attention (32 cabezas de consulta y 8 de clave-valor) y las innovaciones de la familia Qwen3, incluido el cambio entre modo de razonamiento y modo directo dentro del mismo modelo. El entrenamiento original incluye fases de preentrenamiento y postentrenamiento (ajuste de instrucciones) por parte de Qwen; el detalle exacto de tokens y composición del dataset de Qwen3-4B no se recoge en la información proporcionada.

Lo específico de esta distribución es la cuantización en bloque: Xylolabs transforma las matrices de atención y MLP a formatos BFP `bfloat4_b` y `bfloat8_b` que encajan en el hardware Tensix, dejando el resto de los tensores en BF16. El proceso se documenta en el repositorio `tensix-bfp-gptq`, y la ejecución se realiza con `tensix-runner` v0.4.0 o superior y kernels de `tensix-kernels` v0.4.0. La variante BFP4-mlp aplica 4 bits solo a las MLP y 8 bits a la atención, buscando un mejor compromiso entre tamaño y fidelidad. Las métricas de fidelidad publicadas sobre 16.240 posiciones en inglés y coreano muestran un KL medio de 0,0711 (BFP4), 0,0513 (BFP4-mlp) y 0,00120 (BFP8), con top-1 de 89,30 %, 90,78 % y 98,63 % respectivamente.

## Capacidades
- Generación de texto y diálogo multirroposo con plantilla de chat de Qwen3.
- Razonamiento, matemáticas y generación de código, con conmutación entre modo de razonamiento y modo directo mediante etiquetas think.
- Seguimiento de instrucciones y alineación con preferencia humana, incluidas escritura creativa y role-playing según la documentación de Qwen3.
- Capacidades de agente y uso de herramientas (`tool calling`/`function calling`) heredadas del modelo base, tanto en modo de razonamiento como directo.
- Multilingüismo: el modelo base declara más de 100 idiomas y dialectos; la evaluación de fidelidad de la cuantización se realizó con posiciones en inglés y coreano.
- Procesamiento de texto largo hasta 131.072 tokens si se configura YaRN.
- Ejecución sobre Tenstorrent Blackhole mediante `tensix-runner`, con decodificación trazada (`--trace`) y compilación de kernels en el primer arranque.

## Casos de uso
- Inferencia local sobre aceleradores Tenstorrent: desplegar un asistente conversacional de 4B en una TT-QuietBox 2 con una o dos chips Blackhole, aprovechando los pesos BFP ya empaquetados y el soporte trazado de `tensix-runner` sin necesidad de recompilar modelos.
- Servicio de chat multilingüe: el modelo base cubre más de 100 idiomas y ventanas de 32.768 tokens, adecuado para atención al cliente en varios idiomas con historiales largos.
- Generación de código en pipelines internos: con 4B de parámetros y modo de razonamiento activable, se puede integrar como asistente de código o generador de tests en entornos de CI/CD donde no se quiere depender de GPU NVIDIA.
- Agentes con uso de herramientas: el soporte de `tool calling` del modelo Qwen3 lo hace útil para flujos de varios pasos (consulta de APIs, resumen de resultados, llamadas encadenadas) en entornos aislados.
- Evaluación y benchmarking de hardware alternativo: las variantes BFP4/BFP8 y las métricas de KL y tokens por segundo publicadas permiten comparar fidelidad frente a rendimiento energético (J/tok) en Blackhole.
- Prototipos de razonamiento matemático y lógico: activar el modo de razonamiento para resolver problemas de varios pasos en investigación aplicada, con ventanas ampliables a 131.072 tokens mediante YaRN.
- Despliegue en borde o laboratorio con presupuesto energético: los datos de Blackhole p300c a 180 W TDP muestran entre 0,600 y 1,590 J/tok según variante y número de chips, útil para estudios de eficiencia.
- Validación de cuantización: usar las tres variantes para medir el impacto de reducir a 4 bits las matrices de atención y MLP frente a mantener 8 bits.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La ficha sí incluye métricas de fidelidad de la cuantización y rendimiento en Tenstorrent Blackhole (p300c, 180 W TDP, batch 1, decodificación trazada, MTP desactivado):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 6.016,70 | 116,60 | 95,22 | 131,09 | 78,7 | 0,600 |
| bfp4-mlp-packed | 1 | 5.927,99 | 105,03 | 85,92 | 118,06 | 77,8 | 0,659 |
| bfp4-packed | 2 | 8.440,11 | 151,93 | 126,96 | 163,65 | 120,2 | 0,735 |
| bfp4-mlp-packed | 2 | 8.484,96 | 146,73 | 121,95 | no disponible | no disponible | no disponible |
| bfp4-packed | 4 | 7.816,14 | 146,50 | 124,83 | 160,19 | 199,4 | 1,245 |
| bfp8-packed | 1 | 5.070,12 | 85,68 | 72,58 | 93,22 | 75,1 | 0,806 |
| bfp8-packed | 2 | 6.503,71 | 121,06 | 102,84 | 126,31 | 129,6 | 1,026 |
| bfp8-packed | 4 | 5.263,68 | 117,23 | 104,75 | 136,24 | 216,6 | 1,590 |

Métricas de fidelidad de la cuantización (16.240 posiciones en inglés y coreano, plantilla llana y de chat):

| Variante | Tamaño empaquetado (GB) | KL medio | Top-1 (%) |
|---|---:|---:|---:|
| BFP4 | 3,612 | 0,0711 | 89,30 |
| BFP4-mlp | 4,083 | 0,0513 | 90,78 |
| BFP8 | 5,428 | 0,00120 | 98,63 |

## Requisitos de hardware
- Hardware objetivo principal: tarjetas Tenstorrent Blackhole, en particular la TT-QuietBox 2 con chips p300c de 180 W TDP. Los benchmarks publicados cubren configuraciones de 1, 2 y 4 chips.
- VRAM estimada en GPU: no disponible. Esta distribución está empaquetada para Tensix y no se documenta su uso en CUDA; los 10,0 GB del repositorio incluyen las tres variantes.
- Tamaños de pesos empaquetados: 3,612 GB (BFP4), 4,083 GB (BFP4-mlp) y 5,428 GB (BFP8), lo que en principio permitiría cargarlos en GPUs de consumo a partir de 8 GB si se dispusiera de kernels compatibles, algo no documentado.
- Despliegue: `tensix-runner` v0.4.0 o superior junto a `tensix-kernels` v0.4.0, `ttnn 0.83.0`, y `tensix_bfp.packed unpack` (repositorio `tensix-bfp-gptq`) para desempaquetar a BF16.
- GPU recomendadas: no disponible; el proyecto no está pensado para A100, H100 ni RTX 4090. Cabe en GPU de consumo en términos de tamaño, pero no hay soporte ni datos de ejecución documentados.
- Latencia y throughput: en 1 chip Blackhole con BFP4 se alcanzan 6.016,70 tokens/s de prefill (pp512) y entre 95,22 y 131,09 tokens/s de decodificación según la longitud (d4096 y estado estable); con 2 chips la decodificación sube a 151,93-163,65 tokens/s. El primer arranque compila los kernels y es más lento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Tenstorrent-Tensix | 4,0B (3,6B sin embeddings) | 32.768 (131.072 con YaRN) | pp512 6.016,70; tg 116,60 en 1 chip Blackhole (BFP4); KL 0,0711 | Apache 2.0 | HF, proyecto comunitario Xylolabs |
| Qwen/Qwen3-4B | 4,0B (3,6B sin embeddings) | 32.768 (131.072 con YaRN) | Benchmarks estándar de Qwen3-4B no detallados en la información aportada | Apache 2.0 | HF oficial de Qwen |
| Qwen3-4B en formato GGUF/llama.cpp | 4,0B | 32.768 | No disponible | Apache 2.0 | Comunidad; orientado a CPU y GPU |
| Qwen3-4B cuantizado a 4 bits para GPU (AWQ/GPTQ) | 4,0B | 32.768 | No disponible | Apache 2.0 | Comunidad; orientado a CUDA |

Frente a esos modelos, la diferencia de esta distribución no está en la capacidad del modelo (es el mismo Qwen3-4B) sino en el objetivo de hardware: pesos empaquetados para Tensix, mediciones específicas de Blackhole y fidelidad cuantificada en KL y top-1.

## Limitaciones y advertencias
- Es un port comunitario de un único autor, no un modelo oficial de Qwen ni de Tenstorrent; no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- Solo se ha validado en Tenstorrent Blackhole; no hay soporte ni documentación de ejecución en GPU CUDA, ROCm ni CPU.
- La cuantización BFP4 supone una pérdida de fidelidad apreciable (KL medio 0,0711, top-1 de 89,30 %) frente al modelo BF16 original; para calidad cercana al original conviene BFP8 (KL 0,00120, top-1 98,63 %), a costa de un tamaño de 5,428 GB.
- Las métricas de fidelidad de la cuantización se calculan sobre 16.240 posiciones en inglés y coreano; no hay evaluación multilingüe amplia en esta ficha.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que no se puede cuantificar el impacto exacto de la cuantización en tareas de razonamiento o código.
- El primer arranque compila kernels y presenta mayor latencia; los datos de rendimiento dependen de versiones concretas de `tensix-runner`, `ttnn` y `tensix-kernels`, lo que puede afectar a la reproducibilidad.
- Riesgo de alucinación propio de un modelo de 4B: no se trata aquí, pero debe tenerse en cuenta en producción.
- Licencia Apache 2.0, sin restricciones documentadas para uso comercial; el modelo base Qwen3-4B es también Apache 2.0.
- Idiomas soportados: no disponible en la ficha; la documentación de Qwen3 declara más de 100, pero no hay verificación independiente en esta distribución.

## Enlaces
- https://huggingface.co/Xylolabs/Qwen3-4B-Tenstorrent-Tensix
- https://huggingface.co/Qwen/Qwen3-4B (modelo base)
- https://modelzoo.xylolabs.com/m/qwen3-4b-tenstorrent-tensix/
- https://github.com/XylolabsInc/tensix-runner
- https://github.com/XylolabsInc/tensix-bfp-gptq
- https://github.com/XylolabsInc/tensix-kernels
- https://huggingface.co/Qwen/Qwen3-4B/blob/1cfa9a7208912126459214e8b04321603b3df60c/README.md
- Referencias en los tags del repositorio: arxiv:2309.00071 y arxiv:2505.09388; BENCHMARKS.md en el repositorio del modelo.
