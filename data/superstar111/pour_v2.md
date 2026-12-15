# Superstar111/pour_v2

## Resumen

Superstar111/pour_v2 es una política de visión-lenguaje-acción (VLA) basada en π0.5, entrenada con el framework openpi del Physical Intelligence Institute para una tarea robótica concreta: coger una cuchara, llenarla de garbanzos y verterlos en una olla. El modelo controla un brazo YAM Ultra 2 equipado con una mano Sharpa Wave de 28 articulaciones, y se ha entrenado íntegramente en simulación (Isaac Lab), sin validación en el robot físico.

La particularidad del modelo es que ejecuta un episodio de 47,9 segundos (479 observaciones a 10 Hz) dividido en tres etapas con un comando distinto por etapa: "pick up the spoon", "scoop the beans" y "pour the beans into the pot", con cambios de instrucción en mitad del episodio. El autor publica un gemelo (`Superstar111/pour_v2_1cmd`) entrenado con un único comando. El repositorio ocupa 12,4 GB y no declara licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π0.5 (openpi, config `pi05_maggie_2skill_hcw_nojit`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (episodios de 479 observaciones a 10 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (checkpoint de openpi; el repo ocupa 12,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de la base π0.5 y se afina con openpi (commit eca022d, config `pi05_maggie_2skill_hcw_nojit`, semilla 43) sobre el pack de datos `astra_sa_n300`: 900 segmentos y 143.700 filas (35.875 de pickup, 62.825 de scoop y 45.000 de pour), con tres vistas de cámara (head, wrist y cam1) renderizadas a 284 x 160 píxeles. El entrenamiento se realizó en una NVIDIA RTX PRO 6000 Blackwell Server Edition y se detuvo en el paso 9249, guardando los pesos EMA. Se aplicó una regla de "passes": 9250 pasos equivalen a 2,060 pasadas sobre 143.700 filas con batch 32, replicando la proporción de la referencia (6000 pasos sobre 93.600 filas = 2,051 pasadas).

Las demostraciones provienen de un controlador profesor escrito por un agente de código (Codex, "Astra"), no de vídeo humano ni de un planificador programado. El profesor se afinó durante 100 rollouts y pasó 25 de 25 arranques de validación antes de la recolección; después se aceptaron 390 de 390 episodios (340 de 340 en arranques de entrenamiento). El escenario simulado (dextool simulator, commit e90e6f5) varía la altura del lecho de garbanzos (4,5 a 6,0 capas), la posición y orientación de la cuchara, la bandeja y el quemador con la olla (hasta 20 mm y 5 grados por objeto), y activa la autocolisión entre eslabones del robot.

## Capacidades

- Generación de acciones robóticas de 28 articulaciones (mano Sharpa Wave) a partir de observaciones visuales y comandos de texto.
- Ejecución de tareas de manipulación de cadena larga: pickup, scoop y pour en un único episodio de 479 observaciones.
- Cambio de instrucción en mitad del episodio: el comando se conmuta en la observación 150 (o antes, si se cumple la comprobación de pickup) y en la 329.
- Cumplimiento de restricciones físicas estrictas: agarre cerrado sobre el mango en al menos el 80 % de los fotogramas, 5 a 20 mm de extremo libre, mano a 30 mm o más sobre la mesa, sin solapamiento entre eslabones no vecinos mayor de 1,0 mm, y fuerza sobre la olla de 5 N como máximo.
- Generalización a variaciones de layout: el autor reporta 100 % de aceptación en todos los bins de posición de mango, giro de cuchara, altura de lecho y desplazamiento de olla.
- No se declaran capacidades de tool calling, agentes de texto, visión general, audio ni multilingüismo fuera del ámbito robótico.

## Casos de uso

- Automatización de tareas de cocina en simulación: el modelo sirve para validar políticas de manipulación de utensilios y alimentos antes de transferirlas a un robot real, gracias a su entrenamiento con variaciones de layout y altura de lecho.
- Investigación en VLA de cadena larga: es un caso de estudio de políticas π0.5 que cambian de instrucción en mitad del episodio, útil para estudiar cómo maneja el modelo transiciones de comando.
- Generación de datos sintéticos para entrenamiento: el profesor y el estudiante pueden usarse para producir demostraciones adicionales en el simulador dextool con arranques aleatorios.
- Evaluación de restricciones físicas en políticas: las métricas del evaluador `evaluate_chain_pour_tray` (fuerza sobre la olla, distancia a la bandeja, colisiones) permiten comparar políticas con criterios cuantitativos reproducibles.
- Benchmarking de configuraciones openpi: el autor documenta la regla de passes y la configuración exacta, lo que facilita reproducir el entrenamiento con otras semillas o packs de datos.
- Desarrollo de gemelos de un solo comando: comparar `pour_v2` con `pour_v2_1cmd` permite medir el impacto de segmentar la instrucción frente a usar un único comando en tareas de tres etapas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta métricas del profesor y de la cobertura del dataset:

| Métrica | Valor |
|---|---|
| Episodios de recolección aceptados | 390 de 390 (340 de 340 en entrenamiento) |
| Validación del profesor antes de recolectar | 25 de 25 arranques |
| Altura media de la mano en pickup | 73,1 mm (mínimo 69,6 mm) |
| Solapamiento máximo entre eslabones no vecinos | 0,56 mm |
| Cobertura por bin de layout | 100 % en todos los bins reportados |
| Episodios con un eslabón sobre la bandeja | 0 de 390 |

No hay datos de éxito del estudiante en el robot real ni en simulación posteriores al entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 12,4 GB, lo que da una cota inferior del espacio en disco necesario.
- GPU de entrenamiento utilizada: NVIDIA RTX PRO 6000 Blackwell Server Edition.
- GPU recomendadas para inferencia: no disponible; por el tamaño del checkpoint, se necesita una GPU con al menos 16 GB de VRAM, aunque el dato no está confirmado.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: openpi (framework de referencia); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el episodio se ejecuta a 10 Hz (479 observaciones en 47,9 s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Superstar111/pour_v2 | no disponible | 479 observaciones | sin benchmarks publicados | no disponible | Hugging Face |
| Superstar111/pour_v2_1cmd | no disponible | 479 observaciones | sin benchmarks publicados | no disponible | Hugging Face (gemelo con un solo comando) |
| π0.5 base (Physical Intelligence) | no disponible | no disponible | no disponible en esta ficha | no disponible | openpi |

La comparativa se limita a los modelos mencionados en la información proporcionada; no se dispone de datos de parámetros, contexto ni rendimiento de las alternativas.

## Limitaciones y advertencias

- Entrenado solo en simulación (Isaac Lab); no se ha ejecutado en el robot físico.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Montaje de la mano y articulación 6: el modelo se entrenó con el montaje girado como en los modelos principales; no se debe aplicar la conversión de la articulación 6 de los cinco checkpoints anteriores. En simulación la articulación 6 lee +7,9° en la postura de reposo con la palma hacia abajo, sin offset.
- Cámaras, iluminación, posición inicial del brazo y mesa no se variaron durante el entrenamiento, lo que limita la generalización fuera de esas condiciones.
- El cambio de comando depende de una comprobación de pickup y de un número de observación fijo (329), no de una señal aprendida de transición.
- Riesgo de alucinación en el sentido de acciones no válidas físicamente: el evaluador impone restricciones de fuerza, colisión y límites articulares que el modelo debe respetar; no hay datos de tasa de fallo del estudiante.
- El profesor fue generado por un agente de código, con lo que los sesgos de esa política quedan heredados en las demostraciones.
- No se declaran idiomas soportados ni capacidades fuera del dominio robótico.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/pour_v2
- Gemelo con un solo comando: https://huggingface.co/Superstar111/pour_v2_1cmd
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- Modelo relacionado del mismo autor: https://huggingface.co/Superstar111/b1_v2
