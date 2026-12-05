# wonjin-shin/gr00t-n1.7-robotwin-rotate_qrcode-simcosmos-aug

## Resumen

GR00T N1.7 Robotwin Rotate QRCode SimCosmos Aug es un ajuste fino del modelo fundacional de robotica NVIDIA Isaac GR00T N1.7-3B, desarrollado por el usuario wonjin-shin a partir del modelo base de NVIDIA. Se trata de un modelo de vision-lenguaje-accion (VLA) especializado en la manipulacion bimanual de un robot tipo ALOHA para la tarea `rotate_qrcode` del benchmark RoboTwin 2.0, que consiste en girar un codigo QR con dos brazos. El modelo resuelve el problema del sim-to-real y de la escasez de datos de demostracion mediante aumento de datos sinteticos generados con el pipeline Cosmos3 de NVIDIA.

El checkpoint incorpora una receta de aumento de datos denominada v9clut, que combina 50 demostraciones limpias con 68 episodios sinteticos generados por simulacion y por el modelo de transferencia Cosmos3-Nano-Sim-Transfer. Segun la model card, esta receta eleva la tasa de exito del 14% (baseline con datos limpios) al 56% en configuracion Easy y del 3% al 36% en configuracion Hard, sobre 100 episodios de evaluacion con instrucciones no vistas. Es relevante para investigadores en robotica que trabajan en el eje sim-to-real y en el uso de modelos generativos de video como fuente de datos de entrenamiento.

Arquitectura basada en el backbone vision-lenguaje Cosmos-Reason2-2B congelado y una cabeza de accion DiT con flow matching entrenada, sobre un total de 3B parametros. El repositorio ocupa 6,9 GB en formato safetensors y se distribuye bajo la NVIDIA Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: backbone vision-lenguaje Cosmos-Reason2-2B (congelado) + cabeza de accion DiT con flow matching |
| Parametros totales | 3B (modelo base GR00T-N1.7-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,9 GB |
| Embodiment | NEW_EMBODIMENT con robotwin_aloha_config.py (ALOHA bimanual) |
| Horizonte de accion | 16 pasos |
| Camaras | cam_high / cam_left_wrist / cam_right_wrist |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Isaac GR00T N1.7-3B, un modelo fundacional de robotica con arquitectura VLA. En el ajuste fino se congela el backbone vision-lenguaje Cosmos-Reason2-2B y se entrena unicamente la cabeza de accion basada en Diffusion Transformer (DiT) con flow matching. La configuracion de embodiment es `NEW_EMBODIMENT` definida en `robotwin_aloha_config.py`, con 6 articulaciones de brazo en coordenadas relativas mas pinza absoluta por brazo, horizonte de accion de 16 pasos y tres camaras (alta y munecas izquierda y derecha).

El entrenamiento se realizo durante 10.000 pasos con batch global de 64 sobre 2 GPUs NVIDIA B300, guardando checkpoints cada 2.500 pasos. El checkpoint publicado (checkpoint-10000) se selecciono sobre una semilla de validacion separada en configuracion Hard con 50 episodios. Los datos de entrenamiento combinan 50 demostraciones limpias de RoboTwin 2.0 con 68 episodios sinteticos generados mediante simulacion y el modelo Cosmos3-Nano-Sim-Transfer (receta v9clut). No se documenta en la informacion disponible el uso de RLHF ni DPO; el ajuste se limita a la cabeza de accion supervisada.

## Capacidades

- Manipulacion robotica bimanual: ejecuta la tarea `rotate_qrcode` con un robot ALOHA de dos brazos y tres camaras.
- Control de accion continuo: predice 16 pasos de accion por inferencia (6 articulaciones relativas mas pinza absoluta por brazo).
- Seguimiento de instrucciones en lenguaje natural: entrenado y evaluado con instrucciones no vistas.
- Percepcion visual multi-camara: integra vistas de camara alta y de ambas munecas.
- Transferencia sim-to-real: disenado para generalizar desde datos de simulacion y sinteticos a escenarios reales.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, capacidades multilingues ni modo thinking en la informacion disponible.

## Casos de uso

- Investigacion en sim-to-real para robotica: el modelo sirve como referencia reproducible para medir cuanto mejora la tasa de exito al anadir datos sinteticos generados por Cosmos3, con una receta y un log de experimentos publicos.
- Benchmarking de politicas VLA: permite comparar recetas de aumento de datos sobre la tarea `rotate_qrcode` de RoboTwin 2.0 con una evaluacion estandarizada (seed 0, 100 episodios, instrucciones no vistas).
- Aumento de datos con modelos generativos de video: el pipeline Cosmos3-Nano-Sim-Transfer se puede reutilizar para generar episodios sinteticos de otras tareas de manipulacion con pocas demostraciones reales.
- Prototipado de control bimanual en laboratorio: el modelo se puede desplegar como servidor de politica GR00T y conectarse a `eval_policy.py` para validar rapidamente variantes de configuracion de embodiment.
- Docencia y divulgacion en robotica: al ser un ajuste fino acotado de un modelo fundacional abierto, sirve para ilustrar el flujo completo de entrenamiento de una cabeza de accion con flow matching.
- Base para ajustes finos en tareas similares: la configuracion ALOHA y el formato de acciones pueden reutilizarse para otras tareas de RoboTwin 2.0 que compartan embodiment.

## Benchmarks y rendimiento

Evaluacion en RoboTwin 2.0 `rotate_qrcode`, seed 0, 100 episodios por configuracion, instrucciones no vistas. Tasa de exito en porcentaje:

| Datos de entrenamiento | Easy | Hard | Experimento |
|---|---|---|---|
| 50 demostraciones limpias (baseline) | 14 | 3 | v1 model repo |
| 50 limpias + aumento Cosmos3 (v1) | 49 | 13 | v1 model repo |
| 50 limpias + v9clut (este checkpoint) | 56 | 36 | EXP-087 |

La comparacion de la tercera fila frente a v1 sobre las mismas 100 escenas (test de McNemar) reporta una mejora de +24 puntos en Hard con p<0,001. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo VLA de robotica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 6,9 GB en safetensors, por lo que en precision completa se requiere al menos esa cantidad mas el overhead de activaciones y del servidor de politica.
- GPU de entrenamiento documentadas: 2 x NVIDIA B300 (10.000 pasos, batch global 64).
- GPU recomendadas para inferencia: no disponible; por el tamano (3B) es plausible su ejecucion en GPUs de datacenter tipo A100 o H100, pero no se documenta.
- Viabilidad en GPU de consumo: no disponible; no se confirma que quepa en RTX 4090 u otras GPUs consumer.
- Opciones de despliegue: servidor de politica GR00T integrado con `eval_policy.py` de RoboTwin 2.0; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la evaluacion ejecuta 8 pasos de accion por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GR00T N1.7 rotate_qrcode v9clut) | 3B | rotate_qrcode (ALOHA bimanual) | no disponible | NVIDIA Open Model License | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B (base) | 3B | robotica generalista VLA | no disponible | NVIDIA Open Model License | Hugging Face (NVIDIA) |
| wjwjwjwj/gr00t-n1.7-robotwin-rotate_qrcode-cosmos-aug (v1) | 3B | rotate_qrcode (ALOHA bimanual) | no disponible | NVIDIA Open Model License | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada mas alla de las cifras de la tabla de evaluacion anterior, que ya incluye al baseline y a v1 sobre la misma tarea.

## Limitaciones y advertencias

- Especializacion extrema: el modelo esta ajustado solo para la tarea `rotate_qrcode` con el embodiment ALOHA de RoboTwin 2.0; no es un modelo generalista y no se espera que funcione en otras tareas sin reentrenamiento.
- Dependencia del simulador: la evaluacion se realiza en RoboTwin 2.0; no se documenta validacion en robot real, por lo que la transferencia sim-to-real efectiva no esta cuantificada.
- Datos de entrenamiento muy reducidos: 50 demostraciones limpias mas 68 sinteticas; el riesgo de sobreajuste a las escenas de evaluacion es relevante pese a la seleccion sobre semilla de validacion separada.
- Sesgos conocidos: no disponible; no se documenta analisis de sesgos.
- Riesgo de alucinacion: no disponible en el sentido de generacion de texto; en el dominio de accion, el modelo puede producir trayectorias no validas fuera de la distribucion de entrenamiento.
- Idiomas: no disponible; no se documenta cobertura multilingue de las instrucciones.
- Restricciones de licencia: se distribuye bajo NVIDIA Open Model License, que impone condiciones de uso comercial; es necesario revisar el texto completo antes de un despliegue productivo. Los datos de RoboTwin 2.0 son MIT y los videos sinteticos de Cosmos3 usan OpenMDW 1.1.
- Madurez: repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia; no hay evidencia de uso comunitario ni mantenimiento.
- Ausencia de datos tecnicos: no se documentan cuantizaciones, contexto, latencia ni requisitos de VRAM, lo que dificulta planificar un despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wonjin-shin/gr00t-n1.7-robotwin-rotate_qrcode-simcosmos-aug
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Checkpoint v1 de referencia: https://huggingface.co/wjwjwjwj/gr00t-n1.7-robotwin-rotate_qrcode-cosmos-aug
- Dataset de entrenamiento: https://huggingface.co/datasets/wjwjwjwj/robotwin-rotate_qrcode-clean50-simcosmos68-gr00t
- Codigo y log de experimentos: https://github.com/nota-github/xpu-gr00t-aug-recipe
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
