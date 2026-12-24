# Unidroid/pi05-franka-tabletop-v1-pi05-v1-7

## Resumen
`Unidroid/pi05-franka-tabletop-v1-pi05-v1-7` es un checkpoint de politica robotica Vision-Language-Action (VLA) presentado por Unidroid para el reto "Franka Tabletop Pi0.5 Training Challenge – Phase 1". Se construye sobre el "cerebro" `pi05-v1` (referido como π0.5) y resuelve control de manipulacion de mesa para un brazo Franka: recibe observaciones visuales y predice deltas de posicion articular. Es relevante porque es una de las pocas entradas verificadas y reproducibles del reto, con una tasa de exito declarada del 55 % sobre 60 episodios, representando el tercer puesto de la competicion.

El repositorio tiene 6,3 GB, es una copia byte a byte de la submission original del minero `1lock/pi05-franka-ft` y se empaqueta con el codigo de entrenamiento en `submission.zip`. No es un modelo conversacional ni multilingue: es un artefacto de inferencia robusto para un entorno simulado Isaac Sim y un conjunto concreto de tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) con runtime de flow matching sobre checkpoint JAX Orbax; referencia a π0.5 |
| Parametros totales | no disponible explicitamente; repositorio de 6,3 GB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de secuencias textuales; ventana de observacion no documentada) |
| Tipos de cuantizacion | no disponible (checkpoints Orbax en JAX) |
| Idiomas soportados | no disponibles (modelo de robotica, sin capa de lenguaje documentada en la ficha) |
| Licencia | other |
| Formato de pesos | Checkpoints JAX Orbax (`jax` + runtime `pi05-v1`) |

## Arquitectura y entrenamiento
El modelo sigue el diseno de una politica VLA de tipo π0.5 con runtime de "flow-matching Vision-Language-Action". El autor declara que se sirven checkpoints en formato JAX Orbax para control de "joint-delta" (deltas de posicion articular) sobre el entorno de simulacion Isaac Sim. El espacio de accion tiene 8 dimensiones (`joint_pos_delta`, 8 dims) y los resultados presentados corresponden a la tarea del reto `pi05-franka-tabletop-v1`. No se documenta en la model card el numero de tokens de entrenamiento, la composicion del dataset, el uso concreto de RLHF/DPO ni innovaciones tecnicas mas alla del propio pipeline de flow matching.

El checkpoint fue enviado al reto el 6 de diciembre de 2026 y verificado por Unidroid. El README indica que los pesos cargan en la imagen de runtime `ghcr.io/unidroid-ai/brain@sha256:2b13...` (brain-comm v1.0.0) y que `submission.zip` contiene el codigo, la receta de entrenamiento y el `agent.yaml` firmado que se usa para reproducir la evaluacion. Hay hashes declarados para manifiesto, bundle y `agent.yaml`, lo que facilita la trazabilidad.

## Capacidades
- Control de manipulacion robotica en simulacion: prediccion de deltas articulares (8 dims) para un brazo Franka en escenario de mesa.
- Entrada multipmodal: observaciones visuales propias de un modelo Vision-Language-Action (la model card no detalla la composicion exacta de observaciones).
- Inferencia bajo runtime `pi05-v1` con checkpoints JAX Orbax.
- Compatibilidad con Isaac Sim como simulador de referencia del reto.
- Capacidades multilingues, de texto o de vision generica no disponibles/documentadas en la model card.
- No consta en la informacion disponible soporte de tool calling, function calling, agentes multi-paso, thinking mode, audio ni otras capacidades VLA generales.

## Casos de uso
- Evaluacion en el reto Franka Tabletop Pi0.5 Challenge – Phase 1: usar el checkpoint tal cual para reproducir los episodios del reto y validar la tasa de exito declarada del 55 %. Es adecuado porque es una copia verificada de la submission original.
- Baseline para desarrollo de politicas VLA: partir de este checkpoint para fine-tuning en nuevas tareas de mesa; su formato Orbax y la receta incluida en `submission.zip` facilitan reentrenar sobre la misma base.
- Integracion en el runtime `pi05-v1` de Unidroid: cargar los pesos en la imagen `ghcr.io/unidroid-ai/brain@sha256:...` y alimentar observaciones desde Isaac Sim para benchmarks internos.
- Comparacion de metodos de entrenamiento: usar este modelo como referencia de tercer puesto (score 0.523) al evaluar nuevos entrenamientos que pretendan superar la tasa de exito del 55 %.
- Auditoria de submission: los hashes de manifiesto, bundle y `agent.yaml` permiten reproducir exactamente el artefacto que firmo el minero y comprobar su integridad.
- Base para pipelines de control joint-delta en investigacion: aunque el checkpoint esta especializado en la tarea del reto, el pipeline de flow matching y la accion en 8 dimensiones sirven como punto de partida para experimentos de manipulacion en simulacion.

## Benchmarks y rendimiento

| Tarea / Dataset | Metrica | Valor | Episodios | Verificado |
|---|---|---|---|---|
| Franka Tabletop Pi0.5 Training Challenge – Phase 1 (`pi05-franka-tabletop-v1`) | Success rate | 55,0 % | 60 | No (declarado por el autor) |

Ademas, la model card documenta un score de 0,523 (media ponderada entre validadores) y el puesto 3 en la fase 1 del reto. No se han publicado en la informacion disponible resultados de benchmarks con MMLU, HumanEval, GSM8K u otros indicadores, que no aplican a este modelo de robotica.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card; el repositorio pesa 6,3 GB en checkpoints JAX Orbax.
- GPU recomendadas: no especificadas; el runtime es JAX, por lo que se espera ejecucion sobre GPUs con soporte CUDA y memoria suficiente para los checkpoints.
- Encaje en GPU consumer: no confirmado por el autor; los 6,3 GB de pesos sugieren que podria intentarse en GPUs con >= 16 GB, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: runtime oficial `ghcr.io/unidroid-ai/brain@sha256:2b13...` (brain-comm v1.0.0) que carga checkpoints `pi05-v1`; no consta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el reto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Unidroid/pi05-franka-tabletop-v1-pi05-v1-7` | no disponible (6,3 GB de repo) | no aplica | Success rate 55,0 % (60 episodios), puesto 3 | other | Hugging Face, verificada |
| Otras entradas del mismo reto | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros checkpoints `pi05-v1` de Unidroid | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables equivalentes con metricas publicadas.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; no se documenta evaluacion de sesgo (no aplica a un modelo de robotica en el sentido habitual).
- Riesgo de alucinacion: tal como se entiende en LLM no aplica; si aplica riesgo de acciones fisicas incorrectas, dado que la tasa de exito es del 55 %, por debajo del 100 %.
- Limitaciones de contexto o idioma: el modelo no tiene capa de lenguaje documentada; su dominio se limita a la tarea del reto y al entorno Isaac Sim.
- Restricciones de licencia: licencia "other"; no se aclaran en la info disponible los terminos exactos para uso comercial, por lo que hay que consultar el aviso legal depositado en la model card antes de llevarlo a produccion.
- Verificacion: la metrica de 55,0 % esta marcada como no verificada en el model-index; la model card la presenta como medida por validadores independientes sobre episodios privados.
- Portabilidad: el modelo depende de la imagen de runtime `ghcr.io/unidroid-ai/brain@sha256:...` y de la firma de `agent.yaml`; fuera de ese entorno no hay garantia de ejecucion.
- Reproducibilidad: se empaqueta con `submission.zip`, que incluye el codigo y la receta de entrenamiento; sin ese archivo no se puede reproducir la evaluacion.

## Enlaces
- Hugging Face: https://huggingface.co/Unidroid/pi05-franka-tabletop-v1-pi05-v1-7
- Repo de la tarea del reto: https://github.com/Unidroid-AI/task-franka-tabletop.git
- Template: https://github.com/Unidroid-AI/template-pi05
- Repositorio original del minero: `1lock/pi05-franka-ft` (commit `810c16965d3fb6fb5ac288840df281e7f80afa16`)
- Imagen de runtime: `ghcr.io/unidroid-ai/brain@sha256:2b130d0fe93804372aede2ce078aa9f26961c713ed477c263e9bed15b3df29e6`
