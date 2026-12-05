# wonjin-shin/gr00t-n1.7-robotwin-move_can_pot-simcosmos-aug

## Resumen

GR00T N1.7-3B RoboTwin `move_can_pot` (sim-cosmos-aug) es un ajuste fino del modelo fundacional de robótica NVIDIA Isaac GR00T N1.7-3B, publicado por el usuario wonjin-shin. Se trata de un modelo de tipo vision-language-action (VLA) especializado en la tarea de manipulación bimanual `move_can_pot` del benchmark RoboTwin 2.0, que consiste en mover una olla y una lata con dos brazos. El modelo parte de la arquitectura de GR00T N1.7, con un backbone de visión-lenguaje Cosmos-Reason2-2B congelado y una cabeza de acción DiT entrenada con flow matching, y ha sido ajustado mediante un pipeline de aumento de datos sintéticos generados con el simulador NVIDIA Cosmos3-Nano-Sim-Transfer.

La relevancia de esta ficha es doble. Por un lado, demuestra una receta concreta de sim-to-real mediante aumento de datos generativo: el autor reporta una mejora en la tasa de éxito del benchmark frente al ajuste fino con datos limpios (44 % vs 34 % en Easy, 39 % vs 0 % en Hard, sobre 100 episodios). Por otro, la comparación estadística con su versión anterior (McNemar, p=0.35 en Easy y p=0.85 en Hard) indica que la mejora de esta v6 respecto a la v1 está dentro del ruido estadístico, un dato importante para quien evalúe la reproducibilidad de estas técnicas.

Se distribuye en formato safetensors con un tamaño de repositorio de 6.9 GB, licencia NVIDIA Open Model License y pipeline de robótica. No está pensado para uso general de texto, sino como política de control para un embodiment concreto (ALOHA bimanual de RoboTwin).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: backbone vision-lenguaje Cosmos-Reason2-2B (congelado) + cabeza de acción DiT con flow matching |
| Parametros totales | 3B (según nomenclatura del modelo base GR00T-N1.7-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a instrucciones de tarea, no a texto general) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | safetensors |
| Embodiment | `NEW_EMBODIMENT` con `robotwin_aloha_config.py` |
| Horizonte de acción | 16 pasos |
| Cámaras de entrada | cam_high, cam_left_wrist, cam_right_wrist |
| Acciones | 6 articulaciones de brazo relativas + gripper absoluto por brazo |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GR00T N1.7-3B: un backbone de visión-lenguaje Cosmos-Reason2-2B que permanece congelado durante el ajuste fino y una cabeza de acción basada en un Diffusion Transformer (DiT) entrenada con flow matching. La cabeza genera secuencias de acciones de horizonte 16 para un embodiment bimanual tipo ALOHA, con 6 articulaciones relativas más gripper absoluto por brazo, y consume tres cámaras (vista superior y dos muñecas). El ajuste fino se realizó durante 10 000 pasos con batch global de 64 sobre 2 GPU NVIDIA B300, guardando checkpoints cada 2500 pasos; el checkpoint publicado es el 10 000, seleccionado sobre una semilla de validación separada (Hard, 50 episodios).

La innovación principal está en los datos de entrenamiento, no en la arquitectura. El autor combina 50 demostraciones limpias de RoboTwin 2.0 con datos aumentados generados por dos vías: salidas del simulador y vídeos sintetizados con NVIDIA Cosmos3-Nano-Sim-Transfer, filtrados por un criterio de recuento de objetos (variante v6, "sim composite + object-count filter"). El dataset resultante se publica como `wjwjwjwj/robotwin-move_can_pot-clean50-simcosmos68-gr00t`. La receta completa y el registro del experimento (EXP-073) están en el repositorio de GitHub del autor.

## Capacidades

- Control robótico bimanual para la tarea `move_can_pot`: genera trayectorias de acción de 16 pasos a partir de observaciones visuales de tres cámaras e instrucciones de tarea.
- Seguimiento de instrucciones en lenguaje natural dentro del dominio de la tarea, incluyendo instrucciones no vistas durante el entrenamiento (evaluación con "unseen instructions").
- Percepción visual multi-cámara: procesa simultáneamente vista central y dos vistas de muñeca.
- Generalización a variaciones de escena mediante aumento de datos sintéticos (composición en simulador y transferencia generativa con Cosmos3).
- No se documentan capacidades de tool calling, agentes multi-paso, matemáticas, código ni generación de texto general; el modelo es una política de acción, no un asistente conversacional.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en manipulación bimanual: servir como política de referencia para la tarea `move_can_pot` de RoboTwin 2.0 y comparar recetas de aumento de datos sobre una base común.
- Estudio de sim-to-real con datos generativos: replicar el pipeline Cosmos3 + filtrado por recuento de objetos para medir cuánto de la mejora proviene de los datos sintéticos y cuánto del ruido estadístico.
- Evaluación de robustez ante instrucciones no vistas: el checkpoint está evaluado explícitamente con instrucciones no presentes en entrenamiento, lo que lo hace útil para medir generalización lingüística en políticas VLA.
- Punto de partida para ajustes finos en otras tareas de RoboTwin: la configuración de embodiment (`robotwin_aloha_config.py`) y el horizonte de acción son reutilizables para tareas similares del mismo benchmark.
- Docencia y reproducción de experimentos: el repositorio de GitHub incluye la receta y el registro completo, lo que permite reproducir el ajuste en hardware similar (2 GPU B300) o adaptarlo.
- Análisis metodológico de significación estadística: el uso de la prueba de McNemar sobre las mismas 100 escenas es un ejemplo práctico de cómo reportar mejoras en robótica sin sobreinterpretar diferencias pequeñas.

## Benchmarks y rendimiento

Evaluación en RoboTwin 2.0 `eval_policy.py` con servidor de política GR00T, 8 pasos de acción ejecutados por inferencia, instrucciones no vistas, semilla 0, 100 episodios por configuración. Tasa de éxito en porcentaje:

| Configuración de entrenamiento | Easy | Hard |
|---|---|---|
| 50 demostraciones limpias (baseline) | 34 | 0 |
| 50 limpias + aumento Cosmos3 (v1) | 41 | 35 |
| 50 limpias + v6 sim composite + filtro de recuento (este checkpoint) | 44 | 39 |

Comparación de este checkpoint frente a v1 sobre las mismas 100 escenas (prueba de McNemar): Easy +7 puntos, p=0.35; Hard +2 puntos, p=0.85. Es decir, la diferencia está dentro del ruido estadístico. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es esperable al tratarse de una política robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 6.9 GB en safetensors, por lo que en precisión completa se requiere al menos ese orden de magnitud más el overhead del servidor de política y de las tres cámaras.
- GPU de entrenamiento utilizadas: 2 × NVIDIA B300 con batch global 64 durante 10 000 pasos.
- GPU recomendadas para inferencia: no disponibles en la documentación; por tamaño (3B) es plausible en GPU de datacenter tipo A100/H100, pero no se confirma.
- ¿Cabe en GPU de consumo? No confirmado. El tamaño de pesos (6.9 GB) sugiere que podría caber en GPUs con 12-16 GB, pero no hay datos publicados de cuantización ni de ejecución en consumer.
- Opciones de despliegue: servidor de política GR00T integrado con `eval_policy.py` de RoboTwin 2.0; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política VLA de este tipo).
- Latencia y throughput: no disponibles; la evaluación ejecuta 8 pasos de acción por inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GR00T N1.7 RoboTwin move_can_pot v6) | 3B | no disponible | move_can_pot bimanual | NVIDIA Open Model License | Hugging Face |
| GR00T N1.7-3B base (nvidia/GR00T-N1.7-3B) | 3B | no disponible | VLA generalista | NVIDIA Open Model License | Hugging Face |
| v1 del mismo autor (gr00t-n1.7-robotwin-move_can_pot-cosmos-aug) | 3B | no disponible | move_can_pot bimanual | NVIDIA Open Model License | Hugging Face |
| Baseline con 50 demostraciones limpias | 3B | no disponible | move_can_pot bimanual | no disponible | referenciado en la model card |

La comparación más informativa es interna: frente a la v1, la v6 mejora 3 puntos en Easy y 4 en Hard, pero sin significación estadística. Frente al baseline limpio, la mejora es grande y clara (Hard pasa de 0 % a 39 %). No se dispone de comparación con otros modelos VLA de terceros en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: el modelo está ajustado para una única tarea (`move_can_pot`) y un único embodiment (ALOHA de RoboTwin); no es un VLA generalista.
- Mejora no significativa frente a v1: la diferencia con la versión anterior está dentro del ruido estadístico según la propia prueba de McNemar reportada por el autor; conviene no presentarla como una mejora consolidada.
- Evaluación limitada: 100 episodios por configuración y una sola semilla (seed 0); no hay evaluación en hardware real, solo en simulación.
- Riesgo de sobreajuste al benchmark: el checkpoint se seleccionó sobre una semilla de validación Hard, lo que puede introducir un sesgo de selección favorable en la métrica reportada.
- Idiomas y contexto: no disponibles; no debe usarse como modelo de lenguaje.
- Licencia: NVIDIA Open Model License, con términos específicos que deben revisarse antes de uso comercial; los datos de entrenamiento combinan RoboTwin 2.0 (MIT) y vídeos de Cosmos3 (OpenMDW 1.1), con obligaciones de atribución potencialmente aplicables.
- Sin datos de cuantización ni de latencia: no hay garantías publicadas de despliegue en hardware de consumo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wonjin-shin/gr00t-n1.7-robotwin-move_can_pot-simcosmos-aug
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Checkpoint v1 del mismo autor: https://huggingface.co/wjwjwjwj/gr00t-n1.7-robotwin-move_can_pot-cosmos-aug
- Dataset de entrenamiento: https://huggingface.co/datasets/wjwjwjwj/robotwin-move_can_pot-clean50-simcosmos68-gr00t
- Código y registro del experimento: https://github.com/nota-github/xpu-gr00t-aug-recipe
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
