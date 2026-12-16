# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB es una cuantización extrema del modelo MoE Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos) desarrollada por el usuario shinmegamiboson mediante su herramienta LookAtMyQuant. El objetivo es ejecutar el modelo completo con un pico de solo 5,3 GB de RAM, manteniendo en memoria los pesos "calientes" (capas densas, cabeza de salida, routers y 1.956 expertos enrutados) y transmitiendo desde disco el resto de expertos "fríos" (8.284) y tablas auxiliares mediante un checkpoint dividido en dos partes: 5,3 GB residentes y 17,5 GB en flash.

La relevancia de esta ficha radica en que demuestra que un modelo MoE de 35B puede ejecutarse en portátiles de 8-16 GB de RAM o incluso smartphones de 12 GB, a costa de un streaming de disco intensivo (79-145 MB por token según el modo de router). Incluye tres modos de router conmutables (`stock`, `balanced`, `fast`) que permiten intercambiar precisión por velocidad, y mantiene opcionalmente decodificación especulativa nativa (MTP) y visión multimodal mediante repositorios complementarios.

El repositorio ocupa 22,09 GB en disco (no solo los 17,5 GB que sugiere el nombre), y requiere la librería `lookatmyquant >= 0.6.2` con soporte para Apple Silicon (MLX) y NVIDIA CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer, modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | no disponible (el benchmark usa `max_tokens=128.000`) |
| Tipos de cuantizacion | LookAtMyQuant v4 con tabla comprimida de 6,88 GB (v2 Layer-1 n-gram), pesos a 16-bit BF16 parciales, expertos fríos en archivos `layer_XX_cold.bin` alineados a 4096 bytes; visión en 2.5/4.0/5.5 bpw/bf16 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (`steering.safetensors`), archivos binarios `layer_XX_cold.bin`, checkpoint `qwen4-packed-1-split`; librería `trellis` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE de 35B parámetros totales y 3B activos. Esta versión no reentrena el modelo: es una cuantización/empaquetado de los pesos verificados de LookAtMyQuant v4 (14,0 GB) que reorganiza el checkpoint en un formato de streaming desde disco. La capa de embedding de tokens (1,02 GB en BF16) y la tabla n-gram v2 de capa 1 (6,88 GB) se transmiten desde disco con `os.pread` a 0 MB de RAM. Los expertos fríos (8.284) residen en archivos `layer_XX_cold.bin` de 9,57 GB en total.

Una innovación destacable es el sistema de tres modos de router embebidos en `steering.safetensors` que permiten conmutar entre precisión y velocidad sin cambiar el checkpoint. El modo `stock` es bit-exacto con el checkpoint de 14,0 GB y alcanza el 99,75% del rendimiento del BF16 sin cuantizar; el modo `fast` reduce las lecturas de disco 1,81 veces (79,0 MB/token) con una tasa de acierto RAM+LRU del 80,1%. También se soporta decodificación especulativa nativa vía Multi-Token Prediction (MTP, 3,054 tokens por paso de verificación, lossless en greedy y sampling con temperatura) y visión multimodal mediante un repositorio complementario.

## Capacidades

- Generación de texto conversacional y razonamiento de largo alcance (benchmark `xhigh` de 1.419 completaciones con tope de 128.000 tokens).
- Razonamiento matemático avanzado (AIME 2025: 95,33% en modo `stock`, 92,67% en `fast`).
- Razonamiento científico de posgrado (GPQA Diamond: 87,88% en `stock`, 86,53% en `fast`).
- Generación de código competitivo (LiveCodeBench v6: 72,00% en `stock`, 68,76% en `fast`).
- Decodificación especulativa nativa opcional mediante MTP (opt-in con `--mtp`, requiere `lookatmyquant >= 0.7.0`).
- Visión multimodal opcional con `--image <path-or-url>` (tier por defecto 2.5 bpw, 139,6 MB; modos de colocación en memoria `auto|offload|stream|resident|cpu`).
- Streaming de pesos desde disco con cero RAM para embedding y tabla n-gram.
- Conmutación instantánea entre routers `stock`, `balanced` y `fast`.
- Soporte de inferencia en Apple Silicon (MLX) y NVIDIA CUDA.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Inferencia local en portátil de 8-16 GB: el checkpoint permite ejecutar un MoE de 35B en equipos que no podrían cargar el modelo completo en RAM, con pico de 5,3 GB y streaming desde SSD; útil para desarrolladores que quieren probar modelos grandes sin GPU dedicada.
- Inferencia en smartphones de 12 GB: el diseño de 5,3 GB de RAM pico más 17,5 GB en flash está dimensionado explícitamente para móviles de 12 GB; el modo `fast` (12,8 tokens/s en Apple M5 Max) hace viable la generación interactiva en dispositivos con almacenamiento rápido.
- Razonamiento matemático y científico en entornos con restricciones de memoria: los benchmarks AIME 2025 (95,33%) y GPQA Diamond (87,88%) en modo `stock` lo hacen adecuado para asistencia en problemas de competición o investigación cuando no se dispone de GPU de gran VRAM.
- Generación de código en flujos de trabajo con presupuesto de memoria ajustado: LiveCodeBench v6 de 72,00% en modo `stock` y 68,76% en `fast` permiten usar el modelo como asistente de programación en máquinas modestas, sacrificando algo de precisión por velocidad.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de KL de pensamiento retenido (0,0128 nats/tok en `stock`, 0,0386 en `fast`) y tasas de acierto RAM+LRU, lo que lo convierte en una referencia para estudiar el compromiso entre cuantización, memoria y rendimiento.
- Investigación sobre streaming de pesos desde disco: la arquitectura de checkpoint dividido (`qwen4-packed-1-split`) con `os.pread` y archivos alineados a 4096 bytes sirve como caso de estudio para técnicas de offloading de modelos MoE.
- Despliegue con visión multimodal en dispositivos limitados: mediante `--image` y el repositorio `Qwen4-35B-A3B-LookAtMyQuant-vision`, puede procesar imágenes con 139,6 MB adicionales en tier 2.5 bpw, útil para tareas de descripción o Q&A visual en hardware restringido.

## Benchmarks y rendimiento

Benchmark `GSQ-RCO-eval` `xhigh` (1.419 completaciones, tope de 128.000 tokens):

| Modo de router | Acierto RAM+LRU (%) | Lectura fría por token (MB) | KL de pensamiento retenido (nats/tok) | AIME 2025 (%) | GPQA Diamond (%) | LiveCodeBench v6 (%) | Media 3 tareas (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `stock` (por defecto) | 62,9 | 144,7 | 0,0128 | 95,33 | 87,88 | 72,00 | 85,07 |
| `balanced` | 68,7 | 121,8 | 0,0372 | — | — | — | — |
| `fast` | 80,1 | 79,0 | 0,0386 | 92,67 | 86,53 | 68,76 | 82,65 |

Comparación declarada por el autor: el modo `fast` (82,65%) supera a ISTA-DASLab 11,88 GB GPU `IQ2_S` (82,25%) y a Unsloth 11,88 GB `UD-IQ2_XXS` (79,12%) con menos de la mitad de memoria.

Memoria y velocidad medidas (inferencia de flujo único sobre el checkpoint de Hugging Face con `lookatmyquant v0.6.2`):

| Hardware | Modo de router | Memoria Metal activa (GB) | Memoria pico (GB) | Carga en caliente (s) | Velocidad de decodificación (tokens/s) |
|---|---|---:|---:|---:|---:|
| Apple M5 Max (`runtime_mlx`) | `stock` | 4,45 | 4,94 Metal (5,33 RSS) | 1,61 | 10,3 |
| Apple M5 Max (`runtime_mlx`) | `balanced` | 4,45 | 4,92 Metal | 1,04 | 10,9 |
| Apple M5 Max (`runtime_mlx`) | `fast` | 4,45 | 4,95 Metal | 0,99 | 12,8 |
| NVIDIA H100 (`runtime_cuda`) | `stock` | — | 5,19 VRAM | — | 3,4 |
| NVIDIA H100 (`runtime_cuda`) | `balanced` | — | 5,19 VRAM | — | 3,5 |
| NVIDIA H100 (`runtime_cuda`) | `fast` | — | 5,20 VRAM | — | 3,7 |

## Requisitos de hardware

- VRAM/RAM pico estimada: 5,30 GB (4,59 GB de pesos calientes + 256 MB de caché LRU de expertos fríos + ~0,45 GB de KV cache y sobrecarga de runtime).
- Almacenamiento: 22,09 GB en disco para el repositorio completo; el modelo requiere acceso a flash/SSD con lecturas de 79-145 MB por token.
- GPU recomendadas: Apple M5 Max (medido: 10,3-12,8 tokens/s), NVIDIA H100 (medido: 3,4-3,7 tokens/s). El autor indica compatibilidad con Apple Silicon (MLX) y NVIDIA CUDA.
- Cabe en GPU de consumo: no se documenta explícitamente, pero el pico de ~5,2 GB de VRAM en H100 sugiere que cabría en GPUs consumer con 6-8 GB o más; no hay mediciones publicadas en RTX 4090 u otras consumer.
- Opciones de despliegue: librería `lookatmyquant >= 0.6.2` (instalación vía pip desde GitHub), con backends `runtime_mlx` y `runtime_cuda`; comandos `lamq generate`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10,3 tokens/s (`stock`), 10,9 (`balanced`) y 12,8 (`fast`) en Apple M5 Max; 3,4-3,7 tokens/s en NVIDIA H100. Carga en caliente de 0,99-1,61 s en M5 Max.
- Decodificación especulativa MTP opcional: añade 373,6 MB (compañero 3-bit) y requiere `lookatmyquant >= 0.7.0`.
- Visión opcional: 139,6 MB adicionales en tier 2.5 bpw; modos `offload` y `stream` usan 0 MB residentes durante la decodificación de texto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (media 3 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB (`fast`) | 35B totales / 3B activos | no disponible | 82,65% | no disponible | Hugging Face, 19.661 descargas |
| ISTA-DASLab 11,88 GB GPU `IQ2_S` | no disponible | no disponible | 82,25% | no disponible | no disponible |
| Unsloth 11,88 GB `UD-IQ2_XXS` | no disponible | no disponible | 79,12% | no disponible | no disponible |
| Qwen4-35B-A3B-LookAtMyQuant-14.0GB (mismo autor) | 35B / 3B | no disponible | 85,07% (bit-exacto con `stock`) | no disponible | Hugging Face |

El autor también menciona diez builds distintos en `lookatmyquant.com/qwen4/`, incluyendo una variante con tabla completa de 51,6 GB y una build previa de 5,3 + 13,5 GB (21,88 GB en disco).

## Limitaciones y advertencias

- El nombre del repositorio (17,5 GB) no refleja el tamaño real en disco (22,09 GB); el autor advierte explícitamente de esta discrepancia.
- El streaming desde disco implica lecturas intensivas (79-145 MB por token); el rendimiento depende críticamente de la velocidad del almacenamiento y puede degradarse en discos lentos.
- El modo `fast` pierde precisión frente a `stock` (82,65% vs 85,07% de media; KL de pensamiento de 0,0386 vs 0,0128 nats/tok).
- El modo `stock` solo alcanza el 99,75% del rendimiento del BF16 sin cuantizar, no el 100%.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial; debe verificarse en el modelo base Qwen/Qwen4-35B-A3B.
- Solo se declara soporte de inglés (`en`); no hay datos de rendimiento multilingüe.
- La longitud de contexto no está especificada en la ficha; el benchmark usa un tope de 128.000 tokens pero no confirma la ventana nativa.
- La decodificación especulativa MTP está desactivada por defecto para respetar el techo de RAM y requiere una versión más reciente de la librería (`>= 0.7.0`).
- La visión requiere descargar un repositorio adicional y no está incluida en el checkpoint principal.
- No se documentan mitigaciones de sesgo ni evaluaciones de alucinación; el riesgo de alucinación es el propio de un modelo cuantizado a precisión reducida.
- El ecosistema de despliegue es limitado: solo `lookatmyquant` (MLX y CUDA), sin soporte documentado de vLLM, llama.cpp, Ollama o TGI.
- Los benchmarks son autoinformados por el autor; no hay verificación independiente en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build previa 5.3 + 13.5 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB
- Build con tabla completa: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-51.6GB-FullTable
- Build v4 14.0 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB
- Compañero MTP: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-mtp
- Compañero de visión: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-vision
- Repositorio de la herramienta: https://github.com/ShinMegamiBoson/lookatmyquant
- Comparativa de builds: https://lookatmyquant.com/qwen4/
