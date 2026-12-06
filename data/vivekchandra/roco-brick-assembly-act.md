# VivekChandra/roco-brick-assembly-act

## Resumen

ACT (Action Chunking Transformer) es una política de imitación para robótica entrenada con LeRobot 0.4.4 que resuelve una tarea muy acotada: el acercamiento y colocación de un ladrillo LEGO desde la pose de entrega hasta el primer contacto con su asiento. El modelo lo publica VivekChandra y forma parte del proyecto RoCo Brick Assembly, un entorno de simulación construido sobre Isaac Sim (BrickSim) con un robot bimanual DexMate Vega. No es un modelo de lenguaje: es un checkpoint de control motor que se integra en un pipeline donde un controlador de movimiento scriptado se encarga del agarre, el transporte y el prensado, y la política solo cubre el segmento B del ensamblaje.

La relevancia es acotada pero clara para quien trabaja en manipulación robótica de precisión: demuestra que una política ACT relativamente pequeña, entrenada con 1.629 episodios y 134.346 frames, puede igualar de cerca a un profesor scriptado (81,5 % frente a 85,1 % en la métrica de competición) en una tarea de inserción con tolerancias milimétricas. El repositorio pesa 0,4 GB y se distribuye en safetensors con licencia MIT, lo que facilita su reproducción y su uso como línea base.

El modelo está pensado exclusivamente para evaluación en simulador, no para despliegue en hardware real, y el propio autor advierte de una varianza entre ejecuciones muy alta. Es, por tanto, una pieza de investigación reproducible más que un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación; opera sobre observaciones por chunk) |
| Tipos de cuantizacion | no disponible (checkpoint en fp32) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), carpeta de modelo preentrenado LeRobot con `config.json`, pre/post-procesadores y `rel_actions.json` |

## Arquitectura y entrenamiento

ACT es un transformer de predicción de chunks de acciones: en lugar de emitir una acción por paso, genera un bloque de acciones futuras condicionado por la observación, lo que reduce el error acumulado y suaviza la ejecución. En este caso concreto, las acciones son relativas a la estado de las articulaciones del brazo en la observación del chunk (`rel_actions.json`), y el runner del simulador suma de nuevo esa base antes de aplicar el comando. El entrenamiento usó acciones relativas de articulaciones del brazo, aumento de datos por desplazamiento de imagen de 8 píxeles, precisión fp32, batch de 32 y una tasa de aprendizaje de 4e-5 hasta el paso 975.000, bajando después a 2e-5 hasta el paso 1.050.000.

El dataset de entrenamiento es `VivekChandra/roco-brick-assembly-dataset`, con 1.629 episodios de colocación de ladrillos y 134.346 frames. La política se entrenó y evaluó únicamente en simulación (Isaac Sim / BrickSim) sobre un robot bimanual DexMate Vega. No se documenta uso de RLHF, DPO ni decodificación especulativa; es imitación supervisada pura sobre demostraciones. El checkpoint final se distribuye con md5 `e9249be2f77e03442504c6ba9e68fc04`.

## Capacidades

- Control motor de precisión: genera comandos de articulaciones del brazo para el acercamiento y la colocación de un ladrillo LEGO hasta el primer contacto con su asiento.
- Predicción por chunks de acciones, lo que permite secuencias de movimiento coherentes sin realimentación paso a paso.
- Acciones relativas al estado articular de la observación, lo que aporta cierta robustez frente a variaciones en la pose inicial del chunk.
- Aumento de datos por desplazamiento de imagen (8 px) integrado en el entrenamiento, que mejora la tolerancia a pequeñas desviaciones visuales.
- Integración con el ecosistema LeRobot: carpetas de modelo preentrenado con pre/post-procesadores y estadísticas de normalización listas para cargar.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking), visión general, audio ni ninguna capacidad fuera del control robótico para el que fue entrenado.

## Casos de uso

- Investigación en manipulación de precisión: usar el checkpoint como línea base reproducible para comparar nuevas políticas de inserción de piezas con tolerancias subcentimétricas en simulador, gracias a que el autor publica el runner y los seeds de evaluación.
- Evaluación de pipelines de imitación en LeRobot: cargar la carpeta `act_relm_aug_b_1050k/` con `hf download` y ejecutar `eval_policies.sh` para medir el rendimiento de una política ACT sobre una tarea de ensamblaje concreta sin reentrenar.
- Estudio de acciones relativas frente a absolutas: el checkpoint usa acciones relativas al estado articular del chunk y el runner añade la base de nuevo, lo que permite aislar el efecto de esta decisión de diseño en experimentos controlados.
- Benchmark de robustez en ensamblaje multietapa: la tarea encadena varios ladrillos y un fallo temprano propaga errores a los superiores, lo que sirve para estudiar propagación de fallos en cadenas de montaje simuladas.
- Generación de datos sintéticos de evaluación: el modelo puede ejecutar el segmento B en miles de episodios simulados para producir trayectorias etiquetadas que alimenten análisis de éxito/fracaso por estructura (pirámide, esquina, J, muro, mano-robot).
- Docencia y divulgación en robótica: ejemplo completo y ligero (0,4 GB) de cómo se entrena, empaqueta y evalúa una política ACT con LeRobot, útil en cursos prácticos de aprendizaje por imitación.

## Benchmarks y rendimiento

Resultados publicados por el autor en simulador, sobre 5 estructuras retenidas y 3 seeds:

| Metrica | Resultado |
|---|---|
| Evaluación final (5 estructuras x 3 seeds) | 178/216 ladrillos (82,4 %) |
| Segunda evaluación completa | 174/216 ladrillos (80,6 %) |
| Agregado de 30 ejecuciones | 352/432 ladrillos (81,5 %) |
| Puntuación de competición | 83,0 % |
| Estructuras completadas | 9/30 |
| Profesor scriptado (referencia) | 85,1 % en la misma medida |

Desglose por estructura con el modelo final (6 ejecuciones cada una):

| Estructura | Tasa de exito |
|---|---|
| pyramid_006 | 93 % |
| corner_012 | 90 % |
| J | 78 % |
| wall_000 | 75 % |
| hand_robot_01 | 71 % |

No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) porque el modelo no es lingüístico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 0,4 GB y el checkpoint está en fp32, por lo que la huella es reducida, pero no se especifica el consumo exacto.
- GPU recomendadas: no disponible; al ejecutarse dentro de Isaac Sim, el requisito real lo marca el simulador, no la política.
- Cabe en GPU de consumo: probablemente sí por tamaño del checkpoint, pero no se confirma en la documentación; la limitación vendría del simulador Isaac Sim.
- Opciones de despliegue: LeRobot 0.4.4 con el runner `run/phase1/policy_runner.py` del repositorio del proyecto; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VivekChandra/roco-brick-assembly-act | ACT (LeRobot) | no disponible | no aplica | 81,5 % en 30 ejecuciones (simulador) | MIT | Hugging Face |
| Profesor scriptado del proyecto RoCo | Controlador de movimiento scriptado | no aplica | no aplica | 85,1 % en la misma medida | no disponible | Repositorio del proyecto |
| Otras políticas ACT de LeRobot | ACT (LeRobot) | variable | no aplica | no disponible para esta tarea | variable | Hugging Face |

No se dispone de datos de benchmarks de otras políticas ACT sobre la misma tarea, por lo que la comparación cuantitativa con alternativas equivalentes no está disponible.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en simulación (Isaac Sim / BrickSim); no hay evidencia de transferencia a hardware real.
- Varianza entre ejecuciones muy alta: la misma estructura y seed puede terminar 9/9 en una ejecución y 1/9 en otra, porque un fallo temprano en un ladrillo provoca el fallo de los superiores.
- Solo cubre el segmento B (acercamiento y colocación); el agarre, el transporte y el prensado los realiza un controlador scriptado, por lo que no es un sistema autónomo completo.
- La política solo se activa en la pose de entrega del profesor; sin los parámetros `TEACHER_SEED` y `HANDOVER_NOISE_MM` la ejecución no usa la política.
- Riesgo de sobreajuste a las condiciones del simulador y a las cinco estructuras de evaluación; el desglose por estructura muestra un mínimo del 71 % en `hand_robot_01`.
- Sin capacidades lingüísticas, de razonamiento simbólico ni de tool calling; no debe evaluarse con benchmarks de NLP.
- Licencia MIT, que permite uso comercial, pero sin garantías y con la advertencia de que el rendimiento fuera del entorno simulado documentado no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VivekChandra/roco-brick-assembly-act
- Dataset de entrenamiento: https://huggingface.co/datasets/VivekChandra/roco-brick-assembly-dataset
- Repositorio del proyecto (código, setup y simulador): https://github.com/VivekChandra1324/roco-brick-assembly
- LeRobot: https://github.com/huggingface/lerobot
