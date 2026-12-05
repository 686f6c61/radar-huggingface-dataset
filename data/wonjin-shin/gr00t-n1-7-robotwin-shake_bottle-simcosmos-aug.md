# wonjin-shin/gr00t-n1.7-robotwin-shake_bottle-simcosmos-aug

## Resumen

Este repositorio contiene un ajuste fino del modelo fundacional de robótica NVIDIA Isaac GR00T N1.7-3B, especializado en la tarea de manipulación `shake_bottle` del benchmark RoboTwin 2.0. Lo desarrolla el usuario wonjin-shin como parte de una receta experimental (EXP-093) cuyo objetivo es medir el impacto de la aumentación de datos sintéticos generados con el simulador NVIDIA Cosmos3-Nano-Sim-Transfer sobre la tasa de éxito en entornos simulados. El modelo conserva la arquitectura VLA (vision-language-action) del original: un backbone visión-lenguaje congelado y una cabeza de acción DiT entrenada mediante flow matching.

La relevancia de este checkpoint es metodológica más que de producto: demuestra que combinar 50 demostraciones limpias con datos sintéticos generados por un modelo de simulación eleva la tasa de éxito del 86 % al 98 % en escenarios fáciles y del 63 % al 94 % en escenarios difíciles, frente al modelo entrenado solo con datos limpios. Se trata de un artefacto de investigación de nicho, no de un modelo de propósito general, y su valor está en la transferencia sim-to-real y en las técnicas de aumentación de datos para políticas robóticas.

El modelo tiene 3B parámetros, se distribuye en formato safetensors (6,9 GB de repositorio) y se ejecuta mediante la librería `cosmos`. La licencia es la NVIDIA Open Model License, que impone restricciones específicas para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action): backbone visión-lenguaje Cosmos-Reason2-2B congelado + cabeza de acción DiT con flow matching |
| Parámetros totales | 3B (según nombre del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la información proporcionada |
| Idiomas soportados | no disponibles (modelo orientado a instrucciones de robótica) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | safetensors |
| Repositorio | 6,9 GB |
| Horizonte de acción | 16 pasos |
| Cámaras de entrada | cam_high, cam_left_wrist, cam_right_wrist |
| Embodiment | NEW_EMBODIMENT (robotwin_aloha_config.py) |
| Acciones | 6 articulaciones de brazo relativas + gripper absoluto por brazo |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Isaac GR00T N1.7-3B, un modelo fundacional de robótica con arquitectura de dos componentes: un backbone visión-lenguaje Cosmos-Reason2-2B que permanece congelado durante el ajuste fino, y una cabeza de acción basada en Diffusion Transformer (DiT) entrenada con flow matching. Esta separación permite reutilizar la comprensión multimodal del backbone mientras se especializa únicamente el módulo generador de acciones, lo que reduce drásticamente el coste de adaptación a nuevas tareas y morfologías.

El entrenamiento se realizó durante 10 000 pasos con batch global de 64 sobre 2 GPUs NVIDIA B300, guardando checkpoints cada 2500 pasos. El checkpoint publicado es el 7500, seleccionado sobre una semilla de validación independiente (escenario Hard, 50 episodios). La configuración de embodiment `NEW_EMBODIMENT` usa el archivo `robotwin_aloha_config.py` incluido en el repositorio, con acciones de 6 articulaciones relativas más gripper absoluto por brazo y un horizonte de acción de 16 pasos. Los datos de entrenamiento combinan 50 demostraciones limpias de RoboTwin 2.0 (licencia MIT) con datos sintéticos generados por NVIDIA Cosmos3-Nano-Sim-Transfer (OpenMDW 1.1), en la variante denominada v9comp.

## Capacidades

- Generación de acciones robóticas de manipulación a partir de observaciones visuales de tres cámaras y una instrucción en lenguaje natural.
- Ejecución de la tarea específica `shake_bottle` (agitar un frasco) en el entorno simulado RoboTwin 2.0.
- Control de un robot bimanual tipo ALOHA con acciones de 6 articulaciones relativas y gripper absoluto por brazo.
- Generalización a instrucciones no vistas durante el entrenamiento (evaluación con unseen instructions).
- Razonamiento viso-espacial heredado del backbone Cosmos-Reason2-2B.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- No se documentan capacidades multilingües, de audio ni de modo thinking.

## Casos de uso

- Investigación en aumentación de datos sintéticos: el checkpoint sirve como referencia reproducible para medir cuánto mejora una política robótica al añadir datos generados por un modelo de simulación (Cosmos3) frente a entrenar solo con demostraciones reales.
- Evaluación de transferencia sim-to-real: permite comparar el comportamiento de una política entrenada con datos sintéticos en el simulador RoboTwin 2.0 antes de desplegarla en un robot físico, reduciendo el coste de pruebas con hardware.
- Benchmarking de políticas VLA: al estar evaluado con un protocolo explícito (100 episodios, semilla 0, instrucciones no vistas), sirve como línea base para comparar nuevas recetas de entrenamiento en la tarea `shake_bottle`.
- Desarrollo de recetas de ajuste fino para GR00T: el repositorio de código asociado documenta la configuración de embodiment, el horizonte de acción y los hiperparámetros, lo que facilita replicar el pipeline en otras tareas de RoboTwin.
- Estudio de selección de checkpoints: el modelo ilustra una metodología de selección basada en una semilla de validación separada, útil para equipos que entrenan políticas con recursos limitados.
- Prototipado de control bimanual en simulación: la configuración ALOHA con tres cámaras y acciones relativas puede reutilizarse como plantilla para otras tareas de manipulación bimanual en RoboTwin 2.0.

## Benchmarks y rendimiento

Resultados de tasa de éxito (%) sobre 100 episodios de test en RoboTwin 2.0, semilla 0, instrucciones no vistas:

| Datos de entrenamiento | Easy | Hard | Experimento |
|---|---|---|---|
| Clean 50 (baseline) | 86 | 63 | modelo v1 |
| Clean 50 + aumentación Cosmos3 (v1) | 97 | 85 | modelo v1 |
| Clean 50 + v9comp (este checkpoint) | 98 | 94 | EXP-093 |

La comparación entre este checkpoint y el v1 sobre las mismas 100 escenas arroja una mejora de +9 puntos en el escenario Hard (prueba de McNemar, p = 0,049).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 6,9 GB en safetensors, lo que sugiere que la inferencia en precisión nativa requiere al menos esa cantidad más el overhead del runtime.
- GPU recomendadas: el entrenamiento se realizó sobre 2 GPUs NVIDIA B300; para inferencia no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada; no se documenta ejecución en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: la model card menciona un servidor de políticas GR00T integrado con `eval_policy.py` de RoboTwin 2.0, ejecutando 8 pasos de acción por inferencia. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GR00T N1.7 fine-tuned) | 3B | no disponible | `shake_bottle` en RoboTwin 2.0 | NVIDIA Open Model License | Hugging Face |
| nvidia/GR00T-N1.7-3B (base) | 3B | no disponible | Política VLA generalista | NVIDIA Open Model License | Hugging Face |
| wjwjwjwj/gr00t-n1.7-robotwin-shake_bottle-cosmos-aug (v1) | 3B | no disponible | `shake_bottle` en RoboTwin 2.0 | NVIDIA Open Model License | Hugging Face |

No se dispone de datos comparativos con otros modelos VLA (por ejemplo, OpenVLA o RT-2) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: entrenado exclusivamente para la tarea `shake_bottle` en el simulador RoboTwin 2.0; no es un modelo de propósito general ni se ha validado en otros entornos o tareas.
- Riesgo de sobreajuste al simulador: los resultados provienen de evaluación en simulación; el rendimiento en un robot físico (sim-to-real) no está documentado.
- Sesgos: no se documentan análisis de sesgo, pero al derivar de un backbone visión-lenguaje puede heredar sesgos de los datos de preentrenamiento del modelo base.
- Alucinación: como modelo generador de acciones condicionado por lenguaje, puede producir trayectorias incorrectas ante instrucciones ambiguas o fuera de distribución.
- Idiomas: no se especifican idiomas soportados; las instrucciones de evaluación son presumiblemente en inglés.
- Licencia: la NVIDIA Open Model License impone condiciones específicas para uso comercial y para la redistribución de derivados; es necesario revisar el texto completo antes de cualquier despliegue productivo.
- Datos de entrenamiento: los datos sintéticos provienen de Cosmos3-Nano-Sim-Transfer bajo OpenMDW 1.1, con posibles restricciones adicionales de atribución.
- Sin métricas de latencia ni requisitos de hardware de inferencia documentados, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wonjin-shin/gr00t-n1.7-robotwin-shake_bottle-simcosmos-aug
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Checkpoint v1 de referencia: https://huggingface.co/wjwjwjwj/gr00t-n1.7-robotwin-shake_bottle-cosmos-aug
- Dataset de entrenamiento: https://huggingface.co/datasets/wjwjwjwj/robotwin-shake_bottle-clean50-simcosmos68-gr00t
- Código y registro del experimento: https://github.com/nota-github/xpu-gr00t-aug-recipe
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
