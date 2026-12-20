# ToleranceStack/scara-pusht-act-v1

## Resumen

scara-pusht-act-v1 es un modelo de política robótica basado en ACT (Action Chunking Transformer) entrenado con la librería LeRobot para resolver la tarea Push-T en un brazo SCARA de dos ejes. Lo publica el usuario ToleranceStack en Hugging Face bajo licencia MIT, con un total de 51.660.418 parámetros y un tamaño de repositorio de 0,2 GB.

El modelo consume el estado del manipulador (posición x, y del empujador en milímetros, en el marco del brazo) junto con observaciones de una cámara cenital (iPhone con Camo, 640x360 a 15 fps) y produce acciones de control para empujar una pieza en forma de T hacia un objetivo. Se entrenó durante 50.000 pasos con un chunk de 100 y sin aumento de datos, usando los primeros 58 episodios considerados buenos de un conjunto de 150.

Su relevancia es doble: por un lado, demuestra el uso de LeRobot con hardware de bajo coste (motores paso a paso NEMA17 con placas step_servo basadas en RP2040, TMC2209 y MT6701 que emulan servos Feetech STS3215); por otro, documenta de forma honesta las limitaciones del entrenamiento, ya que el autor indica que solo logra asentar la T desde posiciones iniciales fáciles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) |
| Parametros totales | 51.660.418 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación por chunk de 100 pasos de acción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tamano del repositorio | 0,2 GB |
| Chunk de accion | 100 |
| Pasos de entrenamiento | 50.000 |
| Checkpoint | 050000 (run act_pusht150_2026-11-29) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking Transformer), un transformer de imitación que predice secuencias de acciones (chunks) a partir de observaciones visuales y del estado propioceptivo del robot. En este caso, el estado y la acción se representan como la posición x, y del empujador en milímetros dentro del marco del brazo, y la observación visual proviene de una cámara cenital (iPhone con Camo) a resolución 640x360 y 15 fps.

El entrenamiento se realizó con LeRobot sobre un SCARA de dos ejes construido con motores paso a paso NEMA17 (direct-drive/geared), donde cada junta usa una placa step_servo (RP2040 + TMC2209 + MT6701) que emula un servo serie Feetech STS3215, permitiendo que LeRobot controle el brazo con su código estándar de bus Feetech. Se usaron 50.000 pasos de entrenamiento, chunk de 100, los primeros 58 episodios considerados buenos de un conjunto de 150 y sin aumento de datos. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de refuerzo.

## Capacidades

- Control robótico de imitación para la tarea Push-T: predice chunks de 100 acciones (x, y del empujador en milímetros) a partir de observaciones visuales y del estado del brazo.
- Percepción visual cenital: procesa imágenes de 640x360 a 15 fps capturadas con una cámara montada sobre el entorno.
- Manipulación de contacto: empuja una pieza en forma de T hacia un objetivo sobre una superficie plana.
- Control de bajo nivel integrado con LeRobot: compatible con el bus de servos Feetech emulado por las placas step_servo.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, tool calling, capacidades de agente ni soporte multilingüe; es un modelo específico de política robótica.

## Casos de uso

- Investigación en imitación robótica de bajo coste: sirve como referencia reproducible para montar un SCARA con motores NEMA17 y placas step_servo emulando servos Feetech, y entrenar políticas ACT con LeRobot sin hardware industrial.
- Benchmark de tareas de contacto (Push-T): permite comparar configuraciones de chunk, número de episodios y aumento de datos en una tarea estándar de manipulación planar.
- Prototipado de pipelines de datos en LeRobot: el modelo y su run (act_pusht150_2026-11-29, checkpoint 050000) sirven para validar el formato de datasets, la conversión de observaciones y el bucle de evaluación antes de escalar a tareas más complejas.
- Educación y demostraciones de robótica: su tamaño reducido (51,6 M de parámetros, 0,2 GB) y su licencia MIT facilitan su uso en laboratorios docentes y talleres.
- Base para fine-tuning en tareas Push-T variantes: al estar entrenado con solo 58 episodios buenos y sin aumento de datos, es un punto de partida útil para estudiar cómo mejora el rendimiento al añadir datos, aumento o currículos de dificultad.
- Validación de infraestructura de control en tiempo real: permite probar la latencia del bucle cámara-observación-acción con ACT a 15 fps y chunk 100 en un brazo de dos ejes antes de migrar a plataformas mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica cualitativamente que fue el primer modelo que empujó la T hacia el objetivo y que solo la asienta desde posiciones iniciales fáciles, sin métricas numéricas de éxito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros en safetensors (0,2 GB de repositorio), la inferencia en fp32 requiere del orden de 200-300 MB de memoria, aunque no se especifica la precisión de los pesos.
- GPU recomendadas: no disponible; por el tamaño del modelo, cualquier GPU consumer moderna es suficiente en principio, pero no hay datos publicados de latencia ni throughput.
- Cabe en GPU consumer: sí, por tamaño de parámetros (51,6 M), aunque no se documenta el rendimiento real.
- Opciones de despliegue: LeRobot (librería indicada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput estimados: no disponible; la observación se captura a 15 fps y el chunk de acción es de 100, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de la misma categoría (políticas ACT para Push-T en LeRobot) con datos verificables de parámetros, contexto, rendimiento o licencia. Se indica, por tanto, como no disponible.

## Limitaciones y advertencias

- Rendimiento limitado: el autor indica explícitamente que el modelo solo asienta la T desde posiciones iniciales fáciles, no desde todas las configuraciones.
- Entrenamiento reducido: 50.000 pasos, 58 episodios buenos y sin aumento de datos, lo que probablemente limita la generalización.
- Dominio muy restringido: solo cubre Push-T en un SCARA de dos ejes con cámara cenital a 640x360 y 15 fps; no es transferible sin reentrenamiento a otras tareas, morfologías o configuraciones de cámara.
- Dependencia de hardware específico: asume el bus Feetech emulado por las placas step_servo (RP2040 + TMC2209 + MT6701); cambiar de hardware puede requerir adaptar la interfaz.
- Sin datos de sesgos, alucinación ni comportamiento fuera de distribución: no aplican métricas lingüísticas, pero tampoco se documentan análisis de robustez ante cambios de iluminación, oclusiones o ruido visual.
- Licencia MIT: permite uso comercial y modificación, pero no se ofrece garantía ni soporte; el modelo se publica sin métricas de éxito publicadas.
- Idiomas: no disponible; el modelo no procesa lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/ToleranceStack/scara-pusht-act-v1
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
