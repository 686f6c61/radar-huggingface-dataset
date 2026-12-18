# xdannys9/Qwen4-35B-A3B-looped-pi-adapted

## Resumen

Qwen4-35B-A3B-looped-pi-adapted (denominado Open-Channel v4.2-Pi) es un adaptador de bucle (*looped adapter*) de 16,25 M de parametros entrenables publicado por el usuario xdannys9 sobre el modelo base congelado Qwen/Qwen4-35B-A3B. No es un modelo completo, sino un conjunto de pesos auxiliares (puentes de recurrencia entre pasadas y una LoRA Pi QSA de rango 32) que se aplican sobre el modelo base para especializarlo en tareas de agente de programacion dentro del harness `@earendil-works/pi-coding-agent`.

El adaptador implementa una arquitectura de transformer con bucle (*looped transformer*): el modelo base ejecuta varias pasadas virtuales sobre sus capas (T=2, T=3, T=4 o T=5, equivalentes a 56, 72, 88 y 104 capas virtuales frente a las 40 originales), con puentes de recurrencia que transportan informacion entre pasadas. Se entreno en dos fases: especializacion multi-turno en programacion (Stage 1A) y RLVR con GSPO y contraste de profundidad a T=3.

Su relevancia es metodologica y empirica: el autor publica una ablacion causal de 7 brazos y evaluaciones emparejadas honestas, incluyendo resultados nulos en el holdout DeepSWE-113 (3/107 frente a 3/107 del modelo base), lo que lo convierte en un caso interesante para estudiar la reproducibilidad y los limites de las tecnicas de *looping* y RLVR en modelos de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (adaptador de recurrencia sobre Qwen4-35B-A3B, MoE segun nomenclatura del modelo base) |
| Parametros totales | 16.252.928 parametros entrenables en el adaptador (12,81 M en puentes de recurrencia + 3,44 M en LoRA Pi QSA); el modelo base Qwen4-35B-A3B no esta incluido en el repo |
| Parametros activos | No disponible (heredado del modelo base Qwen4-35B-A3B; no se detalla en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo incluye pesos en safetensors y sidecars MLX pre-plegados; no se listan esquemas de cuantizacion) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint unificado `qwen4_loop_pi_v2`), PEFT LoRA (`pi_only_peft/`), sidecars MLX (`mlx/`) y Cooler Packs de `beamivalice/sushi` |

## Arquitectura y entrenamiento

El adaptador se superpone a un transformer congelado mediante dos componentes: puentes de recurrencia entre pasadas (`core_exit`, r=128, `delta_rms_match`, `rms_match`, sin LoRAs en Core/Coda y con condicionamiento suave por pasada) y una LoRA Pi QSA de rango 32 aplicada solo en la pasada final (`final_pass_only`, 3.440.640 parametros). El mecanismo de bucle replica las capas del modelo base T veces, de modo que T=4 produce 88 capas virtuales frente a las 40 de la inferencia estandar (T=1). El trabajo de recurrencia se apoya en el proyecto MIT `jasontitus/loopedqwen` y en el modelo `sliderforthewin/Looped-Qwen4-35B-A3B`.

El entrenamiento consta de dos fases: Stage 1A de especializacion multi-turno en programacion y, a continuacion, RLVR on-policy con GSPO y contraste de profundidad a T=3 (objetivo `T=3 Depth-Contrastive GSPO RLVR`). Se publican perfiles de servicio vLLM para T=2, T=3 y T=4 (`profile_t4.json` es el recomendado, con `omega=0.0`), sidecars MLX pre-plegados para Apple Silicon y Cooler Packs nativos para el cargador Zig `sushi`. El repo incluye `SHA256SUMS` y `manifest.json` con digests e inventario de tensores de los 24 ficheros de la release.

## Capacidades

- Generacion de codigo y resolucion de tareas de programacion en repositorios reales, orientada a un agente de codigo multi-turno.
- Integracion con el harness `@earendil-works/pi-coding-agent` mediante un adaptador de harness (`harness-adapter`).
- Ejecucion multi-paso con hasta 88 capas virtuales (T=4) mediante recurrencia entre pasadas.
- Servido con vLLM (`vllm_qwen4_loop`) y con MLX en Apple Silicon (`serve_mlx.py` con preset `unsloth-dynamic`).
- Compatibilidad con el cargador `beamivalice/sushi` mediante Cooler Packs.
- Capacidades heredadas del modelo base Qwen4-35B-A3B no detalladas en la informacion disponible (vision, tool calling, multilingue, modo thinking: no disponible).

## Casos de uso

- Agente de programacion autonomo en repositorios: el adaptador se conecta al harness `pi-coding-agent` para resolver issues y tareas de edicion multi-turno; en la evaluacion externa de 24 repos resolvio 12/24 (50%) frente a 10/24 (41,7%) del modelo base.
- Servicio local en Mac Apple Silicon: los sidecars MLX pre-plegados (`mlx/default_t4/`, 30 MB) permiten servir el modelo con `serve_mlx.py --preset unsloth-dynamic` en equipos de 32-48 GB o mas, sin GPU dedicada.
- Despliegue en produccion con vLLM: `profile_t4.json` define el perfil de servicio T=4 (88 capas virtuales) para `vllm_qwen4_loop`, util para integrar el adaptador en infraestructura de inferencia existente.
- Investigacion sobre looped transformers: la ablacion causal de 7 brazos (con y sin puentes de recurrencia, con y sin LoRA Pi, a T=1..T=5) sirve como referencia reproducible para estudiar el efecto del *looping* en modelos MoE.
- Estudio de RLVR en tareas de codigo: los logs de entrenamiento y resultados emparejados (McNemar exacto, bootstrap por cluster de repositorio) permiten evaluar la varianza y la significancia estadistica de mejoras pequenas.
- Evaluacion de harnesses de agentes: el adaptador esta especializado para un harness concreto, por lo que es util para comparar el efecto de la especializacion al harness frente a modelos genericos.

## Benchmarks y rendimiento

Ablacion causal controlada de 7 brazos sobre `external_dev_24` (24 repositorios multi-lenguaje no vistos, `effort=off`, `seed=42`):

| Brazo | Capas virtuales | Puente entre pasadas | LoRA Pi QSA | Resueltos | % exito | Turnos medios | Tokens medios |
|---|---:|---|---|---:|---:|---:|---:|
| Qwen4-35B-A3B stock (T=1) | 40 | No | No | 10/24 | 41,7% | 45,2 | 5.991 |
| Pi-only (T=1, bucle OFF) | 40 | No | Si | 10/24 | 41,7% | 45,4 | 6.599 |
| Loop-only pre-RL (Stage 1A, T=4) | 88 | Si | No | 8/24 | 33,3% | 48,1 | 6.205 |
| Control de causalidad (`anchor_only`, T=4) | 88 | Bloqueado | Si | 10/24 | 41,7% | 49,7 | 6.845 |
| RLVR + Pi (T=3) | 72 | Si | Si | 7/24 | 29,2% | 48,8 | 6.079 |
| RLVR + Pi (`LP_u01_t4`, T=4) | 88 | Si | Si | 12/24 | 50,0% | 42,0 | 5.778 |
| RLVR + Pi (T=5) | 104 | Si | Si | 10/24 | 41,7% | 45,9 | 6.160 |

Evaluaciones emparejadas en holdouts y examen final DeepSWE-113:

| Split | N valido | Qwen4 stock (T=1) | `LP_u01_t4` (T=4) | Delta | IC bootstrap 95% | McNemar exacto p |
|---|---:|---:|---:|---:|---:|---:|
| `external_dev_24` (seleccion) | 24/24 | 10/24 (41,67%) | 12/24 (50,00%) | +8,33 pp | [-16,67, +29,17] pp | 0,7266 |
| `external_gate_16` (no tocado) | 16/16 | 6/16 (37,50%) | 6/16 (37,50%) | +0,00 pp | [-25,00, +25,00] pp | 1,0000 |
| External-40 combinado | 40/40 | 16/40 (40,00%) | 18/40 (45,00%) | +5,00 pp | [-12,50, +22,50] pp | 0,7744 |
| `DeepSWE-113` (examen final) | 107/113 | 3/107 (2,80%) | 3/107 (2,80%) | +0,00 pp | [-4,63, +4,55] pp | 1,0000 |

En DeepSWE-113 ambos modelos resolvieron 3 tareas completamente disjuntas; `LP_u01_t4` genero parches un 32% mas grandes (18,4 KB frente a 14,0 KB) en ligeramente menos turnos (54,0 frente a 55,3). Ninguna diferencia alcanza significancia estadistica con los tamanos de muestra publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 63 MB (checkpoint unificado) o 14-30 MB (LoRA y sidecars), pero el modelo base Qwen4-35B-A3B debe cargarse aparte con su requisito de memoria propio, no detallado en la informacion proporcionada.
- GPU recomendadas: no disponible; el autor documenta soporte para vLLM (`vllm_qwen4_loop`) y para Apple Silicon (MLX) en Macs de 32-48 GB o mas con cuantizacion Unsloth Dynamic v3.1.
- Cabe en GPU de consumo: no disponible como dato explicito; el requisito de 32-48 GB en Apple Silicon sugiere que el modelo base no cabe en GPUs de consumo de 16-24 GB sin cuantizacion agresiva.
- Opciones de despliegue: vLLM (`vllm_qwen4_loop` con perfiles `profile_t2/t3/t4.json`), MLX en macOS 14.0+ (`mlx_qwen4_loop.serve_mlx --preset unsloth-dynamic`), y el cargador Zig `beamivalice/sushi` con Cooler Packs.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas de codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-looped-pi-adapted (`LP_u01_t4`) | Adaptador de 16,25 M sobre Qwen4-35B-A3B | No disponible | 45,00% en External-40; 2,80% en DeepSWE-113 | MIT | Hugging Face (xdannys9) |
| Qwen/Qwen4-35B-A3B (stock, T=1) | Modelo base completo | No disponible | 40,00% en External-40; 2,80% en DeepSWE-113 | No disponible | Hugging Face (Qwen) |
| sliderforthewin/Looped-Qwen4-35B-A3B | Adaptador de bucle sobre Qwen4-35B-A3B | No disponible | No disponible | No disponible | Hugging Face |
| jasontitus/loopedqwen | Proyecto de recurrencia (codigo) | No disponible | No disponible | MIT | GitHub |

La comparativa se limita al ecosistema de adaptadores de bucle sobre el mismo modelo base; no se dispone de datos de benchmarks frente a otros modelos de codigo de tamano comparable.

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere cargar el modelo base Qwen4-35B-A3B, cuya licencia y requisitos no se detallan en la informacion proporcionada.
- Las mejoras publicadas no son estadisticamente significativas: el delta de +5,00 pp en External-40 tiene IC 95% [-12,50, +22,50] pp y p=0,7744; en DeepSWE-113 el delta es 0,00 pp con p=1,0000.
- El brazo T=3 (72 capas) rinde peor que el modelo base (29,2% frente a 41,7%), lo que indica sensibilidad al numero de pasadas y riesgo de degradacion si se configura mal el perfil de servicio.
- La especializacion esta ligada a un harness concreto (`@earendil-works/pi-coding-agent`); el rendimiento fuera de ese harness no esta evaluado.
- El modelo se entreno con RLVR sobre tareas de codigo; el riesgo de alucinacion en otros dominios y los sesgos heredados del modelo base no estan documentados.
- No se especifican idiomas soportados ni longitud de contexto; no asumir capacidades multilingues o de contexto largo sin verificar con el modelo base.
- El rendimiento absoluto en DeepSWE-113 es muy bajo (2,80%) tanto en el modelo base como en el adaptado, lo que limita su uso en produccion para tareas de dificultad comparable.
- La licencia MIT del adaptador no necesariamente cubre los pesos del modelo base; revisar las condiciones de Qwen/Qwen4-35B-A3B antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/xdannys9/Qwen4-35B-A3B-looped-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub: https://github.com/xdanny/qwen4-looped-pi
- Log de aprendizaje: https://github.com/xdanny/qwen4-looped-pi/blob/main/docs/LEARNING_LOG.md
- Proyecto de recurrencia base: https://github.com/jasontitus/loopedqwen
- Adaptador de bucle de referencia: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Cargador sushi: `beamivalice/sushi` (Cooler Packs; no se proporciona URL)
