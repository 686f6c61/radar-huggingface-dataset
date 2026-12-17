# xkqin/SpatialRT

## Resumen

SpatialRT es un repositorio de checkpoints de politicas entrenadas para IA encarnada (embodied AI), publicado por el autor xkqin junto con el articulo arXiv:2612.14607 titulado "SpatialRT: Over 200x Acceleration for Photorealistic Embodied Simulation". No es un modelo de lenguaje generativo al uso, sino un "model zoo" de agentes de control y navegacion entrenados mediante aprendizaje por refuerzo (RL) y aprendizaje por imitacion (IL) dentro de un simulador fotorrealista acelerado en CUDA, con verificacion zero-shot en Unreal Engine 5.8.2 (Nanite, Lumen y Chaos).

El repositorio agrupa checkpoints heterogeneos: un VLA aereo de 1.10B parametros (`AeroBrain-1B`, basado en Qwen3.5-0.8B mas un experto de flujo de 233M), politicas de navegacion visual indoor de 55.92M y 218M parametros, y politicas de manipulacion y locomocion para robots Franka Panda, Unitree Go2 y Unitree G1. Su relevancia radica en que demuestra que es posible entrenar politicas de RL para simulacion encarnada fotorrealista con aceleraciones de hasta 397.7x respecto a simuladores tradicionales, reduciendo ciclos de entrenamiento de horas a minutos.

El tamano del repositorio es de 12.8 GB, la licencia es Apache 2.0 y los idiomas declarados son ingles y chino. La fecha de creacion del repositorio es el 17 de diciembre de 2026, por lo que se trata de un lanzamiento muy reciente con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heterogenea por checkpoint: VLA (`AeroBrain-1B`: Qwen3.5-0.8B + experto de flujo de 233M), `CMA+PM` (ResNet-50 RGB-D + BiLSTM + GRU-512 de 2 capas), `X-NavDP` (difusion acoplada + RL), `NavRL` (critico de seguridad PPO), `ViNT` (transformer de navegacion visual), `DD-PPO` (ResNet-50), PPO para manipulacion y locomocion |
| Parametros totales | 1.10B en `AeroBrain-1B`; 55.92M en `CMA+PM`; 218M en `X-NavDP`; resto no disponible |
| Parametros activos | No disponible (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt` y `.ckpt`) |

## Arquitectura y entrenamiento

El repositorio no contiene un unico modelo, sino una coleccion de politicas con arquitecturas distintas segun el dominio. En el dominio aereo destaca `AeroBrain-1B`, un VLA (vision-language-action) que combina un backbone de lenguaje Qwen3.5-0.8B con un experto de flujo de 233M parametros, entrenado en linea con Flow-GRPO y EG-FPO. En navegacion indoor se incluyen `CMA+PM` (ResNet-50 RGB-D, BiLSTM y GRU-512 de 2 capas, 55.92M parametros), `X-NavDP` (difusion acoplada con RL, 218M parametros), `NavRL-RGBD` (critico de seguridad PPO), `ViNT`, `S2E` y `DD-PPO`. Para manipulacion y locomocion se entrenan politicas PPO especificas: Franka Panda de 9-DoF con 17 cascos de colision para agarre friccional, Unitree Go2 de 12-DoF para vision de puertas y barricadas, y Unitree G1 de 29-DoF para subida de escaleras de 30 peldaños con contacto a 500 Hz.

El entrenamiento se realiza integramente en el motor SpatialRT en CUDA puro, con tecnicas de RL en linea (GRPO, EG-FPO, PPO, DAgger) y verificacion zero-shot en Unreal Engine 5.8.2. Los tiempos de entrenamiento reportados son muy reducidos: 10.8 minutos para el VLA aereo (397.7x de aceleracion respecto al simulador de referencia), 69.7 minutos para el `CMA+PM` de 72 edificios (41.3x frente a 48 horas en Habitat), 3.3 minutos para `X-NavDP` (140.9x frente a 12 horas en Hydra), y entre 2.8 y 8.7 minutos para el resto de politicas indoor, de manipulacion y de locomocion. El throughput reportado alcanza 136.6K FPS en la politica de agarre y 971.7K FPS en la politica del cuadrupedo Go2.

## Capacidades

- Navegacion aerea visual y por instrucciones en entornos urbanos y pasillos 3D, incluyendo vuelo en cañones de rascacielos de mas de 4 km con rafagas de 5.5 m/s y UAV intrusos.
- Navegacion visual indoor end-to-end sobre RGB-D, con evaluacion en R2R-CE sobre 72 edificios de Matterport3D.
- Vision-lenguaje-accion (VLA) para seguimiento de instrucciones en vuelo, con modo de post-entrenamiento en linea (Flow-GRPO y EG-FPO).
- Manipulacion robotica de agarre friccional con Franka Panda de 9-DoF y 17 cascos de colision.
- Locomocion cuadrupeda (Unitree Go2, 12-DoF) con vision para atravesar puertas y barricadas.
- Locomocion bipeda (Unitree G1, 29-DoF) para subida de escaleras de 30 peldaños con contacto a 500 Hz.
- Planificacion con critico de seguridad (`NavRL`) que penaliza colisiones en entornos 3D.
- Capacidades multilingues limitadas a ingles y chino en las componentes de lenguaje del VLA.
- No se declara soporte de tool calling, function calling ni modo de razonamiento extendido (thinking).

## Casos de uso

- Navegacion autonoma de drones en entornos urbanos: usar `AeroBrain-1B` con Flow-GRPO para seguir instrucciones en vuelo sobre corredores urbanos no vistos, aprovechando su 80.0% de tasa de exito y 0.0% de colisiones reportados en UE 5.8.2.
- Inspeccion de fachadas y cañones de rascacielos: desplegar `NavRL Safety-Critic PPO` en misiones de mas de 4 km con rafagas de 5.5 m/s, donde reporta 93.8% de exito y 0.912 SPL.
- Robotica de interiores con navegacion visual: usar `NavRL-RGBD` o `S2E` sobre RGB-D para tareas de guiado en edificios, con 43.8% y 37.5% de exito respectivamente en UE5.
- Investigacion en VLN (vision-and-language navigation): emplear `CMA+PM` sobre R2R-CE con 72 edificios como baseline reproducible y comparar con `X-NavDP` de difusion acoplada.
- Manipulacion industrial de agarre: integrar `panda_9dof_frictional_grasp_ppo.pt` en un gemelo digital de Franka Panda para planificar agarres friccionales antes de transferir a hardware real.
- Robotica cuadrupeda de inspeccion: usar `go2_quadruped_visual_door_barricade_ppo.pt` en misiones de Unitree Go2 que requieran atravesar puertas y barricadas con vision.
- Robotica bipeda humanoide: emplear `g1_humanoid_29dof_30stairs_ppo.pt` para validar politicas de subida de escaleras en Unitree G1 antes de despliegue fisico.
- Generacion de datos sinteticos para entrenamiento: aprovechar el motor SpatialRT y los checkpoints como generadores de trayectorias y demostraciones para otros pipelines de IL o RL.

## Benchmarks y rendimiento

Resultados zero-shot en Unreal Engine 5.8.2 reportados en la model card:

| Checkpoint | SR | OSR | SPL | Colision |
|---|---|---|---|---|
| `aerobrain_1b_flow_grpo_v2.pt` (Aerial VLA) | 80.0% | 88.0% | 0.800 | 0.0% |
| `openvln_grpo_best.pt` (Aerial-VLN 5 m) | 37.5% | 41.7% | 0.362 | no disponible |
| `openflyv2_eg_fpo_best.pt` (Aerial-VLN 5 m) | 20.8% | no disponible | no disponible | 12.5% |
| `navrl_safety_critic_3d_best.pt` (Cañones 3D) | 93.8% | no disponible | 0.912 | 0.0% |
| `xnavdp_3d_diffusion_rl_best.pt` (Cañones 3D) | 87.5% | no disponible | 0.866 | 12.5% |
| `aerial_gym_ppo_best.pt` (Cañones 3D) | 81.3% | no disponible | 0.813 | no disponible |
| `openfly_il_ppo_best.pt` (Cañones 3D) | 75.0% | no disponible | 0.750 | no disponible |
| `r2rce_full72_cma_pm_best.pt` (R2R-CE 72 edificios) | 28.4% | 37.5% | 0.255 | no disponible |
| `navrl_rgbd_best.pt` (Indoor) | 43.8% | no disponible | 0.438 | no disponible |
| `s2e_best.pt` (Indoor) | 37.5% | no disponible | 0.374 | no disponible |
| `vint_best.pt` (Indoor) | 31.3% | no disponible | 0.292 | no disponible |
| `r2rce_3house_cma_best.pt` (Indoor) | 31.3% | no disponible | 0.282 | no disponible |
| `xnavdp_diffusion_rl_8gpu_best.ckpt` (Indoor) | 25.0% | no disponible | 0.247 | no disponible |
| `ddppo_8gpu_best.pt` (Indoor) | 18.8% | no disponible | no disponible | no disponible |
| `panda_9dof_frictional_grasp_ppo.pt` (Manipulacion) | 75.0% | no disponible | no disponible | no disponible |
| `go2_quadruped_visual_door_barricade_ppo.pt` (Locomocion) | 75.0% | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar de NLP (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es un LLM generativo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 12.8 GB en disco, por lo que cargar todos los checkpoints requiere al menos esa capacidad de almacenamiento; la VRAM concreta por checkpoint no se declara.
- `AeroBrain-1B` (1.10B parametros, backbone Qwen3.5-0.8B + experto de 233M): se infiere que cabe en GPU consumer de gama alta (RTX 4090 de 24 GB) en precision completa, aunque no se confirma en la informacion disponible.
- `CMA+PM` (55.92M) y `X-NavDP` (218M): caben holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: la model card menciona explicitamente `8x A800` para los entrenamientos en linea de Aerial-VLN y cañones 3D; no se detallan GPUs de inferencia.
- Opciones de despliegue: no se listan (no se mencionan vLLM, llama.cpp, Ollama ni TGI). El motor de entrenamiento es SpatialRT (CUDA puro) y la verificacion se hace en Unreal Engine 5.8.2.
- Latencia y throughput: 136.6K FPS en la politica de agarre Franka Panda y 971.7K FPS en la politica del cuadrupedo Go2 durante entrenamiento; no se reportan metricas de latencia de inferencia en despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpatialRT (este repo) | 55.92M - 1.10B segun checkpoint | no disponible | SR 18.8% - 93.8% en UE 5.8.2 | Apache 2.0 | Hugging Face (0 descargas) |
| OpenFly / OpenFlyV2 | no disponible | no disponible | usado como base en SpatialRT | no disponible | referenciado en el repo |
| NavRL | no disponible | no disponible | SR 93.8% en cañones 3D (via SpatialRT) | no disponible | referenciado en el repo |
| X-NavDP | 218M | no disponible | SR 87.5% en cañones 3D (via SpatialRT) | no disponible | referenciado en el repo |

No se dispone de datos publicos comparables de benchmarks independientes para estos modelos fuera de lo reportado en la model card de SpatialRT.

## Limitaciones y advertencias

- El repositorio es un "model zoo" de politicas de robotica, no un modelo de lenguaje generativo; no debe evaluarse con benchmarks de NLP.
- Cero descargas y cero likes en el momento de la consulta, lo que indica que el modelo es muy reciente y no ha sido validado por la comunidad.
- Los resultados reportados son zero-shot en Unreal Engine 5.8.2, no en hardware fisico; la transferencia sim-a-real no esta verificada en la informacion disponible.
- La model card no detalla sesgos, tasas de alucinacion ni limitaciones de contexto o idioma mas alla de en/zh.
- No se especifican requisitos de VRAM, ni opciones de cuantizacion, ni formatos alternativos (GGUF, safetensors); el despliegue en produccion requiere adaptar los `.pt`/`.ckpt` al stack del usuario.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento fuera del entorno de simulacion declarado.
- Los checkpoints dependen del motor SpatialRT y de Unreal Engine 5.8.2 para su verificacion; la portabilidad a otros simuladores no se documenta.
- El articulo arXiv:2612.14607 tiene identificador de 2026, por lo que la literatura asociada es muy reciente y puede no estar revisada por pares.

## Enlaces

- Hugging Face: https://huggingface.co/xkqin/SpatialRT
- Paper (arXiv): https://arxiv.org/abs/2612.14607
- HF Paper Page: https://huggingface.co/papers/2612.14607
- GitHub (SpatialRT Engine): https://github.com/xkqin/SpatialRT
- Website: https://spatialrt.com
- Dataset (equipo): https://huggingface.co/datasets/IPEC-COMMUNITY/SpatialWorld
- Dataset (mirror del autor): https://huggingface.co/datasets/xkqin/SpatialWorld
- Discord: https://discord.gg/b6hfTtGtDU
