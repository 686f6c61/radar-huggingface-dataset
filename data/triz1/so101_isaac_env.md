# Triz1/so101_isaac_env

## Resumen

SO-101 Isaac Sim / Isaac Lab Environment es un repositorio de activos de simulación publicado por el usuario Triz1 en Hugging Face. No se trata de un modelo de lenguaje ni de una red neuronal entrenada, sino de un conjunto de escenas USD (Universal Scene Description) que reconstruyen en NVIDIA Isaac Sim 6.x / Isaac Lab un entorno de manipulación de escritorio con el brazo robótico SO-101, una mesa, un cubo, dos cámaras y una escena física. El repositorio se etiqueta como "reinforcement-learning" porque sirve de base para experimentos de aprendizaje por imitación (IL) y aprendizaje por refuerzo (RL) en simulación.

El propósito declarado es servir de contraparte simulada a un conjunto de datos de demostraciones reales recogidas con el mismo robot (Triz1/so101_v3, v4 y v5, con 182 episodios acumulados). El autor quiere comparar el rendimiento de IL frente a RL/IRL en precisión y generalización, usando el mismo hardware físico y su gemelo digital. La relevancia actual es la de cualquier activo de simulación reproducible: permite entrenar políticas sin desgastar el robot real y facilita experimentos controlados de sim2real.

El repositorio incluye tres ficheros USD ASCII (so101_on_table.usda, su copia de seguridad y una versión reducida so101_studio.usda), una corrección documentada de los parámetros intrínsecos de cámara para alinearlos con la cámara real (HBV-F2170HD V22, OV2720, 86° FOV, lente de 1.8 mm) y una lista explícita de calibraciones pendientes (extrínsecos, offset de articulaciones y distorsión de barril). No contiene pesos, checkpoints ni código de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica (activos de simulación USD, no red neuronal) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica; ficheros .usda (USD ASCII) y referencias .usdc |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de modelo. Su contenido son escenas USD construidas sobre NVIDIA Isaac Sim 6.x e Isaac Lab, con los siguientes elementos: el robot SO-101 (referenciado como so101_free_base.usdc) con base libre situada sobre la mesa a translate z = 0.758, la mesa oficial table.usd de Isaac Lab, un cubo como objeto manipulable, dos cámaras con la API de autoexposición RTX habilitada y una PhysicsScene. El paso de simulación sugerido en el ejemplo de carga es dt = 1/120 s.

No hay datos de entrenamiento, número de tokens, composición de dataset ni procesos de RLHF/DPO, porque no se entrena ningún modelo en este repositorio. La innovación técnica documentada es la corrección de los intrínsecos de cámara para igualar la cámara real: focalLength pasa de 18.1476 mm a 11.2357 mm, verticalAperture de 15.2908 mm a 15.7162 mm, FOV horizontal de 60.0° a 86.0° y FOV vertical de 45.7° a 69.9°, manteniendo una relación de aspecto 4:3 (640×480). El autor documenta además un intento fallido de calibración con tablero de ajedrez A4 de 10×7 casillas y 15 mm, con RMS de 8–15 px y valores de fx/fy entre 2000 y 6000, y recomienda reimprimir el patrón con casillas de 30 mm e interior de 6×4.

## Capacidades

- Simulación física de un brazo SO-101 de base libre sobre una mesa, con un cubo manipulable y una PhysicsScene configurada.
- Renderizado de dos cámaras con autoexposición RTX, con intrínsecos corregidos a 86° de FOV horizontal para coincidir con la cámara real.
- Carga directa en la GUI de Isaac Sim mediante File → Open sobre los ficheros .usda.
- Carga programática en Isaac Lab mediante SimulationContext y omni.usd.get_context().open_stage.
- Base para experimentos de aprendizaje por imitación y aprendizaje por refuerzo en simulación.
- Edición directa en texto de los ficheros .usda, al ser formato USD ASCII.
- No incluye tool calling, function calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: no es un modelo generativo.

## Casos de uso

- Entrenamiento de políticas de manipulación por refuerzo: el escenario so101_on_table.usda proporciona un entorno físico con robot, mesa y cubo listo para que Isaac Lab ejecute episodios de RL con dt = 1/120 s, evitando el desgaste del robot real durante las fases exploratorias.
- Aprendizaje por imitación con datos reales: el repositorio está pensado como contraparte del dataset Triz1/so101_v5 (182 episodios reales), de modo que se pueden entrenar políticas con las demostraciones reales y evaluarlas primero en la escena simulada.
- Estudio comparativo IL frente a RL/IRL: el autor declara explícitamente este objetivo, y el escenario permite lanzar ambos regímenes sobre la misma tarea y medir diferencias de precisión y generalización.
- Validación de pipeline sim2real de percepción: con las dos cámaras y los intrínsecos corregidos a 86° de FOV, se puede comprobar si un modelo de visión entrenado en simulación transfiere a la cámara real HBV-F2170HD V22 antes de desplegarlo en el robot.
- Depuración de calibración de cámara: el repositorio documenta los parámetros intrínsecos y las cantidades pendientes (extrínsecos, offset de articulaciones, distorsión de barril), lo que sirve como punto de partida para iterar la calibración contra el hardware real.
- Docencia y prototipado de robótica: al ser escenas USD ASCII editables y con licencia Apache 2.0, se pueden usar en cursos o pruebas rápidas de configuración de Isaac Sim sin partir de cero.
- Pruebas de estrés de controladores antes de despliegue: simular trayectorias y colisiones con el cubo y la mesa en Isaac Lab para detectar comportamientos inseguros antes de ejecutarlos en el SO-101 físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de políticas entrenadas, tasas de éxito, curvas de aprendizaje ni comparaciones cuantitativas de IL frente a RL/IRL, pese a que ese es el objetivo declarado del autor.

## Requisitos de hardware

- No aplica VRAM para pesos de modelo, ya que no hay red neuronal en el repositorio.
- Requiere NVIDIA Isaac Sim 6.x e Isaac Lab, lo que implica una GPU NVIDIA con soporte RTX; el renderizado con autoexposición RTX y dos cámaras exige una GPU con trazado de rayos en tiempo real.
- GPU recomendadas: no disponible en la información proporcionada. Por los requisitos habituales de Isaac Sim, se espera una GPU de gama alta de escritorio o de centro de datos, pero el autor no especifica modelos concretos.
- Ejecución en GPU de consumo: no confirmado en la documentación; el autor no indica configuraciones mínimas ni probadas.
- Despliegue: GUI de Isaac Sim (File → Open), carga programática en Isaac Lab con SimulationContext y apertura de stage vía omni.usd, o línea de comandos con isaaclab --exec.
- Latencia y throughput: no disponible.
- Dependencias de red: la mesa referencia un recurso online en S3 de NVIDIA, por lo que se requiere conexión a internet en la primera carga.
- Dependencia de rutas absolutas: so101_on_table.usda referencia C:/IsaacLab/assets/so101/usd/so101_free_base.usdc, por lo que hay que descargar el activo y reescribir la ruta o configurar la raíz de activos en Isaac Lab.

## Comparativa con modelos similares

| Criterio | SO-101 Isaac Sim / Isaac Lab Environment | Isaac Lab (assets oficiales) | SO-101 datasets (Triz1/so101_v3, v4, v5) |
|---|---|---|---|
| Tipo | Escenas USD para simulación | Framework y activos de simulación | Datos de demostraciones reales |
| Parámetros | No aplica | No aplica | No aplica |
| Contexto | No aplica | No aplica | No aplica |
| Rendimiento | Sin benchmarks publicados | No comparable | 182 episodios acumulados |
| Licencia | Apache 2.0 | No disponible en la información | No disponible en la información |
| Disponibilidad | Hugging Face, 0 descargas, 0 likes | Público (NVIDIA) | Hugging Face |

No se dispone de información suficiente para comparar cuantitativamente con otros entornos de simulación de terceros; la comparación se limita a las alternativas citadas en la propia model card.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona y no tiene parámetros entrenados; cualquier expectativa de inferencia lingüística es incorrecta.
- Rutas absolutas en Windows (C:/IsaacLab/assets/so101/usd/so101_free_base.usdc) que rompen la carga en otras máquinas hasta que se reescriban o se configure la raíz de activos.
- Dependencia de red para el recurso de mesa alojado en S3 de NVIDIA.
- Extrínsecos de cámara sin calibrar: provoca desplazamiento global de la imagen y compromete la correspondencia con la cámara real.
- Offset de articulaciones sin calibrar: introduce desviación en la posición de la pinza.
- Distorsión de barril de la lente no modelada: error estimado del 2–5 % en los bordes de la imagen.
- Calibración intrínseca previa fallida: el intento con tablero de 15 mm dio RMS de 8–15 px y fx/fy entre 2000 y 6000, valores no utilizables; el autor recomienda reimprimir el patrón con casillas de 30 mm e interior de 6×4.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin validación externa conocida.
- Licencia Apache 2.0 permite uso comercial, pero el activo del robot SO-101 y la mesa de Isaac Lab pueden tener sus propias condiciones que conviene revisar por separado.
- Sin resultados de sim2real publicados: no hay evidencia de que las políticas entrenadas en este entorno transfieran al robot físico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Triz1/so101_isaac_env
- Dataset de demostraciones reales asociado: Triz1/so101_v5 (referenciado en la model card; también Triz1/so101_v3 y Triz1/so101_v4)
- NVIDIA Isaac Sim: no se proporciona URL en la información disponible
- NVIDIA Isaac Lab: no se proporciona URL en la información disponible
