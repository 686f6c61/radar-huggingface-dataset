# robotrainer/sonic-g1-reach-finetuned

## Resumen

`robotrainer/sonic-g1-reach-finetuned` es un ajuste fino de la policy de control de cuerpo completo GEAR-SONIC de NVIDIA Labs, pensada para el humanoide Unitree G1. El problema que resuelve es concreto: la policy original no flexiona lo suficiente para alcanzar estanterías bajas, mesas y contenedores a ras de suelo, y esta versión lo corrige manteniendo el mismo grafo ONNX y la misma configuración de observaciones que la release oficial. El modelo se distribuye en ONNX para inferencia con el controlador C++ de NVIDIA y en un `policy_state_dict.pt` para continuar el entrenamiento.

No es un modelo de lenguaje: es una policy de reinforcement learning con observaciones propioceptivas y de objetivo, sin visión. El repositorio pesa 0,2 GB y las pruebas se han hecho exclusivamente en MuJoCo con el controlador C++ de NVIDIA, nunca sobre un robot físico. La licencia es la NVIDIA Open Model License, no la Apache o MIT habitual en modelos abiertos de IA.

La relevancia ahora es acotada pero real: demuestra que un ajuste fino de solo 1.000 iteraciones en Isaac Lab con recompensas adicionales de seguimiento de muñeca puede mejorar sustancialmente el error de mano en alcances bajos (de 9,3 cm a 5,1 cm en el agregado y de 16,9 cm a 5,3 cm en la balda inferior), sin tocar el encoder SMPL ni el controlador desplegado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Policy de control de cuerpo completo (reinforcement learning, red neuronal de policy con encoder y decoder exportados a ONNX); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; la policy consume ventanas de observacion definidas por `observation_config.yaml`) |
| Tipos de cuantizacion | no disponible (se publica ONNX sin cuantizar; no se mencionan variantes FP16, INT8 ni GGUF) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | NVIDIA Open Model License (otra; ver `LICENSE` y `NOTICE`) |
| Formato de pesos | ONNX (`model_encoder.onnx`, `model_decoder.onnx`) y PyTorch (`policy_state_dict.pt`) |

## Arquitectura y entrenamiento

La policy sigue la arquitectura de la release GEAR-SONIC de NVIDIA, que se distribuye como una pareja encoder-decoder en ONNX consumida por el controlador C++ `g1_deploy_onnx_ref`. Este ajuste mantiene idéntico el grafo y las entradas de los ficheros de NVIDIA, y solo sustituye los pesos. Se acompaña de `observation_config.yaml` sin cambios respecto a la release y de un `training_config.yaml` con la configuración de la última fase de entrenamiento.

El entrenamiento consistió en 1.000 iteraciones en Isaac Lab con el trainer de NVIDIA, sobre clips de alcance generados (suelo, mesa, cuatro niveles de estantería y de pie) más clips de marcha grabados, con dos recompensas adicionales de seguimiento de muñeca. Una pérdida que mantenía la policy cerca de la release se atenuó progresivamente para permitir flexiones profundas. El encoder SMPL no se entrenó, por lo que el control a partir de vídeo humano puede haber derivado. No se dispone de datos sobre número de tokens, composición del dataset ni uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Control de cuerpo completo de un humanoide Unitree G1: locomoción y manipulación coordinadas mediante la misma policy.
- Alcance de objetivos con flexión profunda: estanterías bajas, cuatro niveles de balda, mesas, contenedores tipo tote y objetos en el suelo.
- Marcha y desplazamiento con planificador de velocidad (`planner_sonic.onnx`), gestionado por el controlador C++ de NVIDIA.
- Seguimiento de la orientación de la muñeca mediante dos recompensas añadidas durante el ajuste, aunque el pitch descendente de la muñeca apenas se sigue.
- Integración con ZMQ como entrada de observaciones y salida de comandos, según el ejemplo de despliegue de la model card.
- Sin visión: las tareas de picking dependen de posiciones exactas de objeto leídas del simulador.
- No soporta tool calling, function calling, generación de texto, razonamiento lingüístico ni capacidades multilingües.

## Casos de uso

- Investigación en control whole-body con humanoides: el modelo sirve como punto de partida reproducible en MuJoCo para evaluar políticas de alcance antes de transferirlas a hardware, con el error de mano medido en 5,1 cm sobre 49 clips retenidos.
- Selección de objetos en estanterías bajas: la principal mejora es la tasa de éxito en picks de balda con objetos de 0,3 kg, que pasa de 17/48 a 33/48 clips retenidos, útil para tareas de picking de pieza pequeña en almacén simulado.
- Benchmarking interno de recompensas de RL: el repo incluye `training_config.yaml` y `policy_state_dict.pt`, lo que permite reproducir el ajuste y comparar recompensas de seguimiento de muñeca con la release oficial.
- Formación y prototipado de pipelines Isaac Lab: el ajuste se generó en 1.000 iteraciones, lo que lo convierte en un ejemplo económico de cómo adaptar una policy preentrenada a una tarea concreta sin reentrenar el encoder.
- Validación de controladores C++: al conservar exactamente los nodos de entrada y salida de NVIDIA, el modelo sirve para testear `g1_deploy_onnx_ref`, la integración ZMQ y el planificador de velocidad sin modificar el controlador.
- Recogida de objetos del suelo con flexión: en la tarea de pick en suelo con 0,5 kg, el modelo logra 11/12 frente a 9/12 de la release, útil para escenarios de recogida de carga ligera en simulación aunque la diferencia no es estadísticamente significativa.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados en MuJoCo con el controlador C++ de NVIDIA:

| Test | Release | Fine-tuned |
|---|---|---|
| Error de mano en el objeto, 49 clips retenidos | 9,3 cm | 5,1 cm |
| Error de mano en balda inferior | 16,9 cm | 5,3 cm |
| Error de mano en clips de suelo | 11,3 cm | 9,3 cm |
| Picks en estantería, 48 clips retenidos, 0,3 kg | 17/48 | 33/48 |
| Pick en suelo con flexión, 0,5 kg | 9/12 | 11/12 (sin diferencia significativa) |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio pesa 0,2 GB y la inferencia se ejecuta en el controlador C++ de NVIDIA con ficheros ONNX, por lo que el consumo de memoria de vídeo no está cuantificado en la información proporcionada.
- GPU recomendadas: no disponibles en la model card. La evaluación se hizo en MuJoCo con el controlador C++, sin especificar hardware.
- Inferencia en GPU de consumo: no disponible. Al ser una policy de control en tiempo real, conviene medir la latencia real en el hardware objetivo antes de asumir viabilidad.
- Despliegue: controlador C++ `g1_deploy_onnx_ref` del repositorio NVlabs/GR00T-WholeBodyControl, con entrada ZMQ y planificador `planner_sonic.onnx`. No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / observaciones | Rendimiento en alcance | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `robotrainer/sonic-g1-reach-finetuned` | Policy RL whole-body para Unitree G1, ONNX | Configuración de observaciones de GEAR-SONIC, sin visión | Error de mano 5,1 cm; 33/48 picks en balda | NVIDIA Open Model License | Hugging Face, 0 descargas |
| GEAR-SONIC release (NVIDIA) | Policy RL whole-body para Unitree G1, ONNX | Misma configuración de observaciones | Error de mano 9,3 cm; 17/48 picks en balda | NVIDIA Open Model License | Repositorio NVlabs/GR00T-WholeBodyControl |
| Otras policies de alcance para humanoides | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo probado en simulación (MuJoCo); nunca en un robot físico. La transferencia a hardware real no está validada.
- Caídas en 2 de 32 pruebas de marcha, frente a 0 de 45 de la release; el autor lo marca como problema sin resolver.
- Los pies se desplazan más en alcances al suelo (unos 16 cm frente a 3 cm de la release).
- El pitch descendente de la muñeca apenas se sigue, lo que limita tareas que requieran orientación precisa hacia abajo.
- Sin visión: las pruebas de picking usan una tarea guionizada que lee posiciones exactas del simulador, por lo que no representan condiciones reales con percepción.
- El encoder SMPL no se entrenó, así que el control a partir de vídeo humano puede haber derivado respecto a la release.
- Licencia NVIDIA Open Model License con cláusulas adicionales; revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial o redistribución.
- No es un modelo avalado ni producido por NVIDIA: es un ajuste de terceros sobre la release oficial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia externa de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/robotrainer/sonic-g1-reach-finetuned
- Repositorio de NVIDIA GEAR-SONIC / GR00T-WholeBodyControl: https://github.com/NVlabs/GR00T-WholeBodyControl
- Recordatorio: el resto de enlaces (paper, blog, demo) no aparecen en la información proporcionada.
