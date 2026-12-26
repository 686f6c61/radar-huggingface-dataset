# tsilva/SuperMarioBros-Nes-v0_Level8-1

## Resumen

SuperMarioBros-Nes-v0_Level8-1 es una política de aprendizaje por refuerzo (RL) desarrollada por tsilva mediante la librería GradLab, entrenada desde cero para superar el nivel 8-1 de Super Mario Bros. de NES. El agente se ha entrenado con PPO combinado con self-imitation learning (SIL), utilizando frames agrupados y retardos iniciales muestreados uniformemente entre 0 y 30 frames del emulador. No es un modelo de lenguaje ni una red neuronal de gran escala: es un checkpoint de política para control de acciones en un entorno de juego.

El modelo es relevante como artefacto de reproducibilidad en RL: la model card documenta la semilla de entrenamiento, el identificador de ejecución, el recetario ejecutado, el manifiesto y un vídeo de previsualización. Sin embargo, el resultado reportado es negativo: el checkpoint seleccionado no completa el nivel 8-1 en ninguno de los 310 episodios del panel de evaluación (0/310, 0,0 % ± 0,0 pp), y tampoco lo logra en ninguno de los 10 episodios con retardo inicial cero.

El entrenamiento consumió 8.388.608 transiciones. El repositorio ocupa 0,1 GB e incluye los pesos de la política (`model.zip`), su manifiesto (`model.json`), la receta (`recipe.yaml`) y una previsualización (`replay.mp4`). La fecha de creación es el 20 de noviembre de 2026 y la última actualización, el 21 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de RL entrenada con PPO y self-imitation learning (SIL) sobre observaciones de frames agrupados; tipo de red neuronal: no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; observaciones de frames agrupados del emulador (número de frames: no disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de control de acciones, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (formato propio de GradLab), acompañado de `model.json` (manifiesto), `recipe.yaml` (receta ejecutada) y `replay.mp4` (previsualización) |
| Pipeline | reinforcement-learning |
| Libreria | gradlab |
| Tamano del repositorio | 0,1 GB |
| Entorno | Super Mario Bros. NES, nivel 8-1 |

## Arquitectura y entrenamiento

La política se ha entrenado desde cero sobre el entorno Super Mario Bros. de NES, nivel 8-1, utilizando PPO como algoritmo principal y self-imitation learning (SIL) como mecanismo auxiliar. Las observaciones se construyen a partir de frames agrupados (pooled frames) del emulador, y el entrenamiento muestrea retardos iniciales uniformes entre 0 y 30 frames del emulador, lo que busca robustez frente a distintos estados de arranque del nivel.

No se ha publicado información sobre el tipo de red (CNN, MLP, arquitectura recurrente), el número de parámetros, el presupuesto de hiperparámetros, el tamaño de batch, la tasa de aprendizaje ni el esquema de recompensas. Sí se conoce el volumen de entrenamiento: 8.388.608 transiciones, semilla 4401, y un identificador de ejecución y checkpoint concretos (Run `gradlab-2cafa7bd965510bd14b60d62d9c0ae82`, Checkpoint `checkpoint-8388608-f4e38f416d2a4e1f`). La evaluación utilizó una política estocástica congelada y diez episodios por cada retardo inicial entre 0 y 30 frames (310 episodios en total).

## Capacidades

- Control motor en el entorno Super Mario Bros. de NES (nivel 8-1): recepción de observaciones de frames agrupados y emisión de acciones de juego.
- Entrenamiento en RL con PPO y self-imitation learning (SIL).
- Robustez nominal frente a retardos iniciales: el entrenamiento muestrea retardos entre 0 y 30 frames, aunque los resultados de evaluación son negativos en todo el rango.
- Reproducibilidad: se publican pesos (`model.zip`), manifiesto (`model.json`), receta (`recipe.yaml`) y previsualización (`replay.mp4`), además de la semilla y el identificador de ejecución.
- Capacidad de razonamiento general, generación de texto, código, matemáticas, visión, tool calling o agentes multi-paso: no disponible (no aplica a este tipo de modelo).
- Multilingüismo: no aplica.

## Casos de uso

- Reproducción de experimentos de RL: el paquete incluye receta y manifiesto, de modo que un investigador puede reejecutar el entrenamiento con la semilla 4401 y comparar transiciones y checkpoints.
- Línea base negativa para benchmarks de niveles avanzados de NES: el resultado 0/310 sobre el panel de evaluación permite cuantificar la dificultad del nivel 8-1 y dimensionar presupuestos de entrenamiento (aquí 8,39 M de transiciones insuficientes).
- Estudio de self-imitation learning en entornos con recompensa dispersa: la combinación PPO + SIL con retardos iniciales variables es un diseño experimental reutilizable para analizar por qué no se alcanza el primer clear.
- Integración en GradLab para visualización: el comando `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level8-1'` permite ejecutar la política sobre una ROM de NES obtenida legalmente y observar la tasa de éxito en tiempo real.
- Auditoría de metodología de selección de checkpoints: la model card documenta explícitamente que la selección se hizo sobre el mismo panel evaluado y que no hubo holdout independiente, lo que sirve como caso de estudio de sesgo de selección en RL.
- Comparación entre checkpoints de la colección de políticas de Mario del autor: permite trazar la evolución de la política en el nivel 8-1 frente a otros niveles y ejecuciones de la misma colección.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los del panel de evaluación del propio checkpoint:

| Metrica | Checkpoint seleccionado |
|---|---|
| Episodios completados en el panel de evaluacion | 0/310 (0,0 % ± 0,0 pp) |
| Episodios completados con retardo inicial 0 | 0/10 |
| Pasos de politica por episodio completado | No aplica (ningun episodio completado) |
| Transiciones de entrenamiento | 8.388.608 |
| Politica evaluada | Politica estocastica congelada, 10 episodios por retardo inicial de 0 a 30 frames |
| Seleccion de checkpoint | Mayor numero de episodios completados en el panel; empate resuelto por el checkpoint mas temprano |
| Conjunto de holdout independiente | No utilizado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el numero de parametros y la arquitectura de la red no se han publicado).
- GPU recomendadas: no disponible. Por el tipo de tarea (inferencia sobre frames de emulador de NES a 8 bits) y el volumen del repositorio (0,1 GB), la inferencia es ligera, pero no hay cifras oficiales.
- Compatibilidad con GPU de consumo: no disponible de forma oficial; el tamaño del paquete hace razonable esperar que quepa en cualquier GPU de consumo actual o incluso en CPU, sin confirmación del autor.
- Opciones de despliegue: GradLab mediante `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level8-1'`. No se mencionan exportaciones a ONNX, TensorFlow Lite u otros formatos.
- Latencia y throughput: no disponibles.
- Requisito adicional: disponer de una ROM de Super Mario Bros. de NES obtenida legalmente.

## Comparativa con modelos similares

| Modelo | Autor | Entorno / nivel | Algoritmo | Transiciones | Resultado reportado | Licencia |
|---|---|---|---|---|---|---|
| SuperMarioBros-Nes-v0_Level8-1 | tsilva | Super Mario Bros. NES, nivel 8-1 | PPO + self-imitation learning | 8.388.608 | 0/310 episodios completados (0,0 %) | no disponible |
| Resto de la coleccion de politicas de Mario de tsilva | tsilva | Super Mario Bros. NES | GradLab (varios) | no disponible | no disponible en esta ficha | no disponible |
| Otros checkpoints de la misma ejecucion | tsilva | Super Mario Bros. NES, nivel 8-1 | PPO + SIL | hasta 8.388.608 | Ningun checkpoint guardado completo el nivel en el panel | no disponible |

Los datos de modelos comparables externos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Resultado nulo: ninguno de los checkpoints guardados completo el nivel 8-1 en el panel de evaluacion (0/310), por lo que la politica no es util para jugar el nivel de forma autonoma.
- Seleccion de checkpoint sin holdout: el checkpoint se eligio sobre el mismo panel que se reporta y no se uso un conjunto independiente, de modo que las metricas miden rendimiento de seleccion, no generalizacion.
- Empate resuelto por el checkpoint mas temprano: el resultado publicado corresponde al checkpoint mas antiguo, no necesariamente al de mejor rendimiento latente.
- Contexto de evaluacion limitado: 10 episodios por retardo inicial (31 retardos, 310 episodios), con desviacion estandar de 0,0 pp, lo que no permite estimar una tasa de exito cercana a cero con precision fina.
- Idiomas: no aplica; es un modelo de control de acciones, no un modelo de lenguaje, por lo que no debe esperarse ninguna capacidad textual.
- Licencia no disponible: no se indica licencia, por lo que el uso comercial del artefacto no esta autorizado de forma explicita y requiere contacto con el autor.
- Dependencia legal de la ROM: ejecutar el modelo requiere una ROM de Super Mario Bros. de NES obtenida legalmente; el autor no la distribuye.
- Arquitectura no documentada: al no publicarse numero de parametros ni tipo de red, no es posible dimensionar con precision los requisitos de inferencia ni auditar la capacidad expresiva del modelo.
- Sesgos: no aplica en el sentido habitual de sesgos sociales; el riesgo se limita a sobreajuste al nivel y a la configuracion de entrenamiento concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level8-1
- Libreria GradLab (repositorio): https://github.com/tsilva/gradlab
- Codigo fuente del runtime de entrenamiento: https://github.com/tsilva/gradlab/tree/3db4f5bf2e3e4505bc0cbc030971361429acfabd
- Archivo de la ejecucion de entrenamiento: https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/7b5b82abf9d58514ce52fe837793ce3e07b335da/gradlab-2cafa7bd965510bd14b60d62d9c0ae82.tar.zst
- Coleccion de politicas de Mario: https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
