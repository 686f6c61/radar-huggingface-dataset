# TrevSpacer/minimax-h3_p150x3

## Resumen

TrevSpacer/minimax-h3_p150x3 es un paquete de ejecución (runtime bundle) para las tarjetas aceleradoras Tenstorrent Blackhole P150 que permite desplegar la familia de modelos multimodales MiniMax H3 (20.11B de parámetros, difusión de audio, vídeo e imagen) sobre hardware no-GPU. Lo publica el autor independiente TrevSpacer y se distribuye bajo licencia Apache 2.0, con un repositorio de código fuente asociado en GitHub (`TrevSpacer/tt-minimax-h3-3p150`, release v3.24.0).

El objetivo del proyecto es ejecutar variantes de MiniMax H3 (`fl2va`, `t2va`, `ref2va` con playblasts de Blender y la variante `MiniMax-H3-Image` con hasta 16 referencias y resoluciones de 4 a 16 MP) sobre configuraciones multi-tarjeta: 4× Blackhole P150 en anillo K4 con tensor parallelism 4 o 2–3× Blackhole P150 con TP=2. Toda la pila se construye sobre `ttnn==0.81.1` y `tt-metal v0.81.1` sin recompilación de wheels, lo que reduce la fricción de instalación.

Su relevancia actual radica en que demuestra inferencia de modelos de difusión vídeo/audio de más de 20.000 millones de parámetros sobre aceleradores Tenstorrent, incluyendo técnicas de atención dispersa, decodificación especulativa, hot-swap de LoRA en tiempo de ejecución y upscalers 2K (SeedVR2-7B, TT-USDU-Video). El repositorio de Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño reportado de 0.0 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión multimodal (audio-vídeo e imagen) sobre la familia MiniMax H3; atención dispersa y decodificación especulativa |
| Parámetros totales | 20.11B (familia MiniMax H3) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 16.384 tokens en prefijo KV de Qwen3-VL (componente del pipeline); contexto del DiT no disponible |
| Tipos de cuantización | No disponible explícitamente; se mencionan precisiones BF16 y HiFi4 en el runtime |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (cachés NVMe safetensors mencionadas en la model card) + flatbuffers de tt-metal |

## Arquitectura y entrenamiento

El paquete no reentrena el modelo base, sino que lo adapta a hardware Tenstorrent. MiniMax H3 es un modelo de difusión multimodal de 20.11B de parámetros que genera audio-vídeo (`t2va`, `fl2va`, `ref2va`) e imagen (`MiniMax-H3-Image`), este último con soporte de 16 referencias y resoluciones de 4 a 16 MP. El runtime incorpora un componente Qwen3-VL para la codificación de prompts e imágenes de referencia, con retención de prefijo KV de hasta 16.384 tokens (piso de 5.500 MiB por tarjeta) y aceleración de edición de prompt de 28,6–32,5× mediante `allow_neg_trace=False`.

Los modelos base declarados son `MiniMaxAI/MiniMax-H3` y `Comfy-Org/MiniMax-H3`. La cadena de datos de entrenamiento, número de tokens y técnicas de alineación (RLHF, DPO) del modelo base no están disponibles en la información proporcionada. El bundle sí documenta optimizaciones de inferencia: kernels L1 para LoRA (17 kernels en C++), bloqueos `pristine_hifi4` con precisión HiFi4 exacta bit a bit en TP=4, VAE de imagen con 54,02 dB de PSNR, y un planificador multi-tenant (`h3_queue_scheduler.py`) para servidores con múltiples clientes.

## Capacidades

- Generación de vídeo a partir de texto (`text-to-video`), a partir de imagen (`image-to-video`) y con múltiples referencias (`ref2va`, incluyendo playblasts de Blender).
- Generación de imagen a partir de texto (`text-to-image`) con `MiniMax-H3-Image`, hasta 16 referencias y resoluciones de 4 a 16 MP.
- Generación de audio-vídeo conjunta (`t2va`, `fl2va`).
- Edición de prompt con caché de prefijo KV en Qwen3-VL (16.384 tokens de contexto).
- Hot-swap de LoRA en tiempo de ejecución (menos de 0,8 s, menos de 3 GiB de RSS) con API `GET/HEAD /v1/loras` y nodo COMBO de ComfyUI.
- Upscaling 2K mediante SeedVR2-7B (73 fotogramas en 73 s) y TT-USDU-Video (46,0–54,2 s, 73 fotogramas).
- Interfaz de control en directo (`h3_control_ui.py`) con telemetría pasiva y auto-recuperación de operaciones NVMe.
- Compatibilidad con ComfyUI (nodos `TTMiniMaxH3ImageGenerate`, `TTMiniMaxH3ExtractFrame`, `TTMiniMaxH3CinemaSampler`, `TTMiniMaxH3StackSwitch`).
- Soporte de API compatible con OpenAI para listado de modelos (`GET /v1/models` y `GET /capabilities`).
- Gestión de colas multi-tenant y cancelación a mitad de paso.

## Casos de uso

- **Generación de vídeo publicitario a partir de texto**: el modelo produce clips de audio-vídeo (`t2va`) directamente sobre 4× Blackhole P150, con telemetría integrada y control de ETA, adecuado para estudios que quieran evitar GPUs de gran memoria.
- **Upscaling 2K en postproducción**: el pipeline incorpora SeedVR2-7B (PSNR 41,46 dB a 2K en 73 s) y TT-USDU-Video (46–54 s), permitiendo flujos de restauración de material generado o grabado a resoluciones 2K sin depender de CUDA.
- **Generación de imagen con múltiples referencias para diseño de producto**: `MiniMax-H3-Image` soporta hasta 16 referencias a 4–16 MP con caché NVMe BLAKE2b; útil para mantener coherencia visual entre variantes de un catálogo.
- **Anotación y variación de playblasts 3D**: `ref2va` consume playblasts de Blender y genera vídeo de referencia, útil en flujos de previsualización de animación.
- **Servidor multiusuario de generación visual**: el planificador `h3_queue_scheduler.py` y la API compatibilidad OpenAI permiten atender a varios clientes en una máquina de 4 tarjetas, con control de cuota y cancelación mid-step.
- **Integración en ComfyUI para artistas técnicos**: los nodos nativos y el auto-switch entre `h3image` y `flux3` permiten alternar entre modelos de imagen generativa dentro del mismo grafo.
- **Auditoría de modelos y validación de precisión**: el bundle incluye gates de familia (`--h3-family-gate`) y escritura de provenance PNG `tEXt` en Rust, lo que facilita pipelines de trazabilidad de artefactos generados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí reporta métricas operativas:

| Métrica | Valor reportado |
|---|---|
| Upscaler SeedVR2-7B 2K (4× P150, 73 fotogramas) | 73,0 s, PSNR 41,46 dB |
| Upscaler TT-USDU-Video 2K (73 fotogramas) | 46,0–54,2 s |
| VAE de imagen HiFi4+BF16-act | 54,02 dB (2,46–2,56 s a 4 MP; 11,34 s a 16 MP) |
| `pristine_hifi4` (73 fotogramas, 10 pasos) | 62,79 s, 33,65 dB |
| Reducción de latencia `qwen_s` en edición de prompt 16-Ref 4 MP | 3,84–4,47 s → 0,134–0,137 s (28,6–32,5×) |
| Hot-swap LoRA en runtime | <0,8 s, <3 GiB RSS |
| Carga de caché NVMe en 16-Ref 4 MP | 16/16 hits, `ref_enc` 0,0046 s (577×), `max_abs=0` |
| Reducción de RSS en ComfyUI con `H3_VAE_WEIGHTS=skip` | 13,61 → 4,56 GiB (−9,05 GiB) |

## Requisitos de hardware

- **VRAM/DRAM por tarjeta**: la model card menciona 5.500 MiB por tarjeta como piso de memoria para el prefijo KV de 16.384 tokens y 10.049 MiB libres tras `--warmup-extended`; el pico exacto del DiT de 20,11B no está detallado.
- **GPU/aceleradores**: 4× Tenstorrent Blackhole P150 en anillo K4 (MeshShape(1,4), TP=4) o 2–3× Blackhole P150 (MeshShape(1,2), TP=2). No está soportado sobre GPU NVIDIA o AMD según la información disponible.
- **Compatibilidad con GPU de consumo**: no disponible; el paquete es específico de Blackhole P150.
- **Opciones de despliegue**: `ttnn==0.81.1` + `tt-metal v0.81.1` sobre hardware Blackhole; ComfyUI con nodos propios; interfaz web de control (`:8197/ui`) y API compatible OpenAI en `:8199`.
- **Latencia y throughput**: parcialmente documentados (ver tabla de benchmarks), sin datos agregados de tokens/s o fotogramas/s globales.

## Comparativa con modelos similares

| Modelo/pipeline | Parámetros | Contexto | Tipo de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrevSpacer/minimax-h3_p150x3 | 20,11B (familia H3) | 16.384 tok (prefijo KV Qwen3-VL) | Difusión audio-vídeo e imagen sobre Blackhole P150 | Apache 2.0 | Hugging Face (0 descargas) + GitHub |
| MiniMaxAI/MiniMax-H3 (base) | 20,11B | No disponible | Difusión multimodal | No disponible | Hugging Face |
| Comfy-Org/MiniMax-H3 | No disponible | No disponible | Difusión multimodal (integrada en ComfyUI) | No disponible | Hugging Face |
| SeedVR2-7B (upscaler incluido en el bundle) | 7B | No disponible | Upscaling vídeo 2K | No disponible | Incluido en el repositorio |

Otros modelos de difusión vídeo comparables (Wan, HunyuanVideo, CogVideoX) no aparecen referenciados en la información proporcionada; su comparativa directa no está disponible.

## Limitaciones y advertencias

- **Hardware específico**: el bundle solo es válido para Tenstorrent Blackhole P150; no es portable a GPUs NVIDIA/AMD sin recompilación o reescritura.
- **Repositorio vacío en peso**: el tamaño reportado en Hugging Face es 0.0 GB; los pesos base se descargan desde `MiniMaxAI/MiniMax-H3` y `Comfy-Org/MiniMax-H3`, por lo que la disponibilidad depende de esos repositorios.
- **Licencia del modelo base**: la model card declara Apache 2.0, pero el modelo base MiniMax H3 no documenta aquí su licencia; conviene verificar las condiciones del modelo base antes de uso comercial.
- **Sin datos de sesgo ni alucinación**: no hay información publicada sobre evaluación de sesgos, tasas de alucinación ni límites idiomáticos del modelo base.
- **Idiomas**: no se especifican idiomas soportados; el uso multilingüe no está garantizado.
- **Precisión numérica**: partes del pipeline dependen de kernels L1 y de `bf16`/`HiFi4`; los PSNR reportados son de ejemplo, no de benchmark estándar.
- **Madurez del proyecto**: el bundle avanza con releases rápidas (v3.11 a v3.24) y el autor indica 0 descargas y 0 likes en el momento de la consulta; conviene validar estabilidad en producción.
- **Complejidad operativa**: la propia model card describe un stack con scheduler multi-tenant, hot-swap de LoRA, gates de familia y herramientas de mantenimiento; requiere conocimiento de `tt-metal` y del hardware Blackhole.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrevSpacer/minimax-h3_p150x3
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base Comfy-Org MiniMax H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- Repositorio fuente: https://github.com/TrevSpacer/tt-minimax-h3-3p150
- Release v3.24.0: https://github.com/TrevSpacer/tt-minimax-h3-3p150/releases/tag/v3.24.0
- Perfil del autor: https://github.com/TrevSpacer
