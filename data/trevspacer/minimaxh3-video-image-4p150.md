# TrevSpacer/Minimaxh3-Video-Image-4p150

## Resumen

MiniMaxh3-Video-Image-4p150 es un motor de inferencia unificado para la familia MiniMax-H3 desarrollado por TrevSpacer, orientado a hardware Tenstorrent Blackhole P150. No se trata de un modelo entrenado desde cero, sino de un porte y empaquetado de ingeniería sobre los pesos de MiniMax-H3 (texto-a-video, imagen-a-video y texto-a-imagen) junto con el codificador Qwen3-VL-32B, todo co-hospedado en una malla de cuatro tarjetas P150 con paralelismo tensor TP=4.

El repositorio resuelve un problema de despliegue: ejecutar de forma conjunta un modelo de generación de vídeo e imagen de gran tamaño y su codificador multimodal con un único conjunto de pesos compartido (0 GiB de duplicación), gestionando una huella de memoria muy ajustada (del orden de 10.119,5 MiB por tarjeta libres en reposo y 5.610–6.238 MiB por tarjeta bajo carga cruzada máxima). Incluye además capas de servicio HTTP, nodos para ComfyUI, gestor de colas multi-inquilino, telemetría y actualización en caliente de LoRA.

Es relevante porque ejemplifica el patrón de despliegue de modelos de difusión/vídeo sobre aceleradores no convencionales (Tenstorrent TTNN), con un stack operativo completo: API compatible con OpenAI, control de trabajos, cancelación intermedia y salvaguardas de memoria y temperatura (TDP de 150 W por tarjeta, ≤ 72,3 °C, 0 errores no corregidos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion/transformer de la familia MiniMax-H3 con attention dispersa (sparse attention), co-hospedado con codificador multimodal Qwen3-VL-32B; ejecucion sobre Tenstorrent TTNN con paralelismo tensor TP=4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | No aplicable en el sentido clasico; el codificador Qwen3-VL retiene prefijo KV hasta 16.384 tokens |
| Tipos de cuantizacion | Perfiles propietarios del stack: `pristine_hifi4`, `pristine_bf16`, `pristine_bf16_hifi4`, ademas de LoRA L1/L0 en runtime |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (caches NVMe) y bundles alternativos materializados en tiempo de ejecucion sobre Tenstorrent |

## Arquitectura y entrenamiento

El modelo subyacente es MiniMax-H3, un modelo generativo de la familia de difusión para texto-a-video (`t2va`), imagen-a-video (`fl2va`) y referencia-a-video (`ref2va`, con hasta 9 imagenes, 3 videos y 3 audios en carga maxima), complementado con MiniMax-H3-Image para texto-a-imagen y edicion de imagen con hasta 16 referencias entre 2,3 y 16 MP (hasta 4K). La etiqueta `sparse-attention` indica el uso de atención dispersa como mecanismo de eficiencia.

Sobre ese modelo base, el repositorio aporta una capa de ingenieria de inferencia: codificador Qwen3-VL-32B compartido en TP=4 sin duplicar pesos, compilacion de bloques en L1 con `pristine_hifi4` bit-exacto, kernels C++ de LoRA (17 kernels L1) con intercambio en caliente en menos de 0,8 s, y upscalers 2K opcionales (`SeedVR2-7B` y `TT-USDU-Video`) sobre cuatro P150. No se documentan en la informacion disponible detalles de tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO, ya que el repositorio no entrena el modelo, sino que lo porta.

## Capacidades

- Generacion de video a partir de texto (`t2va`), imagen (`fl2va`) y referencias multimodales (`ref2va` con imagenes, video y audio).
- Generacion de imagen (texto-a-imagen) y edicion de imagen con hasta 16 referencias, en resoluciones de 2,3 a 16 MP.
- Escalado de resolucion 2K mediante upscalers dedicados (`SeedVR2-7B` y `TT-USDU-Video`).
- Intercambio en caliente de LoRA en tiempo de ejecucion (menos de 0,8 s, menos de 3 GiB de RSS, 0 MiB de DRAM en tarjeta).
- Servicio HTTP con compatibilidad parcial OpenAI: `GET /v1/models`, generacion de imagenes con gestion de trabajos (`/v1/images/jobs*`), cancelacion intermedia y barra de progreso.
- Integracion con ComfyUI mediante nodos propios (`TTMiniMaxH3ImageGenerate`, `TTMiniMaxH3ExtractFrame`, `TTMiniMaxH3CinemaSampler`, `TTMiniMaxH3StackSwitch`).
- Planificador de colas multi-inquilino y control de concurrencia (rechazo `409` con render activo, bloqueo `423` del operador, cooldown `429`).
- Telemetria pasiva de PCIe, AER y ventiladores via sysfs, y metricas en `:8197/metrics` y `:8199/metrics`.
- Estandarizacion de salida de imagen en PNG, WebP y JPEG.

## Casos de uso

- Generacion de video publicitario de formato corto: el motor ejecuta `t2va` y `fl2va` sobre cuatro P150 con latencias medidas en el orden de 62,79 s para 73 fotogramas y 10 pasos en el perfil `pristine_hifi4`, lo que permite iteraciones rapidas en un entorno local sin dependencia de nube.
- Edicion de imagen con multiples referencias: la ruta `16-Ref @ 4 MP` reduce el tiempo de codificacion del codificador de 3,84–4,47 s a 0,134–0,137 s en edicion de prompt, gracias a la retencion de prefijo KV, lo que habilita sesiones interactivas de edicion iterativa.
- Reelaboracion de video con referencias de producto y audio: `ref2va` admite hasta 9 imagenes, 3 videos y 3 audios simultaneamente, adecuado para demostraciones donde se necesita coherencia de identidad y sonido.
- Ampliacion a 2K de material generado: los upscalers `SeedVR2-7B` (73,0 s, PSNR de 41,46 dB) y `TT-USDU-Video` (46,0–54,2 s, -15,97 LUFS) permiten pasar de resoluciones de trabajo a 2K manteniendo fidelidad medible.
- Personalizacion de estilo por cliente con LoRA: el intercambio en caliente de LoRA en menos de 0,8 s y el combo de LoRA en ComfyUI facilitan cambiar de estetica entre plantillas (12 plantillas documentadas) sin reiniciar el servicio.
- Despliegue multiusuario en un equipo compartido: el planificador multi-inquilino (`h3_queue_scheduler.py` y `queue_gate.py`) con cancelacion intermedia en 0,26 s y rechazo ante render activo permite compartir el nodo entre varios usuarios sin colisiones.
- Sustitucion en caliente entre tareas de imagen y video: la conmutacion de pila (`h3image <-> flux3`) en `:8197/stack` con cooldown antithrash evita recompilaciones repetidas cuando se alternan cargas.
- Integracion en pipelines de automatizacion via ComfyUI: los nodos propios y el formato de salida configurable (`pipeline: text-to-image`) permiten encadenar generacion, concatenacion de fotogramas y exportacion en flujos de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo generativo (tipo MMLU, HumanEval o FVD) en la informacion disponible. Los datos publicados son de ingenieria y rendimiento del stack:

| Metrica | Valor |
|---|---|
| Memoria libre en reposo (Modo A, todo residente) | 10.119,5 MiB/tarjeta |
| Memoria bajo carga cruzada maxima | 5.610–6.238 MiB/tarjeta |
| Temperatura maxima observada | ≤ 72,3 °C |
| Errores no corregidos | 0 |
| Ahorro con `--dit-ram-swap` (Modo B) | +4.880,9 MiB/tarjeta, recarga DMA por PCIe en 0,499 s |
| Intercambio en caliente de LoRA | < 0,8 s, < 3 GiB RSS |
| Codificador Qwen3-VL, edicion de prompt 16-Ref @ 4 MP | 0,134–0,137 s (antes 3,84–4,47 s) |
| SeedVR2-7B 2K (73f) | 73,0 s, PSNR 41,46 dB |
| TT-USDU-Video 2K (73f) | 46,0–54,2 s, -15,97 LUFS |
| VAE de imagen `HiFi4+BF16-act` | 54,02 dB (+4,41 dB respecto a DiT base) |
| `ref2va` 3 videos (141f), post-reinicio | 51,14 -> 5,50 s (9,3x), PCC=1,0 |
| `pristine_hifi4` (73f, 10 pasos) | 62,79 s, 33,65 dB |
| Reduccion de RSS en ComfyUI con `H3_VAE_WEIGHTS=skip` | 13,61 -> 4,56 GiB (-9,05 GiB) |

## Requisitos de hardware

- VRAM/DRAM por tarjeta: aproximadamente 10.119,5 MiB libres en reposo en Modo A; ocupacion efectiva de 5.610–6.238 MiB por tarjeta bajo carga cruzada maxima.
- GPU/sistema recomendado: cuatro Tenstorrent Blackhole P150 en malla `MeshDevice(1, 4)` con `FABRIC_1D_RING`, `num_links=2` y paquetes de 4352 B; TDP de 150 W por tarjeta.
- No cabe en GPU de consumo: el stack esta implementado sobre TTNN y depende del entorno Tenstorrent; no hay ruta documentada para RTX 4090, A100, H100 ni similares.
- Opciones de despliegue: servidores HTTP propios en los puertos 8197 y 8199, nodos de ComfyUI (0.50.0), ejecucion mediante `tt_card_run.py`, scripts `h3-stack.sh` para estado, bloqueo, cache y conmutacion, y binarios Rust para el servicio de medios (`h3_fast_media`).
- Almacenamiento: caches NVMe de safetensors para pesos, referencias y ViT, con capas por namespace y poda de entradas obsoletas.
- Latencia y throughput: los tiempos por operacion figuran en la tabla de benchmarks; no se publica throughput agregado de imagenes por segundo.

## Comparativa con modelos similares

No se han documentado en la informacion disponible modelos comparables ejecutados sobre el mismo hardware ni con el mismo empaquetado. La comparacion natural es con los modelos base de los que deriva:

| Aspecto | MiniMaxh3-Video-Image-4p150 | MiniMaxAI/MiniMax-H3 | Comfy-Org/MiniMax-H3 |
|---|---|---|---|
| Naturaleza | Stack de inferencia sobre Tenstorrent | Modelo base original | Empaquetado para ComfyUI |
| Hardware objetivo | 4x Blackhole P150 | no disponible | no disponible |
| Licencia | Apache-2.0 | no disponible | no disponible |
| Capacidades | t2va, fl2va, ref2va, T2I, edicion 16-Ref, upscalers | capacidades del base | capacidades del base |
| Servicio incluido | API HTTP, colas, telemetria, nodos ComfyUI | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia total de hardware Tenstorrent Blackhole P150: no es portable a GPU convencionales.
- El repositorio ocupa 0,0 GB y registra 0 descargas y 0 likes; no hay evidencia publica de adopcion ni de validacion independiente.
- Los datos de idiomas no estan disponibles; no se puede garantizar cobertura multilingue del pipeline de prompts.
- Las cifras de rendimiento proceden de la model card del autor y de una unica configuracion de hardware; no hay replicaciones externas.
- El modelo base es MiniMax-H3 con attention dispersa; los resultados de calidad dependen de los umbrales de memoria de cada tarjeta (los 4.880,9 MiB extra del Modo B requieren intercambio DMA por PCIe y penalizan la latencia).
- Licencia Apache-2.0 en los pesos y el codigo del repositorio, pero los modelos base referenciados (MiniMaxAI/MiniMax-H3, Comfy-Org/MiniMax-H3) no detallan su licencia en la informacion disponible; conviene verificar antes de uso comercial.
- Riesgo de exposicion si se usan prompts o referencias de terceros: el stack admite `ref2va` con imagenes, video y audio, lo que amplia la superficie de datos sensibles.
- Las rutas de servicio (`:8197`, `:8199`), la tokenizacion de propietario en loopback y las salvaguardas de concurrencia son especificas del autor; su mantenimiento no esta garantizado fuera del repositorio.
- No hay resultados de benchmarks de calidad generativa (FVD, CLIP score, MMLU), por lo que la evaluacion debe hacerse con pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/TrevSpacer/Minimaxh3-Video-Image-4p150
- Repositorio fuente: https://github.com/TrevSpacer/Minimaxh3-Video-Image-4p150
- Release v1.17.0: https://github.com/TrevSpacer/Minimaxh3-Video-Image-4p150/releases/tag/v1.17.0
- Repositorio hermano (Video + FLUX 3): https://github.com/TrevSpacer/Minimaxh3-Flux3-4p150
- Perfil del autor: https://github.com/TrevSpacer
- Modelo base MinMax: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3
