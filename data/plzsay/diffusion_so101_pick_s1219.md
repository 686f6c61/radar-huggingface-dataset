# plzsay/diffusion_so101_pick_s1219

## Resumen

`plzsay/diffusion_so101_pick_s1219` es una política de difusión (diffusion policy) entrenada con LeRobot para una tarea de pick-and-place de un cubo con el brazo robótico SO-101, usando una única cámara de muñeca a 640x480. Lo desarrolla el usuario `plzsay` (equipo g1 de la Universidad de Hansung) como proyecto final de robótica de 2026, y se publica bajo licencia Apache 2.0.

No es un modelo de lenguaje: es un modelo de control robótico que predice secuencias de acciones de 6 articulaciones a partir de observaciones visuales y del estado del robot. Su relevancia es práctica: sirve como referencia reproducible de un pipeline completo de imitación con LeRobot (dataset, entrenamiento, checkpoint y comando de ejecución en el robot real) para quien quiera replicar o adaptar una política de difusión en un brazo de bajo coste.

El checkpoint ocupa 1,1 GB en el repositorio y tiene 262.962.502 parámetros según los metadatos del Hub. La evaluación se realizó en el robot real con 10 ejecuciones (5 en posiciones entrenadas y 5 en posiciones no vistas), contando cualquier intervención humana como fallo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion policy con backbone visual ResNet-18 y planificador DDIM |
| Parámetros totales | 262.962.502 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; horizonte de predicción de 64 pasos) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de robótica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Pipeline | robotics |
| Tamaño del repositorio | 1,1 GB |
| Horizonte / n_action_steps / n_obs_steps | 64 / 32 / 2 |
| Planificador de ruido | DDIM |
| Pasos de entrenamiento / inferencia | 100 / 10 |
| Entrenamiento | 20.000 pasos, batch 8, lr 0,0001, seed 1000 |
| Dataset | plzsay/so101_pick_s1219 |
| Entrada | cámara de muñeca 640x480 + estado de 6 articulaciones |
| Salida | acción de 6 articulaciones |

## Arquitectura y entrenamiento

El modelo sigue el esquema de diffusion policy: un backbone visual ResNet-18 procesa la imagen de la cámara de muñeca y se condiciona con el estado de las 6 articulaciones del robot para generar, mediante un proceso de difusión con planificador DDIM, una trayectoria de acciones de 6 dimensiones. La configuración usa un horizonte de predicción de 64 pasos, ejecuta 32 pasos de acción por inferencia y toma 2 observaciones como historial (`n_obs_steps = 2`). En inferencia se usan 10 pasos de difusión.

El entrenamiento se realizó con LeRobot durante 20.000 pasos, con tamaño de batch 8, tasa de aprendizaje 0,0001 y semilla 1000, sobre el dataset `plzsay/so101_pick_s1219` grabado con un SO-101 follower real y una cámara de muñeca a 640x480. No se indica en la model card el número de episodios, la composición del dataset ni si hubo aumentos de datos; tampoco se menciona ningún ajuste posterior con RLHF o DPO (no aplica en este tipo de política).

## Capacidades

- Control robótico de pick-and-place de un cubo con el brazo SO-101.
- Predicción de trayectorias de acción de 6 articulaciones condicionadas por imagen y estado.
- Política multimodal: entrada visual (cámara de muñeca 640x480) más estado proprioceptivo de 6 articulaciones.
- Ejecución autónoma en el robot real mediante `lerobot-record`.
- Planificación de acciones a corto plazo con horizonte de 64 pasos y ejecución de bloques de 32 acciones.
- No soporta tool calling, agentes, razonamiento textual ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de recoger y colocar el cubo con el SO-101 usando solo la cámara de muñeca, lo que permite montar una celda de manipulación sin sensores externos adicionales.
- Reproducción de experimentos de imitación con LeRobot: el checkpoint y el dataset asociado permiten replicar el pipeline completo (grabación, entrenamiento y evaluación) y comparar hiperparámetros como el horizonte o los pasos de DDIM.
- Docencia y proyectos académicos: sirve como ejemplo funcional de diffusion policy con un brazo de bajo coste, útil para asignaturas de robótica y aprendizaje por imitación.
- Base para fine-tuning en tareas similares: al estar bajo Apache 2.0 y en formato safetensors con LeRobot, se puede reentrenar sobre nuevos datasets de pick-and-place cambiando el objeto o la posición de la cámara.
- Evaluación de generalización a posiciones no vistas: el protocolo del autor (5 ejecuciones en posiciones entrenadas y 5 en no vistas) sirve como plantilla para medir la robustez de políticas de difusión en robots reales.
- Integración en pipelines de investigación de manipulación: el checkpoint se puede cargar con la librería LeRobot y combinar con otros módulos de percepción o planificación de alto nivel.
- Pruebas de despliegue en hardware de bajo presupuesto: al ser una política compacta (262,9 M de parámetros, 1,1 GB), es viable ejecutarla en un equipo con GPU de gama media junto al robot.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card indica que la evaluación se realizó con 10 ejecuciones en el robot real (5 en posiciones entrenadas y 5 en posiciones no vistas), contando cualquier intervención humana como fallo, pero remite los resultados al informe del proyecto en https://github.com/Plzsay23/26-2-robotics sin incluirlos en la ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 262,9 M de parámetros en safetensors (1,1 GB de repositorio), la inferencia en precisión nativa cabe holgadamente en GPUs de 8 GB o menos.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del modelo, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente en teoría, aunque el autor no lo especifica.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4-8 GB de VRAM, si bien no hay confirmación del autor.
- Opciones de despliegue: LeRobot (`lerobot-record --policy.path=plzsay/diffusion_so101_pick_s1219`), con la misma colocación de cámara que en el dataset. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles. La configuración usa 10 pasos de DDIM en inferencia, pero no se publican tiempos medidos.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, este checkpoint pertenece a la familia de diffusion policies de LeRobot para brazos SO-101, pero no se dispone de parámetros, contexto ni rendimiento de alternativas concretas para establecer una comparación numérica.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser una política entrenada con un dataset propio y limitado, es probable que esté sesgada hacia las posiciones, iluminación y objeto del dataset `plzsay/so101_pick_s1219`, aunque el autor no lo detalla.
- Riesgo de fallo en posiciones no vistas: el propio protocolo de evaluación separa posiciones entrenadas y no vistas, lo que indica que la generalización fuera de la distribución de entrenamiento es una limitación relevante.
- Dependencia de la colocación de la cámara: el comando de ejecución exige la misma colocación de cámara que en el dataset; cambiar la cámara o su montaje invalida la política.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no hay restricciones adicionales indicadas.
- Caveats para producción: es un proyecto académico (proyecto final de 2026, Universidad de Hansung, equipo g1) con 0 descargas y 0 likes en el Hub; no hay evidencia de validación fuera del entorno del autor ni de mantenimiento.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.
- No se especifican requisitos de seguridad física ni paradas de emergencia; en un robot real es imprescindible supervisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/plzsay/diffusion_so101_pick_s1219
- Dataset asociado: https://huggingface.co/datasets/plzsay/so101_pick_s1219
- Repositorio del proyecto e informe: https://github.com/Plzsay23/26-2-robotics
