# openrobobench/openarm-carton-unfold-into-tube-act

## Resumen

`openrobobench/openarm-carton-unfold-into-tube-act` es una política robótica de imitación entrenada con el algoritmo ACT (Action Chunking Transformer) de LeRobot. La publica OpenRoboBench como referencia para la misión M08 de su banco de evaluación, que consiste en desplegar una caja de cartón hasta convertirla en tubo con un robot bimanual OpenArm v2 en simulación. No es un modelo de lenguaje ni un VLA generalista: es un checkpoint de control motor especializado en una única tarea y se carga con la librería `lerobot` (v0.7.0 o posterior).

El modelo recibe tres cámaras (`camera_wrist_left`, `camera_wrist_right`, `front`) y las 16 posiciones articulares del robot, y devuelve 16 objetivos articulares en forma de chunk de 100 acciones. Se entrenó con 50 demostraciones de la tarea (14.583 fotogramas a 30 fps) durante 10.000 pasos con AdamW y una tasa de 1e-5. Con los pesos completos (51.689.104 parámetros), el repositorio ocupa 0,2 GB y se distribuye en formato safetensors.

Su relevancia ahora es doble: sirve como línea base reproducible del leaderboard de OpenRoboBench (puntuación oficial del 72 %: 144/200 episodios, intervalo del 95 % de 65-78 %) y permite validar el pipeline de inferencia completo (servidor de políticas, conexión y evaluación) sin necesitar un robot físico, porque incluye un kit de simulación ejecutable en Linux o en Mac con Apple Silicon.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone de visión ResNet-18 |
| Parámetros totales | 51.689.104 (según metadatos del Hub) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; chunk de 100 acciones por predicción, 14.583 fotogramas de entrenamiento a 30 fps) |
| Tipos de cuantización | no disponible; el repo solo publica pesos safetensors sin cuantizar |
| Idiomas soportados | no disponible (modelo de robótica; no procesa lenguaje) |
| Licencia | CC BY 4.0 (LeRobot es Apache-2.0 y no se incluye; backbone preentrenado de torchvision bajo BSD-3-Clause) |
| Formato de pesos | safetensors (`model.safetensors`, más normalizadores y preprocesadores en safetensors y JSON) |

## Arquitectura y entrenamiento

ACT (Action Chunking Transformer) es una política de imitación basada en transformer que predice bloques de acciones futuras en lugar de una sola acción por paso. En este caso el chunk es de 100 acciones, el backbone visual es ResNet-18 (la versión de torchvision preentrenada en ImageNet, cuyos pesos quedan integrados en `model.safetensors`, por lo que `pretrained_backbone_weights` está vacío y no se descarga nada al cargar) y el modelo se evaluó en leaderboard con chunks completos, sin ensamblado temporal. Si se activa el ensamblado temporal (`temporal_ensemble_coeff` a 0,05 y `n_action_steps` a 1 en `config.json`), el modelo predice en cada paso: los movimientos resultan más suaves, se recomienda GPU y las misiones precisas pueden perder éxito.

El entrenamiento emplea 50 demostraciones de la tarea `carton_unfold_into_tube` grabadas en simulación (14.583 fotogramas a 30 fps), 10.000 pasos con batch de 8 y optimizador AdamW a 1e-5. La entrada son tres cámaras y las 16 posiciones articulares; la salida, 16 objetivos articulares. No hay datos de RLHF, DPO ni ajuste por preferencias humanas: es puro aprendizaje por imitación supervisado. La tarea pertenece al robot bimanual OpenArm v2 (`openarm-v2`) dentro de la misión M08 del benchmark, y el modelo viene acompañado de preprocesador y postprocesador que incluyen un normalizador de acciones (`policy_preprocessor_step_3_normalizer_processor.safetensors`) y un desnormalizador (`policy_postprocessor_step_0_unnormalizer_processor.safetensors`).

## Capacidades

- Control motor bimanual para una tarea única: desplegar una caja de cartón hasta convertirla en tubo en simulación (`carton_unfold_into_tube`).
- Predicción de chunks de 100 acciones (16 objetivos articulares) con entrenamiento por imitación (ACT).
- Percepción multimodal compuesta: tres vistas de cámara (`camera_wrist_left`, `camera_wrist_right`, `front`) junto con el estado propioceptivo (16 posiciones articulares).
- Ejecución autónoma de la tarea durante episodios completos con el servidor de políticas de LeRobot (`lerobot-policy-server`).
- Modo de ejecución opcional con ensamblado temporal para trayectorias más suaves.
- Evaluación reproducible sin robot físico mediante el kit de simulación de OpenRoboBench (`run_public_seeds.py`) en Linux o Mac con Apple Silicon.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo ni visión general: es exclusivamente una política de control.

## Casos de uso

- **Puesta a punto de un pipeline de control robótico**: ejecutar `lerobot-policy-server --model.repo_or_path` con los episodios de práctica del kit de simulación para verificar la conexión al servidor, el formato de observaciones y el proceso de evaluación antes de invertir en entrenar una política propia.
- **Línea base comparativa en el leaderboard**: usar los 72 % de éxito (144/200 episodios, rango 65-78 %) como referencia para decidir si un checkpoint propio, entrenado con LeRobot, supera la línea base oficial de la misión M08.
- **Generación de datos sintéticos y aumento de demostraciones**: desplegar la política en el simulador para grabar episodios ejecutados y comparar divergencias frente a las 50 demostraciones originales, lo que ayuda a identificar puntos de fallo de la tarea antes de recoger más datos reales.
- **Depuración de preprocesadores y normalizadores**: los ficheros `policy_preprocessor.json`, `policy_postprocessor.json` y los safetensors de normalización y desnormalización permiten reproducir el rango de acciones esperado y verificar que un pipeline de entrada (cámaras + posiciones articulares) cumple exactamente las convenciones del modelo.
- **Formación sobre ACT y chunking de acciones**: el repositorio es un ejemplo completo y autocontenido (configuración, pesos, normalizadores, receta de entrenamiento y evaluación reproducible) para explicar cómo funciona el chunking de acciones de ACT y cuándo conviene activar el ensamblado temporal.
- **Pruebas de integración en laboratorio de robótica bimanual**: validar el controlador OpenArm v2 y la integración con LeRobot contra una política conocida antes de sustituirla por un modelo propio, reduciendo el número de variables al diagnosticar fallos del sistema.
- **Demostración de evaluación desacoplada con juez común**: emplear el mismo juez que el leaderboard oficial para comparar políticas con el mismo protocolo y sin infraestructura de robot físico.

## Benchmarks y rendimiento

| Benchmark / métrica | Resultado | Notas |
|---|---|---|
| Misión OpenArm M08 (carton_unfold_into_tube), semillas ocultas | 72 % (144/200 episodios) | Rango del 95 %: 65-78 %; evaluado con chunks de 100 acciones sin ensamblado temporal |
| MMLU, HumanEval, GSM8K y similares | no disponible | No aplican: no es un modelo de lenguaje |

## Requisitos de hardware

- **Entrenamiento**: 10.000 pasos, batch 8 y modelo de 51,7 M de parámetros; con una GPU consumer de gama media (por ejemplo RTX 3060 o superior) y 8-12 GB de VRAM debería ser suficiente, aunque no se publican requisitos oficiales.
- **Inferencia en modo chunks (leaderboard)**: el repositorio ocupa 0,2 GB y los pesos completos son de 51,7 M de parámetros, por lo que cabe con holgura en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU; el README indica explícitamente que el kit de práctica funciona en CPU cuando no hay NVIDIA (`UV_TORCH_BACKEND=auto`) y también en Mac con Apple Silicon.
- **Inferencia con ensamblado temporal** (`temporal_ensemble_coeff` 0,05 y `n_action_steps` 1): el autor recomienda GPU porque predice en cada paso.
- **GPU recomendadas**: no hay recomendaciones oficiales específicas (A100, H100, RTX 4090, etc.). Por tamaño, cualquier GPU con al menos 2-4 GB de VRAM sería suficiente; el factor limitante no es el modelo, sino el entorno de simulación de la tarea.
- **Despliegue**: `lerobot-policy-server` de LeRobot v0.7.0 (`lerobot-policy-server --config_path=server.yaml --model.repo_or_path=...`), con evaluación mediante `run_public_seeds.py --policy ... --episodes 10 --video out/` del kit `openarm_v2_sim.carton_unfold_into_tube.tar.gz`. Requiere `uv` 0.8 o superior y Python 3.12.
- **Latencia y throughput**: no disponible. No se publican cifras de tiempo por chunk ni de episodios por minuto.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / chunk | Rendimiento | Licencia |
|---|---|---|---|---|---|
| openrobobench/openarm-carton-unfold-into-tube-act | ACT (ResNet-18) para tarea única OpenArm M08 | 51,7 M | Chunk de 100 acciones; 14.583 fotogramas de entrenamiento | 72 % (144/200) en la misión M08 | CC BY 4.0 |
| Otras políticas ACT de LeRobot | ACT para otras tareas | no disponible | no disponible | no disponible | Apache-2.0 (LeRobot) |
| Políticas VLA generalistas (uso habitual en robótica bimanual) | VLA transformer | no disponible | no disponible | no disponible | dependiente del modelo |
| Otras líneas base del leaderboard OpenRoboBench | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay en la información disponible un listado de modelos comparables concretos con sus cifras, por lo que no se puede elaborar una comparativa numérica fiable. La única referencia sólida es que este checkpoint es la línea base de referencia de la misión M08 y que cualquier política enviada al leaderboard se evalúa con el mismo juez y el mismo protocolo.

## Limitaciones y advertencias

- **Especialización extrema**: el modelo solo ejecuta `carton_unfold_into_tube` con OpenArm v2. No generaliza a otras tareas, objetos, robots ni entornos fuera de los simulados y no debe usarse como política general.
- **Alucinación y robustez**: en imitación robótica, el riesgo no es la alucinación textual sino el fallo de la trayectoria. Con solo 50 demostraciones (14.583 fotogramas) y 10.000 pasos, la cobertura de condiciones es limitada; el rango de confianza del 95 % (65-78 %) indica una variabilidad de más de 10 puntos porcentuales entre semillas ocultas.
- **Sin soporte de lenguaje ni idiomas**: no procesa texto ni instrucciones, por lo que no es aplicable a tareas con entrada en lenguaje natural.
- **Sesgos del entorno simulado**: el modelo aprendió de grabaciones en simulación; diferencias de dinámica, iluminación o cámara respecto al entorno real no están cubiertas. El autor lo presenta únicamente como referencia de evaluación en simulador.
- **Licencia y atribución**: los pesos y la configuración se publican bajo CC BY 4.0, con la atribución exigida «OpenRoboBench baseline (openarm_m08_act)». LeRobot (Apache-2.0) no se incluye en el repositorio; el backbone preentrenado procede de torchvision (BSD-3-Clause) y sus pesos están dentro de `model.safetensors`.
- **Configuración de inferencia**: en leaderboard se usa chunk completo de 100 acciones sin ensamblado temporal. Activar el ensamblado cambia el comportamiento (más suave, requiere GPU y puede reducir el éxito en misiones precisas), así que los resultados no serían comparables si se modifica.
- **Compatibilidad de librería**: requiere LeRobot v0.7.0 o superior; versiones anteriores pueden no cargar `policy_preprocessor.json`/`policy_postprocessor.json` correctamente.
- **Métricas ausentes**: no se publican requisitos de hardware detallados, latencias ni throughput, lo que complica planificar despliegues en producción.
- **Procedencia de los enlaces**: los resultados de búsqueda web proporcionados no contienen enlaces relevantes del modelo (solo páginas generales de YouTube); toda la información técnica procede de la model card y de la URL de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/openrobobench/openarm-carton-unfold-into-tube-act
- Misión M08 en OpenRoboBench (leaderboard y evaluación oficial): https://openrobobench.org/board/12?utm_source=huggingface&utm_medium=card
- Página principal de OpenRoboBench: https://openrobobench.org
- Página de envío (para descargar `server.yaml`): https://openrobobench.org/submit
- Guía paso a paso: https://openrobobench.org/guide
- Kit de práctica de simulación: https://openrobobench.org/kits/openarm_v2_sim.carton_unfold_into_tube.tar.gz
- Dataset de entrenamiento: openrobobench/openarm-carton-unfold-into-tube (referenciado en los metadatos del modelo)
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
