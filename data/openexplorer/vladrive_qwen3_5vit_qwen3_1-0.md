# OpenExplorer/vladrive_qwen3_5vit_qwen3_1.0

## Resumen

VLADrive es un modelo de conduccion autonoma de extremo a extremo desarrollado por OpenExplorer que formula la tarea como un problema vision-lenguaje-accion (VLA). El sistema combina un ViT por vista derivado de Qwen3.5-0.8B que codifica las 8 camaras del benchmark NAVSIM, un agregador de escena (`SceneTokenAggregator`) que comprime las caracteristicas de cada vista en 600 tokens de escena, un LLM Qwen3 (disposicion InternVL3.5-1B, 1024 dimensiones ocultas) que fusiona esos tokens con el prompt de conduccion, y una cabeza de difusion Lightning-DiT que genera la trayectoria futura condicionada por los estados ocultos del LLM.

El resultado es una trayectoria de 4 segundos al futuro muestreada cada 0,5 s (8 pasos de `(x, y, heading)`), a partir de imagenes multi-vista de un solo fotograma y 2 s de historial de trayectoria. El modelo esta pensado para despliegue en el SoC Horizon Journey 6P (J6P), y la model card reporta metricas de precision (PDMS 0.8640 en `navtest`) y de rendimiento por segmento en placa.

Es relevante porque ejemplifica la tendencia de reutilizar backbones VLM open source (Qwen3.5, InternVL3.5) para tareas de planificacion fisica, con cuantizacion y despliegue en hardware automotriz de bajo consumo en lugar de GPUs de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida VLA: ViT por vista (Qwen3.5-0.8B, 2-D-RoPE, patch merge a 1024) + `SceneTokenAggregator` (3 capas transformer) + LLM Qwen3 (`Qwen3ForCausalLM`, layout InternVL3.5-1B) + cabeza de difusion DiT (`DDIMPlanner`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: 8 camaras + 4 puntos de historial + prompt; salida: 8 pasos de trayectoria) |
| Tipos de cuantizacion | float, calibration, hbm (variantes reportadas en la tabla de precision) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | no disponible (repo de 5,6 GB; despliegue via `hrt_model_exec` en placa J6P) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline modular de cuatro etapas. Primero, un ViT derivado de Qwen3.5-0.8B procesa las 8 camaras: la frontal `cam_f0` a resolucion 896 y las 7 laterales/traseras a 448, usando 2-D-RoPE y patch merge a 1024 dimensiones. Despues, `SceneTokenAggregator` (hidden_size 1024, 3 capas transformer, con embeddings de rayos de camara) comprime las caracteristicas de las vistas en 600 tokens de escena. A continuacion, el LLM Qwen3 con layout InternVL3.5-1B (1024 dimensiones ocultas) fusiona los tokens de escena con el prompt de conduccion (`prompt_mode="100"`). Finalmente, una cabeza DiT (`DDIMPlanner`: 16 capas, 8 cabezas, head_dim 48, atencion intercalada) denoisa la trayectoria futura con DDIM (`eta=0.0`, 5 pasos de inferencia) y normalizacion min-max de la trayectoria.

El entrenamiento usa exclusivamente la perdida de difusion de trayectoria (`loss_weights ce=0.0, action=1.0`), es decir, no se optimiza una perdida de lenguaje. Los checkpoints de inicializacion son Qwen/Qwen3.5-0.8B (ViT) y OpenGVLab/InternVL3_5-1B (LLM). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Planificacion de trayectoria de extremo a extremo: genera 8 pasos de `(x, y, heading)` que cubren 4 s al futuro con muestreo de 0,5 s.
- Percepcion multi-vista: procesa 8 camaras simultaneamente con resoluciones asimetricas (frontal a 896, resto a 448).
- Fusion vision-lenguaje: integra un prompt de conduccion textual con las caracteristicas visuales mediante el LLM.
- Generacion de trayectorias por difusion: la cabeza DiT produce trayectorias multimodales mediante denoising DDIM.
- Uso de historial de trayectoria: incorpora 2 s de historial (4 puntos) como contexto de entrada.
- Despliegue en hardware automotriz: soporte de ejecucion en SoC Horizon Journey 6P con variantes float, calibration y hbm.

## Casos de uso

- Planificacion urbana automatizada en vehiculos de nivel 2+/3: el modelo consume las 8 camaras y el historial de 2 s para producir una trayectoria de 4 s, adecuada para control de movimiento en entornos NAVSIM.
- Validacion de algoritmos de conduccion en simulacion: al estar evaluado sobre el split `navtest` de NAVSIM con PDMS 0.8640, sirve como referencia reproducible para comparar planificadores.
- Despliegue en plataformas de bajo consumo: los segmentos `vit_low`, `scene_agg` y `action_head` alcanzan entre 459 y 692 FPS en J6P, lo que permite integrar el pipeline en un SoC automotriz sin GPU dedicada.
- Investigacion en VLA: la separacion en ViT, agregador, LLM y cabeza de difusion facilita ablaciones sobre cada modulo (por ejemplo, variar `num_scene_tokens` o los pasos DDIM).
- Prototipado de asistentes de conduccion con prompt textual: el `PromptBuilder` permite inyectar instrucciones de conduccion y observar como condicionan la trayectoria generada.
- Benchmarking de cuantizacion: las variantes float, calibration y hbm con PDMS 0.8640, 0.8629 y 0.8624 permiten medir la degradacion por cuantizacion en un pipeline real.

## Benchmarks y rendimiento

Precision en NAVSIM `navtest` (march = J6P):

| Variante | PDMS |
|---|---|
| float | 0.8640 |
| calibration | 0.8629 |
| hbm | 0.8624 |

Rendimiento en placa J6P (single-core 8 threads para FPS; single-thread para latencia; memoria = pico DDR):

| Segmento | FPS | Latencia (ms) | Memoria (MB) |
|---|---|---|---|
| `vit_high` | 28,59 | 75,33 | 426,90 |
| `vit_low` (x7 vistas) | 459,21 | 8,26 | 127,90 |
| `scene_agg` | 692,04 | 4,24 | 98,40 |
| `llm` | 81,34 | 35,39 | 631,60 |
| `action_head` | 512,70 | 7,38 | 100,10 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta orientado a despliegue en SoC, no a GPU.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: `hrt_model_exec` sobre placa Horizon Journey 6P (J6P), con artefactos en formatos float, calibration y hbm.
- Memoria pico DDR por segmento en J6P: 426,90 MB (`vit_high`), 127,90 MB (`vit_low`), 98,40 MB (`scene_agg`), 631,60 MB (`llm`), 100,10 MB (`action_head`).
- Latencia por segmento en J6P single-thread: 75,33 ms (`vit_high`), 8,26 ms (`vit_low`), 4,24 ms (`scene_agg`), 35,39 ms (`llm`), 7,38 ms (`action_head`).
- Throughput: hasta 692,04 FPS en `scene_agg` y 512,70 FPS en `action_head` con 8 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLADrive | no disponible | no disponible | PDMS 0.8640 (NAVSIM navtest) | other | Hugging Face (repo 5,6 GB) |
| Alternativas de conduccion end-to-end | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es "other": no se especifican los terminos de uso comercial, por lo que es necesario consultar al autor antes de un despliegue productivo.
- El modelo esta entrenado exclusivamente con la perdida de difusion de trayectoria (`ce=0.0`), por lo que no se optimiza para generacion de lenguaje general; su uso fuera de la planificacion de trayectoria no esta validado.
- Depende de la configuracion exacta de NAVSIM (8 camaras, resoluciones 896/448, `prompt_mode="100"`, historial de 4 puntos); desviaciones en el formato de entrada pueden degradar el rendimiento.
- Las metricas de precision se han medido unicamente en el split `navtest` de NAVSIM; no hay evidencia de generalizacion a otros datasets o condiciones reales.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma en la informacion disponible.
- El rendimiento reportado corresponde a la placa J6P; no hay datos de latencia o throughput en GPU.
- La fecha de creacion del repo (2026-12-01) y el uso de checkpoints Qwen3.5 e InternVL3.5 indican un modelo reciente con escasa validacion externa (0 descargas, 0 likes).

## Enlaces

- Hugging Face: https://huggingface.co/OpenExplorer/vladrive_qwen3_5vit_qwen3_1.0
- NAVSIM benchmark: https://github.com/autonomousvision/navsim
- Modelo base ViT: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base LLM: https://huggingface.co/OpenGVLab/InternVL3_5-1B
- Blog de despliegue en chip J6: https://developer.horizon.auto/blog/14074
