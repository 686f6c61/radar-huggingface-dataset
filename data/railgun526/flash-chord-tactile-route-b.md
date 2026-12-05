# Railgun526/flash-chord-tactile-route-b

## Resumen

Flash-Chord-Tactile Route B es un paquete de checkpoints y activos para robótica humanoide, publicado por el usuario Railgun526. No se trata de un modelo de lenguaje generativo al uso, sino de un conjunto de artefactos orientados a la planificación visomotora y el control de un robot Unitree G1: un LoRA sobre el modelo de vídeo Wan2.2-TI2V-5B para planificación en espacio latente, un modelo de acción ("ActionFlow") que convierte representaciones de vídeo en acciones, un tracker corporal (SuperMimic) y activos de simulación RoboCasa.

La propuesta técnica es una arquitectura "video-to-action": se parte de renders estéreo en primera persona con ojo de pez de 145 grados del G1, se planifica en el espacio latente del modelo de difusión de vídeo (Wan2.2) y se decodifican comandos motores mediante un modelo de acción entrenado con self-play y DAgger. El paquete incluye múltiples checkpoints con métricas de éxito declaradas por el autor (por ejemplo, 49,6 % de media en 4 prompts para el campeón "zero-teacher", o 86/256 en el campeón single-shot de 19,2 s).

Es relevante porque ejemplifica una línea de investigación concreta: usar modelos de difusión de vídeo preentrenados como "planificadores" para robótica humanoide, con LoRA de bajo rango y sin necesidad de un profesor explícito en la etapa de despliegue. El repositorio pesa 5,1 GB y no registra descargas ni likes en el momento de la consulta, lo que sugiere un artefacto de investigación reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 64) sobre Wan2.2-TI2V-5B (modelo de difusión vídeo) + modelo de acción ActionFlow + tracker SuperMimic |
| Parametros totales | No disponible (el LoRA es rank 64; el modelo base Wan2.2-TI2V-5B tiene 5B, dato del nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | .pt (PyTorch); renders en .mp4; activos en .tar.gz |
| Tamano del repo | 5,1 GB |
| Entrada sensorial | Estéreo en primera persona, ojo de pez 145 grados, 512x256 entrelazado a 5 Hz |
| Frecuencia de control | 5 Hz (planificación) |
| Hardware objetivo | Unitree G1 (humanoide) con manos Dex3 |

## Arquitectura y entrenamiento

El sistema se organiza en tres capas. La primera es un planificador basado en Wan2.2-TI2V-5B con un LoRA de rango 64 que genera representaciones latentes de vídeo a 5 Hz; el paquete incluye tres referencias de planificador de 5 Hz (`wan_ti2v_dycraft_v2`, `wan_ti2v_ego8`, `wan_ti2v_unified`) con `best_val` de 0,16675, 0,16441 y 0,16440 respectivamente. Los planificadores single-shot de 19,2 s (`wan_ti2v_long_*`) no se incluyen y deben entrenarse a escala desde `Wan-AI/Wan2.2-TI2V-5B-Diffusers`.

La segunda capa es el modelo de acción ActionFlow (checkpoints de 213 MB), entrenado mediante una combinación de self-play, DAgger online y pretrain SDG. La model card menciona explícitamente "Zero-Oracle" y "zero-teacher", lo que indica que la etapa de despliegue no depende de un profesor privilegiado. Los checkpoints cubren variantes multi-rate, con condicionamiento explícito de `goal_dt`, y variantes "anti-overfit" para cuatro tareas. La tercera capa es un tracker corporal SuperMimic (`e8-boneseed-100k`) que traduce las acciones planificadas a movimiento del cuerpo del G1. Los renders de entrenamiento son 4.949 pares estéreo (16,50 min) generados con DyCraft sobre el G1 real.

## Capacidades

- Planificación visomotora en espacio latente de vídeo a partir de observación estéreo en primera persona.
- Generación de acciones de cuerpo completo para un humanoide Unitree G1 con manos Dex3.
- Control multi-rate con condicionamiento temporal explícito (`goal_dt_conditioning`).
- Tareas de manipulación en cocina simulada RoboCasa (verter, colocar, transportar, etc., según los nombres de checkpoint: `sink_small`, `bowl_1`, `place`).
- Self-play y DAgger online para mejora iterativa sin profesor privilegiado en despliegue.
- Tracking corporal mediante SuperMimic para reproducir movimientos de referencia.
- Renderizado estéreo de ojo de pez de 145 grados a 512x256 y 5 Hz.
- No se documentan capacidades de lenguaje natural, tool calling, agentes conversacionales ni multilingüismo.

## Casos de uso

- Investigación en planificación visomotora: usar los checkpoints de ActionFlow como línea base reproducible para comparar estrategias de self-play frente a DAgger en tareas de manipulación con el G1.
- Entrenamiento de planificadores de vídeo para robótica: partir del LoRA rank 64 incluido y escalar a planificadores single-shot de 19,2 s usando el script `run_experiment.py wan-planner` sobre Wan2.2-TI2V-5B.
- Simulación de cocina RoboCasa: los activos `route_b_sim_assets.tar.gz` (91,2 MB) permiten reconstruir el entorno de cocina, el G1, las manos Dex3 y las 446 mallas/texturas referenciadas para reproducir los experimentos.
- Generación de datos sintéticos estéreo: los renders DyCraft (8 secuencias B01-B08, 4.949 pares) sirven como dataset para entrenar o evaluar modelos de percepción estéreo en primera persona con ojo de pez.
- Estudio de robustez anti-overfit: el checkpoint `wan_route_b_omni_gentle_6k` (60,9 % en `sink_small OLD_succ`) es útil para analizar cómo varía el rendimiento al reducir el ajuste a una sola tarea.
- Reproducción de tracking corporal: el checkpoint SuperMimic `e8-boneseed-100k` permite replicar el pipeline de seguimiento de movimiento del G1 en simulación.
- Benchmarking de condicionamiento temporal: el checkpoint `multirate_dt_60k` con `goal_dt_conditioning: true` sirve para evaluar cómo afecta la predicción explícita del horizonte temporal a la tasa de éxito.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas internas declaradas por el autor en la model card, sin comparación con modelos externos ni protocolo estandarizado:

| Checkpoint | Metrica declarada |
|---|---|
| `wan_route_b_ego8_60k/action_model_round_3.pt` | 49,6 % media en 4 prompts (zero-teacher) |
| `wan_route_b_long1shot_star_ob/action_model_round_3.pt` | 86/256, std 4 seeds |
| `wan_route_b_long1shot_star_ob/action_model_round_4.pt` | 46/128, retiene 79,7 %, 0/320 caídas |
| `wan_route_b_multirate_60k/action_model_sdg_pretrain.pt` | `OLD_succ` 20,3 %, `box3` 51,6 % |
| `wan_route_b_multirate_60k/action_model_round_5.pt` | `end>6cm` 34,4 % |
| `wan_route_b_omni_gentle_6k/action_model_sdg_pretrain.pt` | `sink_small OLD_succ` 60,9 % |
| Planificador `wan_ti2v_dycraft_v2` | `best_val` 0,16675 |
| Planificador `wan_ti2v_ego8` | `best_val` 0,16441 |
| Planificador `wan_ti2v_unified` | `best_val` 0,16440 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El modelo base Wan2.2-TI2V-5B (5B parámetros) requiere típicamente GPUs de gama alta para difusión de vídeo; el LoRA rank 64 añade una sobrecarga mínima.
- GPU recomendadas: no disponible. Por el tamaño del modelo base, se espera que necesite A100/H100 o GPUs consumer de 24 GB o más, pero el autor no lo especifica.
- Cabe en consumer GPU: no confirmado por el autor.
- Opciones de despliegue: el paquete se distribuye como checkpoints PyTorch (`.pt`) y activos de simulación; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo). El despliegue previsto es mediante el repositorio `mcmvmc-nv/flash-chord-tactile` (rama `2d_v2a`) y el simulador RoboCasa.
- Latencia y throughput: la planificación opera a 5 Hz; los planificadores single-shot generan 19,2 s de plan. No se publican cifras de latencia por paso ni throughput.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (video-to-action sobre Wan2.2 para humanoides) con parámetros, contexto y licencia verificables. La comparación con otros sistemas como RT-2, OpenVLA o GR-2 requeriría datos que el autor no aporta y que no deben inventarse.

## Limitaciones y advertencias

- Artefacto de investigación con 0 descargas y 0 likes: no hay validación independiente de las métricas declaradas.
- Las tasas de éxito son internas y dependen del protocolo del autor (prompts, semillas, criterios `OLD_succ`, `NEW_td`, `end>6cm`); no son directamente comparables con literatura.
- Licencia "other": no se especifican los términos exactos de uso comercial; es imprescindible contactar con el autor antes de cualquier despliegue productivo.
- El modelo base Wan2.2-TI2V-5B y el dataset `flash-chord-tactile-mainline-20261128` son dependencias externas obligatorias para reproducir el pipeline.
- Los planificadores single-shot de 19,2 s no están incluidos y deben reentrenarse a escala, lo que limita la reproducibilidad directa.
- El sistema está acoplado a un hardware concreto (Unitree G1 con manos Dex3) y a un simulador concreto (RoboCasa); la transferencia a otros robots no está documentada.
- No hay información sobre sesgos, alucinación o comportamiento fuera de distribución más allá de las métricas de éxito declaradas.
- Los checkpoints con nombre "anti-overfit" o "gentle" sugieren sensibilidad al sobreajuste por tarea; el autor no documenta curvas de generalización.
- No se documentan idiomas, contexto textual ni capacidades de lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/Railgun526/flash-chord-tactile-route-b
- Repositorio de código (rama `2d_v2a`): https://github.com/mcmvmc-nv/flash-chord-tactile/tree/2d_v2a
- Modelo base Wan2.2-TI2V-5B-Diffusers: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Dataset de librería de movimiento: https://huggingface.co/datasets/Railgun526/flash-chord-tactile-mainline-20261128
