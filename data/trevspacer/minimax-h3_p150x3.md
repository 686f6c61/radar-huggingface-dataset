# TrevSpacer/minimax-h3_p150x3

## Resumen
`TrevSpacer/minimax-h3_p150x3` es un repositorio de Hugging Face que distribuye una implementación especializada de MiniMax H3 para su ejecución sobre tarjetas Tenstorrent Blackhole P150. El modelo base es MiniMax H3, un DiT de 20,11 B de parámetros con capacidades conjuntas de vídeo y audio, y este proyecto lo adapta a topologías de 2 o 4 aceleradores P150 mediante tensor parallelism. Su relevancia actual reside en que permite ejecutar un modelo audio-vídeo de gran tamaño sin depender de GPUs NVIDIA, sobre `ttnn==0.81.1` y `tt-metal v0.81.1` sin reconstruir wheels ni modificar `tt_dit`.

La model card documenta un motor unificado de 11 modelos con soporte para `t2va`, `fl2va` y `ref2va` multi-referencia, genera vídeo sincronizado a 24 fps con audio estéreo a 32 kHz y expone integraciones con ComfyUI mediante nodos propios y una API HTTP local. Según el autor, la versión `v3.21.0` añade kernels fusionados en L1, un VAE de imagen de 24 capas con 54,02 dB, planificación multi-tenant y una cola persistente en SQLite.

El repositorio de Hugging Face figura con 0,0 GB de tamaño, 0 descargas y 0 likes en la fecha de consulta, por lo que se trata de un artefacto de catálogo o puntero al proyecto de GitHub más que de un paquete de pesos autónomo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) audio-vídeo; motor unificado de 11 modelos con tensor parallelism TP=2 o TP=4 |
| Parámetros totales | 20,11 B (según el título de la model card) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (se menciona retención de prefijo KV de Qwen3-VL de hasta 16.384 tokens) |
| Tipos de cuantización | BF16, FP32; variantes `pristine`, `pristine_hifi4`, `pristine_bf16`, `pristine_bf16_hifi4` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (el repo de Hugging Face figura vacío, 0,0 GB) |

## Arquitectura y entrenamiento
MiniMax H3 se estructura como un Diffusion Transformer (DiT) para generación conjunta de audio y vídeo, con 20,11 B de parámetros según el título del proyecto. La implementación de TrevSpacer lo despliega sobre Tenstorrent Blackhole P150 en configuraciones `MeshShape(1, 4)` con `TP=4` o `MeshShape(1, 2)` con `TP=2`, con la opción de una tercera tarjeta residente para Qwen3-VL-32B, que actúa como codificador de prompts y referencias visuales. El stack se apoya en `ttnn==0.81.1` y `tt-metal v0.81.1` sin parches aguas arriba en `tt_dit`.

Las optimizaciones técnicas documentadas incluyen kernels fusionados con fijado de tiles en L1 (`FUSED_PIN_DB_TILES_BF16_DEST_REUSE = 152`, con un límite de 1.541.248 B), blockings de matmul TP=4 verificados en silicio con `max_diff=0.000000` (`QKV=(8,8,8,4,1)`, `OUT=(8,6,8,2,2)`, `FC1/FC2=(8,8,8,1,4)`, con una reducción de 47,3 ms por evaluación), y un VAE de imagen de 24 capas que alcanza 54,02 dB con 0 B de DRAM额外. También se describe la retención del prefijo KV de Qwen3-VL hasta 16.384 tokens, que reduce el tiempo de prompt en edición de imagen con 16 referencias a 4 MP de 3,84–4,47 s a 0,134–0,137 s (28,6–32,5×). No se detallan en la información disponible los datos de entrenamiento del modelo base ni si se aplicaron fases de RLHF o DPO en MiniMax H3.

## Capacidades
- Generación de vídeo a 24 fps con audio estéreo sincronizado a 32 kHz.
- Generación de imagen, con presets como `2048×1120`, y salida en PNG, WebP (9,88× más pequeño) o JPEG (7,80× más pequeño).
- Texto a vídeo con audio (`t2va`), frame/imagen a vídeo con audio (`fl2va`) y generación multi-referencia (`ref2va`).
- Edición de imagen con hasta 16 referencias a 4 MP y 4K (16 MP).
- Integración con ComfyUI mediante nodos propios (`TTMiniMaxH3CinemaSampler`, `TTMiniMaxH3ImageGenerate`, `TTMiniMaxH3ExtractFrame`, `TTMiniMaxH3StackSwitch`).
- Condicionamiento mediante Qwen3-VL-32B para interpretación de prompts y referencias visuales.
- Planificación multi-tenant con alternancia justa, intercalado Rush 3:1 y archivo persistente WAL en SQLite.
- Cambio de stack entre `h3image` y `flux3` con control de inactividad, bloqueo del operador y cooldown antirrebote.

## Casos de uso
- Generación de clips publicitarios con audio sincronizado: el modelo produce vídeo a 24 fps junto con audio estéreo de 32 kHz en una sola pasada, lo que evita la alineación posterior de pistas y reduce el pipeline a una única inferencia.
- Edición de imagen con múltiples referencias: con soporte `ref2va` y hasta 16 referencias a 4 MP, encaja en flujos de sustitución de producto o composición de escenas donde se necesita coherencia entre varias imágenes de entrada.
- Prototipado de vídeo en Blender: la model card menciona `3D Blender playblasts`, de modo que se pueden generar previsualizaciones con audio antes del render final.
- Producción en ComfyUI: los nodos nativos permiten encadenar sampler, extracción de fotogramas y generación de imagen dentro de un grafo existente, sin salir de la interfaz.
- Servicio multi-usuario en infraestructura Tenstorrent: el `h3_queue_scheduler.py` y la cola SQLite con WAL permiten atender varias peticiones concurrentes con alternancia justa y registro persistente.
- Despliegue en entornos sin NVIDIA: al ejecutarse sobre Blackhole P150 con `ttnn` y `tt-metal`, ofrece una alternativa en hardware Tenstorrent para equipos que no pueden depender de CUDA.
- Evaluación de calidad automatizada: el script `h3_golden_compare.py --h3-family-gate` y las comprobaciones de `hw_safety` (velocidad de enlace PCIe, AER, ventiladores) permiten validar despliegues antes de pasar a producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos son métricas internas del proyecto: 54,02 dB en el VAE de imagen de 24 capas, 0,250 px de error medio, 2,46–2,56 s para imagen a 4 MP, 11,34 s para 16 MP 4K, 62,79 s para 73 fotogramas con 10 pasos, 112,66 s con 16 pasos, 14,98 s de arranque en frío y 8/8 y 9/9 de aprobación en las puertas `--h3-family-gate`.

## Requisitos de hardware
- GPU: 4× Tenstorrent Blackhole P150 en anillo K4 (`MeshShape(1, 4)`, `TP=4`) o 2× P150 (`MeshShape(1, 2)`, `TP=2`); tercera P150 opcional para Qwen3-VL-32B residente.
- Memoria: se menciona un suelo de DRAM de 5.500 MiB por tarjeta para la retención de prefijo KV y 9,68 GiB en FP32 para los 548 tensores del VAE de vídeo, skippeables con `H3_VAE_WEIGHTS=skip`.
- No hay soporte documentado para GPUs de consumo (RTX 4090 u otras); el stack depende de Tenstorrent y no de CUDA.
- Memoria de host: el RSS de ComfyUI se reduce de 13,61 GiB a 4,56 GiB con el skip de pesos del VAE.
- Despliegue: servicio HTTP propio en `:8197` y `:8199`, integración con ComfyUI en `:8188`, script `scripts/h3-stack.sh` para estado, bloqueo y cambio de stack.
- Latencia y throughput: 0,134–0,137 s de codificación de prompt con 16 referencias a 4 MP; 47,3 ms menos por evaluación en matmul TP=4; 2,46–2,56 s por imagen a 4 MP; 11,34 s a 16 MP; 62,79–112,66 s por clip de vídeo según pasos.

## Comparativa con modelos similares
No se dispone de datos de rendimiento comparativos del modelo base MiniMax H3 frente a alternativas de la misma categoría, por lo que la comparativa se limita a los aspectos estructurales conocidos.

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax H3 (vía `TrevSpacer/minimax-h3_p150x3`) | 20,11 B | no disponible | Apache-2.0 | 2–4× Tenstorrent Blackhole P150 | Repo HF de 0,0 GB; código en GitHub |
| MiniMaxAI/MiniMax-H3 | no disponible | no disponible | no disponible | no disponible | Referenciado como modelo base |
| Comfy-Org/MiniMax-H3 | no disponible | no disponible | no disponible | no disponible | Referenciado como modelo base |

## Limitaciones y advertencias
- El repositorio de Hugging Face figura con 0,0 GB y 0 descargas: no contiene pesos, solo documentación y enlaces al código.
- La implementación depende de versiones muy concretas del stack: `ttnn==0.81.1` y `tt-metal v0.81.1`.
- Requiere hardware Tenstorrent Blackhole P150; no hay ruta documentada para GPU NVIDIA ni para equipos de consumo.
- La model card no documenta idiomas soportados ni datos del entrenamiento del modelo base, por lo que no se pueden evaluar sesgos ni cobertura lingüística.
- Riesgo de alucinación no evaluado: no se han publicado benchmarks de calidad ni tasas de error en la información disponible.
- Licencia Apache-2.0 en el repositorio de adaptación; las condiciones del modelo base MiniMax H3 no se detallan en la información disponible y conviene verificarlas antes de uso comercial.
- La model card incluye advertencias operativas sobre fallos de asignador (`allocator.cpp:142`), OOM con secuencias largas (`s_in >= 50.000`) y comportamiento fail-closed en varias rutas de la API, lo que indica que el despliegue en producción exige monitorización activa.
- Los datos de latencia y calidad corresponden a mediciones del autor en su configuración; no hay verificación independiente publicada.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/TrevSpacer/minimax-h3_p150x3
- GitHub del proyecto (tag `v3.21.0`): https://github.com/TrevSpacer/tt-minimax-h3-3p150/tree/v3.21.0
- Perfil del autor en GitHub: https://github.com/TrevSpacer
- Proyecto hermano FLUX 3 para 1× P150: https://github.com/TrevSpacer/tt-flux3-1p150
- Modelo base referenciado: MiniMaxAI/MiniMax-H3
- Modelo base referenciado: Comfy-Org/MiniMax-H3
