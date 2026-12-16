# Superstar111/stir_clean_1cmd

## Resumen

`Superstar111/stir_clean_1cmd` es una política de visión-lenguaje-acción (VLA) basada en π0.5, un modelo de la familia openpi de Physical Intelligence, ajustada mediante fine-tuning completo para una tarea robótica de cadena completa: coger una cuchara, recoger garbanzos, verterlos en una olla y remover. El autor es Superstar111 y el modelo se distribuye en Hugging Face bajo el pipeline `robotics`, con un repositorio de 12,4 GB.

La política se entrenó exclusivamente en simulación (simulador dextool sobre Isaac Lab con Newton/MuJoCo-Warp), a partir de 300 trayectorias generadas por un agente de código en un banco de pruebas prompt-plus-simulator. No se ha ejecutado en el robot real y el propio autor lo declara una línea base, no un modelo apto para el montaje físico según las reglas de agarre del laboratorio.

Su relevancia es metodológica: documenta de forma inusualmente transparente qué aprende una política π0.5 a partir de trayectorias entregadas por un agente de código, incluyendo las puertas de aceptación medidas (no aplicadas) y las discrepancias entre el éxito en los estados grabados y el éxito en reproducción física.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π0.5 (openpi), fine-tune completo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (una única instrucción en inglés, fijada en post-proceso) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 12,4 GB; pesos EMA del paso 17299) |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de la base π0.5 dentro del framework openpi (commit `eca022d`), con la configuración `pi05_maggie_2skill_hcw_nojit`. Las vistas de entrada son tres cámaras: head, wrist (montaje espejo blanco y gris) y cam1, sin aumento de imagen. Las imágenes se renderizaron a partir de los estados grabados por el agente (pose de cada cuerpo y ángulos articulares de la ejecución original, 10 Hz, fotograma a fotograma, sin reproducción física), con resolución 284 x 160. Las acciones son los objetivos articulares que el agente envió, verificados como idénticos a los aplicados por el simulador en los 300 ficheros.

El conjunto de datos consta de 300 trayectorias (379.874 fotogramas, episodios de 643 a 1660 pasos, mediana 1348), seleccionadas por el agente entre 703 episodios completados (333 exitosos según su propia comprobación). El entrenamiento usó lote 32, 17.300 pasos con schedule coseno, pico de 5e-5, warmup 500, EMA 0,999, semilla 43, en una NVIDIA H200. La pérdida pasó de 0,5704 en el primer paso registrado a 0,0055 en el último. El dataset se ve 1,46 veces a ese número de pasos. La instrucción de lenguaje es única para todos los episodios y se asignó en post-proceso: "pick up the spoon, scoop the beans, pour them into the pot and stir".

## Capacidades

- Generación de acciones articulares para un brazo YAM Ultra 2 con mano Sharpa Wave de 28 articulaciones, a partir de observaciones visuales de tres cámaras y una instrucción textual.
- Ejecución de una cadena completa de habilidades en un solo episodio: coger la cuchara de su soporte, recoger garbanzos, verterlos en la olla y remover.
- Condicionamiento por lenguaje: una única instrucción fija para toda la tarea; no hay evidencia de generalización a otras instrucciones.
- Política de imitación entrenada solo en simulación; no hay soporte documentado de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento.
- Capacidad multilingüe: no disponible.

## Casos de uso

- Investigación en imitación desde trayectorias de agentes de código: el modelo sirve como referencia reproducible para medir cuánto aprende una política π0.5 de controladores generados automáticamente, con el dataset y las métricas de aceptación publicadas.
- Estudio de la brecha sim-a-real: permite comparar el éxito sobre estados grabados (300/300 según la lectura literal del prompt) frente al éxito en reproducción física (164/282, 58 %), un dato útil para diseñar protocolos de validación antes de llevar políticas al robot.
- Análisis de límites articulares en el montaje físico: el autor documenta que la articulación 6 del brazo real se detiene antes que la del simulador (de -149 a +92 grados frente a -120 a +120), lo que convierte al modelo en un caso de estudio para el filtrado de trayectorias por rangos articulares.
- Benchmark de puertas de aceptación: las métricas publicadas (agarre de potencia falso en 300/300, 27 % de fotogramas en retención final estática, éxito del 53-61 % por bin de aleatorización frente al 90 % exigido) sirven para calibrar criterios de calidad de datos en proyectos de robótica.
- Desarrollo de políticas de manipulación de alimentos en simulación: la tarea de servir y remover garbanzos con cuchara y olla es un banco de pruebas para cadenas largas de habilidades con contacto.
- Base para fine-tuning posterior: al ser un fine-tune completo de π0.5 con configuración y semilla documentadas, puede reutilizarse como punto de partida en proyectos openpi que necesiten una política de cadena completa en el mismo entorno simulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta métricas de aceptación medidas en simulación:

| Metrica | Valor medido |
|---|---|
| Agarre de potencia (pulgar cerrado sobre el mango) | falso en 300 de 300 episodios grabados y en 300 de 300 reproducciones físicas |
| Retención final estática | 27 % de los fotogramas (102.911 de 379.874); mediana de 30 s por episodio, hasta 105 s |
| Selección de episodios | 300 elegidos de 703 completados (333 exitosos según el agente); éxito del controlador del 53-61 % por bin de aleatorización |
| Éxito sobre estados grabados | 300/300 con la lectura literal del prompt; 154/300 con la lectura estricta del juez |
| Éxito en reproducción física de los objetivos enviados | 164/282 (58 %) con la lectura literal; 43/282 (15 %) con la lectura estricta |
| Pérdida de entrenamiento | 0,5704 (primer paso registrado) a 0,0055 (último) |

## Requisitos de hardware

- Entrenamiento: una NVIDIA H200 según el autor (fine-tune completo, lote 32, 17.300 pasos).
- VRAM para inferencia: no disponible; el tamaño del repositorio es de 12,4 GB, lo que da una cota inferior aproximada para cargar los pesos en precisión de entrenamiento.
- GPU recomendadas: no disponible; el entrenamiento se realizó en H200. No hay datos sobre consumo en GPU de consumo.
- Opciones de despliegue: el modelo se usa con el framework openpi (`pi05_maggie_2skill_hcw_nojit`); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Superstar111/stir_clean_1cmd | no disponible | no disponible | Éxito en reproducción física 164/282 (58 %) lectura literal; 43/282 (15 %) estricta | no disponible | Hugging Face, 12,4 GB |
| Superstar111/pour_v2 | no disponible | no disponible | no disponible | no disponible | Mencionado por el autor como el mismo robot en simulación |
| π0.5 base (openpi) | no disponible | no disponible | no disponible | no disponible | Base sobre la que se hace el fine-tune |

No hay datos comparativos de benchmarks entre estos modelos en la información disponible. La única comparación explícita del autor es que `stir_clean_1cmd` comparte modelo, ajustes, cámaras, montaje de muñeca, número de pasos y semilla con el modelo de cadena completa anterior del proyecto (25 de noviembre, no publicado), del que solo difiere el dataset.

## Limitaciones y advertencias

- Entrenado solo en simulación: no se ha ejecutado en el robot real y el autor lo declara no apto para el montaje físico según las reglas de agarre del laboratorio.
- Agarre de potencia inexistente: falso en 300 de 300 episodios grabados y en 300 de 300 reproducciones.
- Articulación 6 fuera de rango real: 121 de las 300 trayectorias la llevan más allá de +92 grados (hasta +117), desde aproximadamente el scoop y en el 8 % de sus pasos hasta el final del vertido; se espera que el brazo real se detenga en su límite.
- Montaje de mano: entrenado con el montaje girado; no debe aplicarse la conversión de articulación 6 de los cinco checkpoints anteriores. En simulación la articulación 6 marca +7,9° en la postura de reposo con palma hacia abajo, sin offset; cualquier diferencia en el montaje real es el offset.
- Dependencia de estado privilegiado en el profesor: el controlador que generó los datos leía las posiciones de los garbanzos desde el estado del simulador al remover; una política de cámara no puede hacerlo.
- Selección de datos por debajo del criterio del laboratorio: éxito del controlador del 53-61 % por bin frente al 90 % exigido; las puertas se midieron pero no se aplicaron.
- Éxito sensible a la definición de la tarea: 300/300 frente a 154/300 en estados grabados, y 58 % frente a 15 % en reproducción física, según la lectura literal o estricta de "remover".
- Instrucción única y fija: no hay evidencia de generalización a otras órdenes ni a otros idiomas.
- Licencia no disponible: no puede confirmarse el uso comercial.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/stir_clean_1cmd
- openpi (repositorio del framework): https://github.com/Physical-Intelligence/openpi
- Modelo relacionado mencionado por el autor: `Superstar111/pour_v2` (mismo robot en simulación, sin URL proporcionada)
