# Superstar111/stir_videomesh_1cmd

## Resumen

`Superstar111/stir_videomesh_1cmd` es una política de visión-lenguaje-acción (VLA) basada en π0.5, ajustada con el framework openpi de Physical Intelligence para un brazo robótico YAM Ultra 2 equipado con una mano Sharpa Wave de 28 articulaciones. El modelo ejecuta en un único episodio toda la cadena de tareas "coger la cuchara, recoger los garbanzos, verterlos en la olla y remover", bajo una sola instrucción en lenguaje natural.

El interés del repositorio es metodológico más que de producto: documenta un experimento sobre qué aprende una política cuando el dataset de entrenamiento (300 trayectorias, 149.856 frames) lo genera un agente de código que construye mallas de interacción mano-herramienta a partir de 20 vídeos humanos. El propio autor lo etiqueta explícitamente como línea base y advierte de que solo se ha entrenado y evaluado en simulación, nunca en el robot real.

El modelo no está pensado para uso en producción: no declara licencia, no tiene descargas ni likes, y su análisis de agarre muestra que la presa aprendida no cumple la regla de power grasp del laboratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π0.5, ajustada con openpi |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la instrucción de entrenamiento es una única cadena en inglés) |
| Licencia | no disponible |
| Formato de pesos | no disponible (tamaño del repo: 12,4 GB) |
| Entrada | Imágenes de cámara (cabeza, muñeca, cam1) a 284 x 160, 10 Hz |
| Salida | Objetivos articulares para 28 articulaciones (brazo + mano) |
| Hardware objetivo | Brazo YAM Ultra 2 + mano Sharpa Wave (28 articulaciones) |
| Entrenamiento | Solo simulación; 300 trayectorias, 149.856 frames, 133.842 filas de entrenamiento |

## Arquitectura y entrenamiento

El modelo es una política π0.5 ajustada mediante openpi sobre un conjunto de 300 trayectorias generadas por un agente de código en un entorno simulado. Cada episodio tiene entre 475 y 633 pasos (mediana 488,0) y se usa completo, sin recorte. Las imágenes se renderizaron a partir de los estados originales registrados por el agente (pose de cada cuerpo y ángulos articulares a 10 Hz, fotograma a fotograma, sin replay físico), con resolución 284 x 160 y tres cámaras: cabeza, muñeca y cam1. Las acciones son los objetivos articulares que el agente envió al simulador, verificados bit a bit en los 300 ficheros.

El dato diferencial del experimento es el origen de las trayectorias: el agente recibió la tarea, los criterios de éxito, el simulador con sus assets y 20 vídeos de demostración humana. A partir de tres de esos vídeos construyó cuatro grafos de interacción mano-herramienta (landmarks de mano de un detector de pose, puntos del mango colocados a mano por el agente, con una incertidumbre de escala estimada por él mismo en torno al 25 %) y ajustó un agarre de la mano robótica. Su primer pickup deliberado usó ese agarre y 126 de las 130 trayectorias auditadas repiten exactamente ese agarre más una precarga fija; las otras 4 difieren en 0,014 rad en una articulación del índice. El agente escribió sus propios controladores: 9 versiones de implementación produjeron los 300 ficheros, y según sus propios registros ejecutó 917 episodios completos con 793 éxitos según su propia comprobación.

La instrucción de lenguaje es una única cadena asignada en postprocesado (los ficheros entregados no contienen texto): "pick up the spoon, scoop the beans, pour them into the pot and stir".

## Capacidades

- Ejecución de una cadena de tareas de manipulación larga (pickup, scoop, vertido y removido) en un solo episodio y bajo una sola instrucción.
- Control de un brazo YAM Ultra 2 con mano Sharpa Wave de 28 articulaciones, con objetivos articulares a 10 Hz.
- Política condicionada por imagen (tres cámaras) y por una instrucción de lenguaje fija.
- Aprendizaje de agarres a partir de mallas de interacción extraídas de vídeo humano.
- No hay evidencia de soporte de tool calling, agentes multi-paso fuera del episodio, capacidades multilingües ni modos de razonamiento explícito.
- No dispone de estado privilegiado en inferencia: el controlador que generó los datos sí usaba poses de objetos y garbanzos y fuerzas de contacto del simulador, algo que una política basada en cámara no puede leer.

## Casos de uso

- Línea base de referencia en investigación VLA: sirve para medir qué logra una política entrenada exclusivamente con trayectorias generadas por un agente de código, antes de invertir en teleoperación humana o en datos reales.
- Estudio de la brecha sim-a-real en manipulación con mano articulada: el modelo permite comparar el rendimiento en simulación con la regla de agarre del laboratorio y detectar que el agarre aprendido no la cumple.
- Auditoría de datasets sintéticos: el repositorio documenta el trazado completo de cada fichero hasta su grabación original (inicio y objetivos articulares idénticos bit a bit, 300 de 300 verificados), lo que lo convierte en un caso de estudio de trazabilidad.
- Evaluación de la calidad de la tarea de removido: los datos publicados permiten analizar si el removido es efectivo (desplazamiento de garbanzos de 0,01 / 10,70 / 20,82 mm en mínimo / mediana / máximo por episodio, frente a un recorrido del borde del cuenco de la cuchara de 10,1 / 12,0 / 16,1 cm).
- Investigación sobre selección sesgada de datos: el agente admitió en su dataset solo episodios en los que un garbanzo se movió 2 mm o más durante el barrido de removido, lo que convierte al modelo en un ejemplo útil para estudiar cómo el filtrado del generador sesga la política resultante.
- Pruebas de reproducibilidad de pipelines openpi: el modelo permite validar el flujo de ajuste de π0.5 con openpi sobre un dataset propio antes de escalar a un robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento son del propio dataset y del agente generador, no del modelo evaluado de forma independiente: 917 episodios completos ejecutados por el agente con 793 éxitos según su propia comprobación; 300 de 300 ficheros entregados entre ellos; y, en el removido, desplazamiento de garbanzos por episodio de 0,01 / 10,70 / 20,82 mm (mínimo / mediana / máximo), con al menos un garbanzo moviéndose 2 mm o más en 300 de 300 episodios y 5 mm o más en 300 de ellos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 12,4 GB, lo que da una cota inferior del espacio en disco necesario, pero no se publica el desglose entre pesos y otros artefactos.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. El único stack mencionado es openpi (Physical Intelligence) para el ajuste; no se documenta servidor de inferencia, cuantización ni formato de pesos.
- Latencia y throughput: no disponible. El único dato temporal es la frecuencia de las observaciones del dataset, 10 Hz (0,1 s por paso).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Superstar111/stir_videomesh_1cmd | no disponible | no disponible | sin benchmarks publicados; solo simulación | no disponible | Hugging Face, 0 descargas, 0 likes |
| π0.5 (Physical Intelligence, base) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |
| Alternativas VLA de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo simulación: el modelo no se ha ejecutado nunca en el robot real, según declara el propio autor.
- No cumple la regla de agarre del laboratorio: la mano sujeta el mango a unos 75 mm de su extremo con un extremo libre de unos 14 mm (dentro de la regla de 5-20 mm), pero en ninguna observación de agarre dos o más dedos tocan el mango con sus eslabones proximal o medio, por lo que el power grasp no puede sostenerse (cota superior solo por contacto igual a 0). Pulgar e índice quedan a unos 66 grados alrededor del mango y la fuerza de agarre es de unos 9 N.
- El test de dirección de fuerza del evaluador no puede ejecutarse sobre estas grabaciones porque solo conservan magnitudes de fuerza.
- Estado privilegiado en los datos: el controlador generador usaba poses de objetos y garbanzos y fuerzas de contacto del simulador; una política de cámara no puede acceder a esa información, lo que introduce una discrepancia entre entrenamiento y despliegue.
- Sesgo de selección en el dataset: solo se admitieron episodios en los que un garbanzo se movió 2 mm o más durante el barrido de removido.
- Removido poco efectivo: la mediana de desplazamiento de los garbanzos es de 10,70 mm pese a un recorrido del borde de la cuchara de 12,0 cm de mediana.
- Retención final estática: el 3,8 % de todos los frames (5.692 de 149.856) corresponden a la racha final de quietud del episodio, con mediana de 9,0 frames y hasta 150.
- Escala incierta en la extracción de mallas: el propio agente estimó una incertidumbre de escala de alrededor del 25 %.
- Instrucción única y fija: todos los episodios comparten la misma cadena de texto, asignada en postprocesado; no hay evidencia de generalización a otras instrucciones.
- Licencia no disponible: no se declaran términos de uso comercial, por lo que no debe asumirse ningún permiso.
- Sin métricas de inferencia: no se publican requisitos de VRAM, latencia ni formato de pesos, lo que impide planificar un despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/stir_videomesh_1cmd
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
