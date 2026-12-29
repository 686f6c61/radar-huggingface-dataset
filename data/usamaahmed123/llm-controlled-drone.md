# usamaahmed123/LLM-controlled-drone

## Resumen

LLM-controlled-drone es un proyecto de robótica open source que combina un modelo de lenguaje local, un detector de objetos YOLOv8 heredado de Ultralytics y un controlador de vuelo (PX4 o ArduPilot) para pilotar un dron mediante comandos en lenguaje natural. Lo mantiene el usuario de Hugging Face usamaahmed123 como fork de pratikPhadte/LLM-controlled-drone, y el repositorio publicado ocupa 0,2 GB con pesos `yolov8n.pt` y `yolov8s.pt` más clips de demostración.

El sistema no es un modelo fundacional propio, sino un repositorio de pesos e infraestructura: el LLM en tiempo de ejecución es Qwen 2.5 7B servido a través de Ollama, y el peso de la publicación son los detectores YOLOv8 y los materiales de la demo. Añade tres capacidades sobre el proyecto original: seguimiento de la persona más cercana ("follow me"), bloqueo y seguimiento de cualquier objeto detectado por ID o clase ("lock and follow"), y una consola de terminal (`drone_cli`) que muestra en vivo el razonamiento y las acciones del LLM.

Su relevancia es limitada y experimental: la propia documentación indica que el vuelo se ejecuta en firmware real en modo SITL (simulación), nunca en una aeronave física, y que las imágenes provienen de vídeo de stock de Pexels, no de la cámara del dron simulado. Es un banco de pruebas para agentes robóticos que traducen lenguaje natural a comandos de pilotaje, con rigor explícito sobre qué partes son reales y cuáles simuladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 (detector) + cadena de agentes para el pilotaje; el LLM externo es Qwen 2.5 7B |
| Parametros totales | No disponible (los pesos publicados incluyen `yolov8n.pt` y `yolov8s.pt`; el LLM se descarga por separado con `ollama pull qwen2.5:7b`) |
| Parametros activos | No es un modelo MoE; no aplica |
| Longitud de contexto | No disponible (depende del LLM configurado; Qwen 2.5 7B admite hasta 128K en generación larga, pero no se especifica en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (comandos en inglés en la documentación) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt` de Ultralytics) |

## Arquitectura y entrenamiento

El proyecto es un sistema multi-componente. En la versión clásica, ROS 2 orquesta tres nodos: `brain_node`, que agrega telemetría, invoca al LLM y publica consignas PX4 a 10 Hz; `yolo_detector`, que ejecuta YOLOv8 sobre la cámara de Gazebo y publica detecciones en JSON en el tópico `/yolo/detections`; y `ros_gz_bridge`, que transporta imágenes de Gazebo a `sensor_msgs/Image`. El sistema de tracking emplea YOLOv8 con BoT-SORT, con re-bloqueo cuando el objetivo se pierde temporalmente.

En la rama de ArduPilot, el mismo concepto se aplica sobre ArduCopter SITL en modo GUIDED, con telemetría vía MAVProxy o Mission Planner. El LLM (Qwen 2.5 7B en Ollama, en `127.0.0.1:11434`) traduce comandos en inglés a acciones de vuelo; sin Ollama disponible, la consola usa respuestas grabadas de una ejecución previa y, para "lock the person", un parser por palabras clave. No se documenta entrenamiento propio del LLM ni del detector; se emplean pesos preentrenados de Ultralytics.

## Capacidades

- Detección de objetos en tiempo real con YOLOv8 (`yolov8n.pt` en vivo, `yolov8s.pt` para tracking offline).
- Tracking de instancias con IDs persistentes mediante BoT-SORT, con re-identificación tras pérdidas breves.
- Interpretación de comandos en lenguaje natural (`take off`, `follow me`, `stop following`, `return home`, `lock the person`).
- Seguimiento de persona más cercana a distancia y altura configurables ("follow me").
- Bloqueo y seguimiento de cualquier objeto detectado por ID o clase ("lock and follow"), con hover manteniendo el objetivo centrado.
- Consola interactiva `drone_cli` que muestra el razonamiento del LLM y las acciones ejecutadas en directo.
- Soporte dual de controladores: PX4 con Gazebo vía ROS 2 y ArduCopter SITL con Mission Planner o MAVProxy.
- Despliegue opcional en Google Colab con el notebook `LLM_drone_colab.ipynb`.
- Procesado offline de clips de vídeo reales con seguimiento YOLO y vídeo compuesto.

## Casos de uso

- Investigación en agentes robóticos: banco de pruebas reproducible en SITL para estudiar cómo un LLM de 7B traduce instrucciones en inglés a consignas de vuelo a 10 Hz sin arriesgar hardware.
- Desarrollo de seguimiento de objetivos: validación de pipelines YOLOv8 + BoT-SORT con re-bloqueo sobre clips reales de Pexels antes de integrarlos en un dron físico.
- Órbita y seguimiento de personas en simulación: probar la lógica de hover manteniendo un objetivo centrado y de seguimiento a distancia y altura fijas antes de portar los parámetros a campo.
- Formación y docencia en robótica aérea: el notebook de Colab permite a estudiantes ejecutar PX4 + Gazebo + Qwen 2.5 7B sin instalar ROS 2 en local.
- Integración con estaciones de tierra: la variante con Mission Planner (Ubuntu y Windows con scripts `.bat`) sirve para validar comandos GUIDED en ArduCopter con la interfaz de planificación de misión habitual.
- Prototipado de interfaz conversacional de mando: la consola `drone_cli` con historial de razonamiento es útil para evaluar UX de comandos naturales y detectar fallos de interpretación.
- Comparación de controladores: el mismo guion de comandos ejecutado en PX4/Gazebo y en ArduCopter SITL permite contrastar el comportamiento de ambos stacks ante las mismas órdenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- La model card no indica VRAM mínima ni GPU recomendada. El componente más pesado en inferencia es Qwen 2.5 7B, que se ejecuta localmente vía Ollama; no se cita una cuantización concreta.
- No se documenta si el sistema cabe en GPU de consumo ni cuáles.
- Opciones de despliegue: Ollama con `ollama pull qwen2.5:7b` en `127.0.0.1:11434`; PX4 + Gazebo + ROS 2 (o ArduPilot SITL con MAVProxy/Mission Planner) con Python 3, `pymavlink`, `opencv-python` y `ultralytics`; Mono en Ubuntu para Mission Planner; Google Colab como alternativa.
- En Ubuntu también se citan herramientas de entorno gráfico virtual (Xvfb en `:8`, xfwm4, xfce4-terminal) para reproducir la demo en pantalla virtual.
- Latencia y throughput no disponibles. La única cadencia mencionada es la publicación de consignas PX4 a 10 Hz desde `brain_node`.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para comparar con proyectos equivalentes (p. ej. otros agentes de vuelo controlados por LLM) en parámetros, contexto, rendimiento ni disponibilidad. La tabla siguiente recoge solo lo declarado en la model card.

| Proyecto | Base | Controlador | LLM | Licencia | Estado |
|---|---|---|---|---|---|
| usamaahmed123/LLM-controlled-drone | Fork de pratikPhadte/LLM-controlled-drone | PX4 (Gazebo) y ArduCopter SITL | Qwen 2.5 7B vía Ollama (o respuestas grabadas) | AGPL-3.0 | Publicado en HF (0 descargas, 0 likes en el momento de la creación) |
| Comparativas adicionales | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El vuelo es exclusivamente en simulación (SITL de ArduCopter o PX4 en Gazebo); la model card advierte explícitamente de que no se ha probado en una aeronave física.
- La cámara es vídeo de stock de Pexels: los movimientos del dron no afectan a la imagen, por lo que no existe cierre del lazo visual real.
- El LLM depende de Ollama en ejecución; si no está activo, se usan respuestas grabadas previas y, para "lock the person", un parser por palabras clave, lo que degrada la fidelidad del comportamiento.
- Licencia AGPL-3.0: copyleft fuerte, con obligaciones de liberar código derivado; conviene revisar el encaje antes de cualquier uso comercial o distribuido.
- El propio proyecto original reconoce que el código se generó con un LLM; no se documentan pruebas formales de software ni de seguridad de vuelo.
- No hay datos de benchmarks, cuantizaciones, idiomas ni VRAM en la publicación, por lo que las cifras de rendimiento no se pueden extrapolar.
- El repositorio llevaba 0 descargas y 0 likes en el momento de la consulta, lo que indica un estado incipiente de validación por la comunidad.
- La página de Hugging Face está truncada en la información proporcionada (la sección de tópicos ROS 2 se corta), por lo que puede haber detalles de integración no recogidos aquí.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/usamaahmed123/LLM-controlled-drone
- Código del fork: https://github.com/usamaahme/LLM-controlled-drone
- Proyecto original: https://github.com/pratikPhadte/LLM-controlled-drone
- Qwen 2.5 7B Instruct (LLM usado): https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Ultralytics: https://github.com/ultralytics/ultralytics
- ArduPilot: https://ardupilot.org
- Mission Planner: https://ardupilot.org/planner/
- Mission Planner (descarga): https://firmware.ardupilot.org/Tools/MissionPlanner/MissionPlanner-latest.zip
- Vídeos de Pexels: https://www.pexels.com/video/13947025/, https://www.pexels.com/video/13560476/, https://www.pexels.com/video/6573936/, https://www.pexels.com/video/6573933/
- Demo del proyecto original (YouTube): https://www.youtube.com/watch?v=cimnMgLYCnY&t=406s
- Sitio del autor del fork: https://usama-ahmed-ai.vercel.app
