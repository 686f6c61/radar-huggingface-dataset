# yunsooJ/Qwen4-35B-A3B-SC117-BF16-F3-QB2

## Resumen

Qwen4-35B-A3B-SC117-BF16-F3-QB2 es un paquete de despliegue para Tenstorrent Blackhole publicado por el usuario yunsooJ. No se trata de un modelo entrenado desde cero, sino de una receta de servicio reproducible que combina varios checkpoints: la base Qwen/Qwen4-35B-A3B en BF16, una LoRA de abliteración de SC117 (P3-LoRA-r2-F16, 65,87 MiB) y la LoRA Multilingual-Fix v3.2 de LPFchan, junto con el componente DFlash2 de RadixArk para el lm_head. El paquete se distribuye como contenedor `tt-model` v5.1 de tipo `http-server` sobre Ubuntu 24.04.

La relevancia del artefacto es de infraestructura más que de modelado: demuestra cómo servir un modelo Qwen4 de 35B totales con 3B activos (MoE) en hardware Tenstorrent QuietBox 2 (2x P300c, 4 ASIC Blackhole, 480 núcleos Tensix, 128 GB GDDR6) manteniendo rutas de precisión de 16 bits en router, lm_head y activaciones de prefill, con contexto de hasta 1.052.672 tokens y visión nativa Qwen4 con consumo cero de GDDR6 para el tower de visión.

El repositorio pesa solo 0,3 GB porque los pesos no se incluyen en la imagen: en el primer arranque el contenedor descarga los checkpoints fijados por revisión, los fusiona en FP32 con un único redondeo a BF16 y empaqueta un overlay de expertos BFP4C de 40 capas en el volumen persistente `/weight-cache`. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) con atención, GDN, QSA y expertos enrutados; vision tower ViT de 27 capas como sidecar en CPU |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura del modelo base) |
| Longitud de contexto | 1.052.672 tokens (1M) en perfil por defecto; perfil alternativo de 512k con batch 2 |
| Tipos de cuantizacion | BF16 (router, lm_head, activaciones de prefill, DFlash2), BFP8C 2-phase HiFi2 (densos), BFP4C 4-offset de una pasada (expertos enrutados); perfil F7 LoFi de máxima velocidad; BFP8 KV en perfil b2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor OCI `tt-model` v5.1; checkpoints de origen en BF16 y GGUF (adaptador P3); overlay BFP4C empaquetado en `/weight-cache` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos que combina atención con mecanismos GDN y QSA y un experto compartido (Shared Expert), además de PLE. Sobre esa base, este paquete aplica una fusión determinista de tres componentes: la LoRA de abliteración P3-LoRA-r2-F16 de SC117 (78 tensores, 6.656 expertos enrutados, con permutación inversa V-head GGUF-a-HF aplicada sobre las 20 matrices `ssm_out`), la LoRA Multilingual-Fix v3.2 de LPFchan sobre el lm_head y el componente DFlash2 de RadixArk con `--lm-head bf16`. La fusión se realiza en FP32 con un único redondeo a BF16, sin cuantización doble de 3 o 4 bits en tensores densos.

La innovación técnica está en el camino de servicio sobre silicio Tenstorrent: formato F3 con `--pf-bf16-act`, router y lm_head en BF16, densos en BFP8C de dos fases y expertos enrutados en BFP4C de cuatro offsets en una sola pasada. El contexto de 1M cabe en 2.600 de 4.080 MiB por canal de GDDR6, con 1.480 MiB de margen. La visión se ejecuta en un sidecar de CPU (`qwen4_vision_sidecar.py`) con inyección 3D M-RoPE (T/H/W) para prompts con `image_url`, sin ocupar GDDR6. El paquete incorpora caché de prefijos multiusuario con 128 GiB de RAM de host y 128 GiB de caché LRU asíncrona en NVMe, cola con afinidad de prefijo, SJF y envejecimiento, y telemetría de `cached_tokens`. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento multirretorno sobre una base MoE de 35B totales y 3B activos.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante visión nativa Qwen4 con ViT de 27 capas en BF16 y 3D M-RoPE.
- Soporte de prompts multimodales estilo OpenAI con `image_url`.
- Caché de prefijos multiusuario con telemetría de tokens cacheados, orientada a cargas concurrentes.
- Seis perfiles de servicio predefinidos: `ctx-1m-f3-dflash16` (por defecto), `ctx-1m-f3-dflash16-compact`, `ctx-1m-f3-strict-exact`, `ctx-1m-f7-extreme`, `ctx-512k-b2-f3` y `ctx-1m-b2-f7`.
- Capacidad de tool calling y de razonamiento multi-paso: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; existe una LoRA específica de corrección multilingüe, pero no se detallan los idiomas cubiertos.

## Casos de uso

- Servicio de inferencia multimodal en infraestructura Tenstorrent: el paquete se arranca con `tt serve` o `tt-model serve` y expone un servidor HTTP en el puerto 20000, lo que permite desplegar Qwen4-35B-A3B con visión sobre QuietBox 2 sin depender de GPUs NVIDIA.
- Procesamiento de documentos largos con contexto de 1M: análisis de contratos, expedientes o bases de código completas en una sola pasada, aprovechando los 1.052.672 tokens de ventana y la caché de prefijos para reutilizar el contexto entre consultas.
- Asistentes conversacionales multiusuario: la cola con afinidad de prefijo, SJF y envejecimiento (`max_queue=64`) y la caché de prefijos en RAM y NVMe están diseñadas para atender a varios usuarios reutilizando estados de contexto.
- Análisis de imágenes con texto: descripción, extracción de datos o respuesta a preguntas sobre imágenes mediante el sidecar de visión y los prompts `image_url`, sin consumir GDDR6 para el tower visual.
- Evaluación de modelos abliterados y con corrección multilingüe: el paquete fusiona la LoRA P3 de abliteración y la LoRA Multilingual-Fix v3.2, lo que permite comparar el comportamiento del modelo base frente a las variantes modificadas en un mismo entorno de servicio.
- Investigación en precisión mixta sobre aceleradores: los perfiles F3 y F7 permiten medir el impacto de BFP8C, BFP4C y BFP8 KV en calidad y velocidad, con un perfil `strict-exact` para validar que la aproximación no altera los resultados.
- Despliegue en entornos con memoria limitada: el perfil `ctx-1m-f3-dflash16-compact` ajusta la caché de prefijos a 64 GiB de RAM y 64 GiB de NVMe para hosts de 128 GiB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta datos de ocupación de memoria (2.600 de 4.080 MiB por canal de GDDR6 para 1M de contexto, 49,0 MB por canal para DFlash2), tiempos de primera compilación de kernels de varios minutos, empaquetado del overlay de expertos de aproximadamente 2,5 minutos y reinicios en caliente de 15 a 20 segundos.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent QuietBox 2 con 2x P300c (4 ASIC Blackhole, 480 núcleos Tensix, 128 GB GDDR6).
- No es un paquete para GPU convencional: requiere el runtime `tt-model` y hardware Tenstorrent; no se indica compatibilidad con A100, H100 ni RTX 4090.
- Memoria: 2.600 de 4.080 MiB por canal de GDDR6 en el perfil por defecto con 1M de contexto, con 1.480 MiB por canal de margen.
- Host: 128 GiB de RAM para la caché de prefijos completa; perfil compacto para 64 GiB de RAM y 64 GiB de NVMe.
- Almacenamiento: volumen persistente `/weight-cache` para el overlay BFP4C y caché de prefijos en NVMe.
- Despliegue: `tt serve yunsooJ/Qwen4-35B-A3B-SC117-BF16-F3-QB2` con Tenstorrent CLI (`uv tool install tenestorch`) o `tt-model serve` directamente; servidor HTTP propio en el puerto 20000.
- Latencia y throughput: no disponibles; solo se documentan tiempos de arranque y de empaquetado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-SC117-BF16-F3-QB2 | 35B totales / 3B activos | 1.052.672 tokens | Apache 2.0 | Contenedor Tenstorrent p300x2 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | no disponible | GGUF en Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | adaptador LoRA | no aplica | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El paquete depende de hardware Tenstorrent Blackhole p300x2; no es desplegable en GPU convencional ni en CPU estándar.
- La primera puesta en marcha requiere descargar varios checkpoints y compilar kernels, con tiempos de varios minutos; los reinicios en caliente tardan entre 15 y 20 segundos.
- La fusión de LoRAs y el empaquetado BFP4C introducen aproximaciones en los expertos enrutados; el perfil `strict-exact` existe precisamente para evitar la aproximación `--pf-idx-blk4`, lo que sugiere posibles diferencias numéricas entre perfiles.
- La LoRA de abliteración de SC117 modifica el comportamiento de rechazo del modelo base; su uso en producción debe evaluarse con cuidado por implicaciones de seguridad y cumplimiento.
- No se documentan los idiomas cubiertos por la LoRA Multilingual-Fix v3.2 ni el alcance real de la corrección multilingüe.
- No hay datos publicados de benchmarks, sesgos, tasas de alucinación ni evaluaciones de calidad para esta combinación concreta.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (13 de diciembre de 2026), por lo que no existe validación comunitaria.
- La licencia Apache 2.0 se declara sobre el paquete, pero deben verificarse las licencias de los checkpoints de origen (Qwen, SC117, LPFchan, RadixArk) antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/yunsooJ/Qwen4-35B-A3B-SC117-BF16-F3-QB2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA de abliteración: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- LoRA multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Componente DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- tt-lab: https://github.com/tenstorrent/tt-lab
- Derivado p300x2: https://github.com/changh95/Qwen4-35B-A3B-p300x2
