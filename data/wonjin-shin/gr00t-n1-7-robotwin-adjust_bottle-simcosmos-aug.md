# wonjin-shin/gr00t-n1.7-robotwin-adjust_bottle-simcosmos-aug

## Resumen

GR00T N1.7-robotwin-adjust_bottle-simcosmos-aug es un ajuste fino (fine-tune) del modelo fundacional de robotica NVIDIA Isaac GR00T N1.7-3B, un modelo vision-language-action (VLA) de 3.000 millones de parametros orientado a control de manipuladores roboticos. Lo desarrolla el usuario de Hugging Face wonjin-shin y su proposito concreto es resolver la tarea `adjust_bottle` del benchmark RoboTwin 2.0, un entorno de simulacion de manipulacion bimanual con robots tipo ALOHA. El checkpoint es un experimento de aumento de datos sinteticos: parte de 50 demostraciones limpias y les anade escenas generadas con el modelo de simulacion NVIDIA Cosmos3-Nano-Sim-Transfer.

La relevancia del modelo es metodologica mas que de producto: documenta un pipeline de sim-to-real mediante generacion de video sintetico (Cosmos 3) para aumentar un dataset de demostraciones muy pequeno (50 episodios) y evalua su impacto en la tasa de exito frente a un baseline sin aumento. El resultado reportado es de 95 % en escenarios Easy y 95 % en Hard, frente a 73 % y 52 % del baseline con datos limpios, y estadisticamente indistinguible de la version anterior del pipeline (99 % y 97 %).

Se trata de un artefacto de investigacion con 0 descargas, publicado como registro de un experimento (EXP-094) y no como modelo de produccion. Hereda la arquitectura del GR00T N1.7-3B original: backbone vision-language Cosmos-Reason2-2B congelado y cabeza de accion DiT con flow matching entrenada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: backbone vision-language Cosmos-Reason2-2B congelado + cabeza de accion DiT con flow matching |
| Parametros totales | 3B (heredados de nvidia/GR00T-N1.7-3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (modelo de robotica; las instrucciones de tarea son texto, idioma no especificado) |
| Licencia | NVIDIA Open Model License (license_name: nvidia-open-model-license) |
| Formato de pesos | safetensors (libreria `cosmos`) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura de GR00T N1.7-3B: un backbone vision-language Cosmos-Reason2-2B que permanece congelado durante el ajuste fino, y una cabeza de accion basada en Diffusion Transformer (DiT) entrenada con flow matching que genera trayectorias de accion continuas. La configuracion de embodiment es `NEW_EMBODIMENT` con `robotwin_aloha_config.py`: 6 articulaciones de brazo en coordenadas relativas mas pinza absoluta por brazo, horizonte de accion de 16 pasos y tres camaras (cam_high, cam_left_wrist, cam_right_wrist).

El entrenamiento se realizo durante 10.000 pasos con batch global de 64 sobre 2 GPU NVIDIA B300, guardando checkpoints cada 2.500 pasos; se selecciono el checkpoint-10000 mediante un seed de validacion separado (escenario Hard, 50 episodios). Los datos de entrenamiento combinan 50 demostraciones limpias de RoboTwin 2.0 con escenas sinteticas generadas por el pipeline v9comp de Cosmos3-Nano-Sim-Transfer: re-renderizado de clutter, generacion con Cosmos 3 y composicion preservando el objeto objetivo. El dataset publicado es `wjwjwjwj/robotwin-adjust_bottle-clean50-simcosmos68-gr00t`. No se documenta uso de RLHF ni DPO, algo esperable en un modelo de accion y no de lenguaje conversacional.

## Capacidades

- Control de manipulacion bimanual: genera acciones de 6 articulaciones por brazo mas pinza a partir de observaciones visuales de tres camaras.
- Ejecucion de tareas guiadas por instruccion en lenguaje natural (el benchmark evalua con instrucciones no vistas durante el entrenamiento).
- Aumento de datos sinteticos como parte del pipeline de entrenamiento (escenas generadas con Cosmos 3).
- Generalizacion a variaciones de escena (clutter) inducida por el aumento de datos.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso agentico, vision general, audio ni modo thinking; es un modelo de politica robotica, no un asistente.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en sim-to-real para manipulacion: usar el checkpoint como referencia reproducible de como el aumento con video sintetico eleva la tasa de exito de un VLA desde datos escasos (50 demos) en el benchmark RoboTwin 2.0.
- Baseline de comparacion en experimentos de aumento de datos: sirve para contrastar pipelines de generacion sintetica (v1 frente a v9comp) bajo el mismo protocolo de evaluacion con 100 episodios y seed 0.
- Prototipado de politicas de agarre y ajuste de objetos: la tarea `adjust_bottle` ejercita coordinacion bimanual fina, util como banco de pruebas para cabezas de accion con flow matching.
- Evaluacion de arquitecturas VLA con backbone congelado: permite medir cuanto rendimiento se obtiene entrenando solo la cabeza DiT sobre Cosmos-Reason2-2B.
- Docencia y divulgacion sobre robotica fundacional: el repositorio incluye receta, configuracion de embodiment y log de experimento, lo que facilita reproducir el flujo completo.
- Punto de partida para ajustes en otras tareas de RoboTwin 2.0: la configuracion `robotwin_aloha_config.py` y el esquema de acciones son reutilizables para tareas bimanuales similares.
- No se recomienda su uso directo en produccion robotica real: el modelo esta entrenado y evaluado exclusivamente en simulacion.

## Benchmarks y rendimiento

Evaluacion en RoboTwin 2.0 `eval_policy.py` con servidor de politica GR00T, 8 pasos de accion por inferencia, instrucciones no vistas, seed 0, 100 episodios por escenario.

| Datos de entrenamiento | Easy (%) | Hard (%) | Experimento |
|---|---|---|---|
| 50 demos limpias (baseline) | 73 | 52 | v1 |
| 50 limpias + aumento Cosmos3 (v1) | 99 | 97 | v1 |
| 50 limpias + v9comp (este checkpoint) | 95 | 95 | EXP-094 |

Comparacion estadistica frente a v1 sobre las mismas 100 escenas (prueba de McNemar): Easy −4 puntos (p = 0,22) y Hard −2 puntos (p = 0,69), es decir, dentro del ruido experimental. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y no serian aplicables a un modelo de accion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 6,9 GB en safetensors, lo que sugiere que los pesos en precision de entrenamiento caben en GPUs de 24 GB o menos, pero no se confirma en la model card.
- GPU de entrenamiento documentadas: 2 x NVIDIA B300 con batch global 64.
- GPU recomendadas para inferencia: no especificadas; por tamano (3B) es plausible en RTX 4090 (24 GB) y en GPUs de datacenter A100/H100, aunque no hay confirmacion.
- Cabe en GPU de consumo: probablemente si, dado el tamano de 3B, pero no verificado en la informacion disponible.
- Opciones de despliegue: servidor de politica GR00T integrado con RoboTwin 2.0 (`eval_policy.py`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para una cabeza de accion VLA.
- Latencia y throughput: no disponibles; la evaluacion ejecuta 8 pasos de accion por inferencia sin reportar tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GR00T N1.7 adjust_bottle v9comp) | 3B | no disponible | Manipulacion bimanual RoboTwin 2.0 | NVIDIA Open Model License | Publico en HF, 0 descargas |
| wjwjwjwj/gr00t-n1.7-robotwin-adjust_bottle-cosmos-aug (v1) | 3B | no disponible | Misma tarea, pipeline anterior | NVIDIA Open Model License | Publico en HF |
| nvidia/GR00T-N1.7-3B (base) | 3B | no disponible | VLA generalista | NVIDIA Open Model License | Publico en HF |

La comparativa se limita a las variantes del mismo linaje porque la informacion proporcionada no incluye otros modelos VLA comparables con datos verificables. No se dispone de cifras de rendimiento de la base sin ajuste en esta tarea.

## Limitaciones y advertencias

- Entrenado y evaluado solo en simulacion (RoboTwin 2.0); no hay evidencia de transferencia a robot real.
- Especifico de una unica tarea (`adjust_bottle`); no generaliza a otras tareas sin reentrenamiento.
- Dataset de entrenamiento muy pequeno (50 demos limpias mas escenas sinteticas), lo que limita la diversidad de situaciones cubiertas.
- La mejora frente a la version v1 no es estadisticamente significativa; el propio autor lo documenta y mantiene el checkpoint solo como registro.
- Riesgo de sobreajuste al simulador y a la configuracion de camaras y embodiment de RoboTwin.
- Licencia NVIDIA Open Model License: uso comercial sujeto a los terminos de dicha licencia; conviene revisarlos antes de cualquier despliegue.
- Los datos sinteticos derivan de Cosmos3-Nano-Sim-Transfer (OpenMDW 1.1) y de RoboTwin 2.0 (MIT), con obligaciones de atribucion que pueden aplicar en cascada.
- Sin datos publicados sobre sesgos, alucinacion o comportamiento fuera de distribucion; al ser un modelo de accion, el fallo se manifiesta como ejecucion incorrecta de la trayectoria, no como texto erroneo.
- Cero descargas y ausencia de validacion independiente: no hay evidencia externa de reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wonjin-shin/gr00t-n1.7-robotwin-adjust_bottle-simcosmos-aug
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Checkpoint v1 (stage 1): https://huggingface.co/wjwjwjwj/gr00t-n1.7-robotwin-adjust_bottle-cosmos-aug
- Dataset de entrenamiento: https://huggingface.co/datasets/wjwjwjwj/robotwin-adjust_bottle-clean50-simcosmos68-gr00t
- Dataset stage 1 (subconjunto de 50 escenas): https://huggingface.co/datasets/wjwjwjwj/robotwin-adjust_bottle-clean50-cosmos50-gr00t
- Codigo y log del experimento: https://github.com/nota-github/xpu-gr00t-aug-recipe
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
