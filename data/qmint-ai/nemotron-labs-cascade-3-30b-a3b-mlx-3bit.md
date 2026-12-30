# qmint-ai/Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit

## Resumen

Cascade-3-30B-A3B-MLX-3bit es una cuantización selectiva a 3 bits del modelo base Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, realizada por el usuario qmint-ai y empaquetada de forma nativa para Apple Silicon mediante la librería MLX. El modelo base es una arquitectura híbrida de 52 capas que combina 23 capas Mamba-2 SSM, 6 capas de atención completa y 23 capas MoE enrutadas con 128 expertos y activación ReLU², con solo 3 parámetros activos por token de los 30B totales.

El objetivo de esta versión es permitir la ejecución del modelo en Macs de 24 GB o más, algo que la cuantización uniforme a 4 bits de mlx-community no consigue: esta última ocupa 16,55 GiB y provoca OOM en el límite de Metal de 17,76 GiB en Macs de 24 GB, además de degradar notablemente las capas Mamba-2 (0,3540 KLD en WikiText-2). La versión de qmint-ai reduce el peso a 13,96 GiB (3,80 bpw medidos) manteniendo una KLD de 0,0996 frente a BF16, 3,55 veces menor que la cuantización uniforme a 4 bits.

Es relevante ahora porque demuestra que las capas SSM de Mamba-2 y los expertos enrutados MoE requieren esquemas de cuantización diferenciados, y ofrece un artefacto listo para usar en `mlx-lm` y `oMLX` con 95,5 tokens/s medidos en un M5 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 52 capas (23 Mamba-2 SSM + 6 atención completa + 23 MoE enrutadas) |
| Parametros totales | 30B (según nomenclatura del base `30B-A3B`) |
| Parametros activos | 3B (A3B, Mixture-of-Experts con 128 expertos y 6 activos por token, ReLU²) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits MLX con asignación selectiva 4/6/8 bits por capa activa y cuantización Hessian-aware de expertos MoE |
| Idiomas soportados | No disponibles |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`, enlace: https://openmdw.ai/license/1-1/) |
| Formato de pesos | Safetensors (MLX, 13,96 GiB, 3,80 bpw medidos) |

## Arquitectura y entrenamiento

El modelo base Nemotron-Labs-Cascade-3-30B-A3B tiene una arquitectura híbrida de 52 capas: 23 capas Mamba-2 SSM, 6 capas de atención completa y 23 capas MoE enrutadas con 128 expertos cada una y activación ReLU². En cada token solo se activan 6 de los 128 expertos (4,69 %), lo que da lugar a 3B parámetros activos sobre 30B totales. La model card de esta cuantización se centra en la física del proceso de cuantización más que en los datos de entrenamiento del modelo base; no se proporciona información sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación de esta versión reside en la estrategia de cuantización selectiva. `mlx_lm.convert` con 4 bits uniformes cuantiza los 118 tensores no expertos siempre activos (proyecciones `in_proj` y `out_proj` de Mamba-2, atención, expertos compartidos, embeddings y `lm_head`, lo que el autor llama el "Spine" del modelo) con RTN ingenuo a 4 bits, lo que rompe las capas Mamba-2 y agota la memoria en Macs de 24 GB. qmint-ai coloca 8 bits en `lm_head`, atención y expertos compartidos tempranos, 4/6 bits de forma selectiva en las proyecciones SSM de Mamba-2, y aplica cuantización con conciencia de Hessiano a los expertos MoE. El modelo incluye soporte de modo razonamiento con etiquetas think activado por defecto (`enable_thinking=True`), con muestreo recomendado por NVIDIA de `temperature=1.0` y `top_p=0.95`.

## Capacidades

- Generación de texto conversacional y de razonamiento con modo thinking opcional mediante etiquetas think.
- Soporte de modo no-thinking para respuestas rápidas (`enable_thinking=False`).
- Arquitectura MoE con enrutamiento de expertos, adecuada para tareas de razonamiento multi-paso.
- Tool calling y uso como agente, con concurrencia de decodificación ajustable para evitar OOM en Macs de 24 GB.
- Servidor local compatible con OpenAI API mediante `mlx_lm.server` y `oMLX` (este último expone además endpoint Anthropic `/v1/messages`).
- Despliegue nativo en Apple Silicon (Metal), integrado en `mlx-lm` y detectable directamente en LM Studio.
- Capacidad multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Asistente de razonamiento local en Mac de 24 GB: el modelo ocupa 13,96 GiB y cabe en el tope de Metal de 17,76 GiB, lo que permite ejecutar un modelo de 30B con 3B activos en hardware de consumo con modo thinking para análisis complejo.
- Servidor OpenAI-compatible para herramientas de desarrollo: `mlx_lm.server` expone `http://localhost:8080/v1`, de modo que editores y agentes locales pueden consumir el modelo sin salir del equipo.
- Agentes con tool calling en local: con `--decode-concurrency 2` y `--prompt-cache-size 2` el autor verifica que las peticiones concurrentes de tool calling se mantienen por debajo de los 17,76 GiB de Metal.
- Evaluación de arquitecturas híbridas SSM/MoE por investigadores: permite reproducir en un portátil los efectos de la cuantización en capas Mamba-2 frente a expertos enrutados, con métricas KLD de 0,0996 frente a BF16.
- Generación de código y tareas de desarrollo asistido en flujo no-thinking: respuestas rápidas a ~86 tokens/s de extremo a extremo en M5 Pro mediante oMLX.
- Despliegue en LM Studio para usuarios sin experiencia en CLI: el modelo se localiza buscando `qmint-ai/Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit` directamente en el catálogo.
- Investigación de cuantizaciones de bajo bit: referencia reproducible para comparar esquemas de cuantización Hessian-aware en MoE con cuantización uniforme 4-bit (0,0996 frente a 0,3540 KLD).

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| KLD vs BF16 (WikiText-2, 50x512, noBOS, vocabulario completo) | 0,0996 |
| KLD de referencia 4-bit uniforme (mlx-community) | 0,3540 (3,55x peor) |
| WikiText PPL del 4-bit uniforme de referencia | 10,457 |
| 3-Bench | 495/740 |
| Velocidad M5 Pro (directa) | 95,5 tokens/s |
| Velocidad oMLX M5 Pro, thinking warm (155 tokens) | 88,9 tokens/s |
| Velocidad oMLX M5 Pro, no-thinking warm (152 tokens) | 86,0 tokens/s |
| Memoria OS wired en oMLX | 17,02–17,72 GiB |
| Ancho de banda de lectura 8-bit en tensores activos | 2,58 GB/token (decimal) |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- Cuantización de 13,96 GiB / 3,80 bpw medidos, pensada para Macs de 24 GB o más.
- Memoria verificada en oMLX sobre Apple M5 Pro 24 GB: 17,02–17,72 GiB de memoria wired, dentro del límite por defecto de Metal de 17,76 GiB.
- Capa de expertos: 6 de 128 expertos activos por token (4,69 %), lo que reduce el ancho de banda frente a un modelo denso del mismo tamaño.
- Software mínimo: `mlx >= 0.30` y `mlx-lm >= 0.30` (verificado con `mlx 0.33.0`, `mlx-lm 0.32.2`, `oMLX v0.8.10.dev1`, LM Studio).
- En `mlx_lm.server` o `BatchGenerator` con `nemotron_h`, usar `--prompt-concurrency 1` (`prefill_batch_size=1`): el prefill batcheado con padding por la derecha puede anular los estados SSM de Mamba-2 en prompts cortos.
- En Macs de 24 GB limitar `--decode-concurrency 2 --prompt-cache-size 2`.
- En oMLX, `--memory-guard-gb 18` como guarda de memoria.
- GPU CUDA no aplicables a este artefacto: el formato MLX solo se ejecuta en Apple Silicon; la referencia de cuantización Hessian-aware se realizó en una RTX 5090 según la model card.
- No se proporcionan requisitos para GPU NVIDIA/AMD porque el formato no es compatible.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamaño | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| qmint-ai/Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit | 30B totales / 3B activos | MLX 3-bit, 13,96 GiB | No disponible | KLD 0,0996; 3-Bench 495/740 | OpenMDW 1.1 | Hugging Face (qmint-ai) |
| mlx-community/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit | 30B totales / 3B activos | MLX 4-bit uniforme, 16,55 GiB | No disponible | KLD 0,3540; Wiki PPL 10,457 | No disponible en la información | Hugging Face (mlx-community) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 30B totales / 3B activos | BF16 (base) | No disponible | Referencia BF16 | OpenMDW 1.1 | Hugging Face (nvidia) |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto solo para Apple Silicon (MLX): no funciona en GPUs CUDA ni en CPU x86 convencional.
- La cuantización a 3 bits introduce degradación frente a BF16 (KLD 0,0996), aunque menor que la variante uniforme a 4 bits.
- El límite de Metal de 17,76 GiB en Macs de 24 GB obliga a configurar concurrencia baja (`--prompt-concurrency 1`, `--decode-concurrency 2`); con valores por defecto puede haber OOM.
- En `mlx-lm 0.32.2`, el prefill batcheado con padding por la derecha puede anular los estados SSM de Mamba-2 en prompts cortos: usar concurrencia de prompt 1.
- El token de fin de secuencia tiene dos IDs (2 y 11); los scripts que no usan `mlx_lm.load()` deben registrar ambos.
- Con modo thinking activado, las peticiones sin `max_tokens` pueden truncarse a 512 tokens dentro del bloque de razonamiento: fijar `--max-tokens 8192` o superior.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible.
- Idiomas soportados: no disponibles.
- La licencia es OpenMDW 1.1 ("other" según metadata de Hugging Face); revisar sus términos antes de uso comercial en producción.
- Solo 3 descargas y 0 likes en el momento de la consulta: artefacto reciente (creado el 2026-12-26), con poca validación comunitaria.
- El recuento de parámetros no está verificado por la plataforma; no inferir tamaño de pesos o VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/qmint-ai/Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Cuantización 4-bit uniforme de referencia: https://huggingface.co/mlx-community/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Licencia del repo: https://huggingface.co/qmint-ai/Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit/blob/main/LICENSE
- Auditoría de asignación de tensores: ./tensor-allocation.txt
- oMLX v0.8.10.dev1: https://github.com/jundot/omlx/releases/tag/v0.8.10.dev1
