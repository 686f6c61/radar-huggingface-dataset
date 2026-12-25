# Robbyant-Research/DreamTamer

## Resumen

DreamTamer es un conjunto de adaptadores LoRA entrenados mediante refuerzo (RL) para modelos del mundo condicionados por acciones, es decir, modelos generativos de vídeo que predicen futuros visuales a partir de un estado inicial y una secuencia de acciones de robot. Lo desarrolla un equipo conjunto de Shanghai Jiao Tong University, Ant Group, NJU, SCUT, HUST y ZJU, y se publica bajo el repositorio Robbyant-Research en Hugging Face.

El problema que aborda es la fiabilidad de las predicciones: los modelos del mundo condicionados por acciones tienden a producir trayectorias visuales plausibles pero inconsistentes, de modo que muestras afortunadas ("lucky samples") no garantizan resultados reproducibles. DreamTamer aplica post-entrenamiento con RL para convertir esas muestras en futuros fiables, lo que resulta relevante para planificación robótica, evaluación de políticas y generación de vídeo condicionada por acciones.

El repositorio no redistribuye pesos base: contiene únicamente adaptadores entrenados (entre 28,7 M y 94,6 M de parámetros según el backbone) en un formato ligero común `{"backend", "parameters"}`, con un tamaño total de repo de 0,7 GB. Los backbones soportados son Genie Envisioner, DreamDojo AgiBot 2B y Ctrl-World.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre backbones generativos de vídeo/difusión condicionados por acciones (Genie Envisioner, DreamDojo AgiBot 2B con DiT, Ctrl-World con UNet) |
| Parametros totales | No disponible (solo se publican parámetros entrenables del adaptador: 28,7 M a 94,6 M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Mixta (`mixed-adapter-licenses`): NVIDIA Open Model License (DreamDojo/Cosmos), CC BY-NC-SA 4.0 y Apache-2.0 (Genie Envisioner/GE-Sim), MIT y Stability AI Community License (Ctrl-World/SVD) |
| Formato de pesos | PyTorch (`policy.pt`) en formato adaptador `{"backend", "parameters"}` |

## Arquitectura y entrenamiento

DreamTamer no es un modelo único, sino una colección de adaptadores LoRA entrenados con reinforcement learning sobre tres backbones distintos de modelos del mundo condicionados por acciones. Cada checkpoint contiene exclusivamente los tensores del adaptador y del codificador de acciones, sin pesos congelados del modelo base: Genie Envisioner con 55,1 M de parámetros entrenables (448 tensores LoRA), DreamDojo AgiBot 2B con 94,6 M (568 tensores LoRA de DiT más LoRA de acción) y Ctrl-World con 28,7 M (512 tensores LoRA de UNet más 6 tensores de codificador de acción).

El entrenamiento emplea RL post-training para mejorar la consistencia de los rollouts generados, atacando el problema de que las predicciones del modelo del mundo dependan de muestras afortunadas. Los backbones subyacentes son modelos de difusión: DiT en DreamDojo (derivado de NVIDIA Cosmos Predict2.5) y UNet en Ctrl-World (adaptado de Stable Video Diffusion). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el algoritmo concreto de RL empleado.

## Capacidades

- Generación de vídeo condicionada por acciones para robótica: predice futuros visuales a partir de un estado y una secuencia de acciones.
- Modelado del mundo (world model): simulación de transiciones estado-acción para planificación y evaluación de políticas.
- Post-entrenamiento con RL que mejora la fiabilidad de los rollouts frente a muestras aisladas.
- Integración mediante adaptadores LoRA ligeros sobre backbones de difusión existentes (Genie Envisioner, DreamDojo AgiBot 2B, Ctrl-World).
- Evaluación e inferencia mediante scripts de ejemplo (`examples/genie/infer.py`) con selección de checkpoint por `--checkpoint`.
- Soporte de casos con identificadores de tarea/episodio/instante de inicio (por ejemplo `task_352_episode_659732_start_000665`).
- Capacidades de tool calling, agentes multi-paso, multilingüismo, visión general o audio: no disponibles en la información proporcionada.

## Casos de uso

- Planificación robótica con modelo del mundo: usar los adaptadores para generar rollouts fiables de futuros visuales dada una secuencia de acciones candidata, y seleccionar la política que produce la trayectoria más consistente; el post-entrenamiento RL reduce la varianza entre muestras.
- Evaluación de políticas antes de despliegue: simular en el modelo del mundo el efecto de una política entrenada sobre el robot (por ejemplo sobre DreamDojo AgiBot 2B) para detectar fallos sin ejecutar en hardware real.
- Generación de datos sintéticos para entrenamiento: producir vídeos condicionados por acciones con el adaptador de Ctrl-World o Genie Envisioner para aumentar datasets de imitación.
- Investigación en RL y modelos del mundo: reproducir el pipeline de post-entrenamiento con RL sobre backbones públicos y comparar la fiabilidad de los rollouts antes y después del adaptador.
- Prototipado de simulación visual en robótica de manipulación: emplear los checkpoints Genie Envisioner o DreamDojo para predecir el resultado visual de acciones de agarre o desplazamiento en episodios concretos.
- Benchmarking de modelos del mundo condicionados por acciones: evaluar adaptadores sobre tareas y episodios identificados (como `task_352_episode_659732_start_000665`) para medir consistencia de futuros generados.
- Integración en pipelines de investigación reproducibles: descargar checkpoints concretos con `hf download` y ejecutar inferencia con los scripts del repositorio GitHub, manteniendo separados los pesos base por licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del backbone base (DreamDojo AgiBot 2B, Genie Envisioner, Ctrl-World), que debe obtenerse por separado.
- GPU recomendadas: no disponible; los backbones de difusión de vídeo suelen requerir GPU de datacenter (A100, H100) o GPUs de gama alta con VRAM suficiente, pero no se especifica en la información.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: scripts de inferencia y evaluación del repositorio GitHub (`examples/genie/infer.py`), con descarga de checkpoints vía `hf download`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamaño de los checkpoints: 220,4 MB (Genie), 378,5 MB (DreamDojo) y 114,9 MB (Ctrl-World); el repositorio completo ocupa 0,7 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros entrenables | Backbone | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DreamTamer (Genie) | Adaptador LoRA RL | 55,1 M | Genie Envisioner | Mixta (CC BY-NC-SA 4.0 / Apache-2.0) | Hugging Face, 0 descargas |
| DreamTamer (DreamDojo) | Adaptador LoRA RL | 94,6 M | DreamDojo AgiBot 2B (Cosmos Predict2.5) | NVIDIA Open Model License | Hugging Face, 0 descargas |
| DreamTamer (Ctrl-World) | Adaptador LoRA RL | 28,7 M | Ctrl-World (SVD) | MIT + Stability AI Community License | Hugging Face, 0 descargas |
| Genie Envisioner | Modelo del mundo base | No disponible | Propio | CC BY-NC-SA 4.0 / Apache-2.0 | Upstream |
| DreamDojo AgiBot 2B | Modelo del mundo base | No disponible | Cosmos Predict2.5 | NVIDIA Open Model License | Upstream |
| Ctrl-World | Modelo del mundo base | No disponible | Stable Video Diffusion | MIT / Stability AI Community License | Upstream |

No se dispone de comparativas de rendimiento numéricas con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Los checkpoints son solo adaptadores: no funcionan sin descargar por separado los pesos base de Genie Envisioner, DreamDojo AgiBot 2B o Ctrl-World.
- Licencias mixtas y restrictivas: el adaptador de Genie Envisioner hereda términos CC BY-NC-SA 4.0 (uso no comercial) y Apache-2.0; DreamDojo se rige por la NVIDIA Open Model License; Ctrl-World combina MIT con la Stability AI Community License. Es obligatorio revisar `NOTICE.txt` y los términos upstream antes de uso comercial.
- No se redistribuyen datasets de entrenamiento ni pesos base, lo que limita la reproducibilidad completa del entrenamiento.
- No hay información sobre sesgos, tasas de alucinación visual, cobertura de idiomas ni límites de contexto.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta: es un artefacto de investigación reciente, sin validación comunitaria extensa.
- El uso previsto es investigación en robótica y modelos del mundo; no se documentan garantías de robustez en producción.
- El formato de checkpoint (`policy.pt`) y los scripts de ejemplo están acoplados a los backbones concretos; cambiar de backbone requiere adaptar el pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/Robbyant-Research/DreamTamer
- Checkpoint files: https://huggingface.co/Robbyant-Research/DreamTamer/tree/main
- arXiv: https://arxiv.org/abs/2612.39173
- Project page: https://robbyant-research.github.io/DreamTamer-projpage/
- GitHub: https://github.com/robbyant-research/DreamTamer
- NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
