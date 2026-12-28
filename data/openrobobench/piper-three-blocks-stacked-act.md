# openrobobench/piper-three-blocks-stacked-act

## Resumen

OpenRoboBench piper-three-blocks-stacked-act es una política de robótica (policy) desarrollada por OpenRoboBench como referencia base de la misión pública **PiPER Mission M10** dentro de su plataforma de evaluación de robótica simulada. Implementa la arquitectura **ACT** (Action Chunking with Transformers) sobre LeRobot, con un backbone visual ResNet-18 y un total de 51,67 millones de parámetros, y resuelve una tarea concreta de manipulación robótica: apilar tres bloques con un brazo robótico PiPER de Agilex en simulación.

El modelo no está orientado a competir por el primer puesto del leaderboard: su propósito es servir como línea base para verificar que la infraestructura de evaluación, el servidor de políticas y la conexión funcionan correctamente antes de sustituirlo por un policy propio. Aun así, alcanza un **66 % de éxito** (131/200 episodios) en las semillas ocultas de la evaluación oficial.

Es relevante ahora porque forma parte de un benchmark abierto de robótica basado en simulación que cualquiera puede ejecutar en local (Linux o Mac con Apple Silicon) sin robot físico, y porque proporciona una cadena completa de referencia (dataset, pesos, preprocesadores, script de evaluación) disponible bajo licencia permisiva CC BY 4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con backbone visual ResNet-18 |
| Parámetros totales | 51.670.663 (~51,7 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política robótica; chunk de 100 acciones por predicción) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (model.safetensors); metadatos y procesadores en JSON y safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ACT de LeRobot: un transformer que predice chunks de acciones (100 acciones en cada inferencia para la configuración oficial del leaderboard) a partir de observaciones visuales. Concretamente, toma imágenes de dos cámaras (frontal y de muñeca) procesadas por un backbone ResNet-18 inicializado desde pesos ImageNet de torchvision (BSD-3-Clause) y 7 posiciones articulares como entrada, y produce 7 objetivos articulares como salida. El backbone entrenado está incluido en `model.safetensors`, por lo que `pretrained_backbone_weights` está vacío y no se descarga nada adicional al cargar el modelo.

El entrenamiento se realizó sobre **357 demostraciones** de la misión grabadas en simulación, con un total de **187.687 fotogramas a 30 fps**, durante **20.000 pasos** con batch de 16, optimizador AdamW y tasa de aprendizaje de 1e-05. No se indica en la documentación el uso de RLHF ni DPO; el modelo es de imitación supervisada por chunking de acciones. La configuración oficial ejecuta chunks completos de 100 acciones sin ensamblado temporal, aunque el propio modelo permite activar *temporal ensembling* en `config.json` (`temporal_ensemble_coeff` a 0,05 y `n_action_steps` a 1), a costa de requerir GPU y de poder perder precisión en la tarea.

## Capacidades

- Predicción de trayectorias de control articular para un brazo robótico PiPER (Agilex): salida de 7 objetivos articulares.
- Procesamiento de entrada multimodal compuesta por dos cámaras (frontal y de muñeca) y 7 posiciones articulares.
- Ejecución de maniobras de manipulación en tarea de apilamiento de tres bloques en simulación.
- Inferencia por chunks de 100 acciones, con opción de ensamblado temporal configurable.
- Compatibilidad con el servidor de políticas de LeRobot (`lerobot-policy-server`) a partir de LeRobot v0.7.0.
- Evaluación reproducible sin robot físico mediante el kit de simulación y los scripts públicos de OpenRoboBench.
- No dispone de capacidades de lenguaje, generación de texto, visión general, tool calling ni razonamiento multi-paso: es una política de control cerrada a la tarea.

## Casos de uso

- **Validación de infraestructura de evaluación**: se usa como política de referencia para comprobar que el servidor LeRobot, la conexión con el evaluador y el script de semillas públicas funcionan antes de evaluar un modelo propio.
- **Punto de partida para fine-tuning de tareas de apilamiento**: sirve como inicialización de una política ACT propia sobre el dataset `openrobobench/piper-three-blocks-stacked`, acelerando el entrenamiento con 20.000 pasos de referencia ya realizados.
- **Generación de datos y reproducción de experimentos en simulación**: permite ejecutar la misión M10 y grabar vídeos de episodios (`--video out/`) para análisis cualitativo de fallos de manipulación.
- **Benchmarking comparativo entre políticas**: al tener una puntuación oficial de 131/200 episodios, cualquier política nueva puede compararse frente a esta línea base dentro del leaderboard de OpenRoboBench.
- **Investigación en imitación por chunking de acciones**: permite estudiar el efecto del ensamblado temporal (`temporal_ensemble_coeff`) frente a chunk completo sin ensamblado en tareas de precisión.
- **Prototipado de despliegue LeRobot en entornos simulados**: sirve como referencia mínima de integración entre `lerobot-policy-server`, `config.json` y procesadores pre/post de normalización.
- **Docencia en robótica de manipulación**: el kit local con `uv` y `run_public_seeds.py` permite a estudiantes reproducir una evaluación robótica completa sin hardware.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Notas |
|---|---|---|---|
| OpenRoboBench PiPER Mission M10 (evaluación oficial) | Tasa de éxito | 66 % (131/200 episodios) | Intervalo del 95 %: 59–72 %, semillas ocultas, chunks de 100 acciones sin ensamblado temporal |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval, GSM8K u otros) en la información disponible; se trata de un modelo de robótica y esas métricas no aplican.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la documentación. El tamaño del repositorio es de 0,2 GB y el modelo tiene ~51,7 M de parámetros, por lo que en fp32 ocupa del orden de 0,2 GB en pesos, más el estado de inferencia.
- **GPU recomendadas**: no se indican modelos concretos. Se recomienda GPU para la inferencia paso a paso (con *temporal ensembling* activado) y el procedimiento de evaluación soporta CUDA cuando hay driver NVIDIA, con alternativa CPU.
- **CPU**: la inferencia por chassis de 100 acciones sin ensamblado temporal está pensada para ejecutarse en local, incluso con el build CPU de PyTorch.
- **Consumer GPU**: por tamaño, cualquier GPU con ~1 GB o más debería ser suficiente, aunque no hay datos oficiales confirmados.
- **Opciones de despliegue**: LeRobot v0.7.0 mediante `lerobot-policy-server --model.repo_or_path=<ruta>`; evaluación local con el kit `piper_sim.three_blocks_stacked_piper` (requiere `uv` 0.8 o superior y Python 3.12).
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / Horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| openrobobench/piper-three-blocks-stacked-act | Actuación robótica (ACT) | 51,67 M | Chunk de 100 acciones | 66 % en M10 | CC BY 4.0 | Hugging Face / OpenRoboBench |
| Otros modelos en el leaderboard M10 | Actuación robótica | no disponible | no disponible | no disponible | no disponible | OpenRoboBench |
| Alternativas ACT generales de LeRobot | Actuación robótica | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No hay alternativas equivalentes descritas en la información proporcionada, por lo que la comparativa detallada queda como no disponible.

## Limitaciones y advertencias

- **Modelo muy especializado**: solo resuelve la tarea de apilamiento de tres bloques con brazo PiPER en simulación; no generaliza a otras tareas, robots ni entornos sin reentrenamiento.
- **Tasa de error no despreciable**: 66 % de éxito implica aproximadamente uno de cada tres episodios fallido; su uso como política de referencia no es adecuado para aplicaciones reales sin mejora.
- **Sin datos de sesgo**: no se documentan sesgos ni distribución del dataset más allá del número de episodios y fotogramas.
- **Riesgo de alucinación**: no aplica en el sentido habitual, pero sí existe riesgo de trayectorias erráticas o de control impreciso en estados fuera de distribución.
- **Idioma**: no aplica; el modelo no procesa lenguaje.
- **Licencia**: CC BY 4.0, permite uso comercial con atribución ("OpenRoboBench baseline (piper_m10_act)"). LeRobot (Apache-2.0) no se incluye en el repositorio; el backbone parte de ResNet-18 de torchvision (BSD-3-Clause).
- **Configuración sensible**: activar *temporal ensembling* mejora la suavidad del movimiento, pero requiere GPU y puede reducir la tasa de éxito en misiones de precisión.
- **Compatibilidad**: requiere LeRobot v0.7.0 y el kit de simulación correspondiente; cambios en la versión de LeRobot pueden romper la carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openrobobench/piper-three-blocks-stacked-act
- Página de la misión M10 y leaderboard: https://openrobobench.org/board/15
- Guía de OpenRoboBench: https://openrobobench.org/guide
- Página de envío de modelos: https://openrobobench.org/submit
- Plataforma OpenRoboBench: https://openrobobench.org
- Kit de simulación: https://openrobobench.org/kits/piper_sim.three_blocks_stacked_piper.tar.gz
- Dataset: https://huggingface.co/datasets/openrobobench/piper-three-blocks-stacked
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
