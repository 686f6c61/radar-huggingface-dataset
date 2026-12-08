# RedCatTeam/SmolVLA-Roboarm

## Resumen

SmolVLA-Roboarm es un modelo de visión-lenguaje-acción (VLA) desarrollado por RedCatTeam, un fine-tuning del modelo base lerobot/smolvla_base (450 millones de parámetros) sobre el dataset Roboarm-v1. El modelo recibe dos imágenes de cámara (una frontal fija y otra montada en el efector final), el estado articular de un brazo robótico de 5 grados de libertad más pinza, y una instrucción en lenguaje natural en inglés; como salida produce secuencias de 50 objetivos de posición articular que controlan el brazo en un entorno simulado de MuJoCo.

El problema que aborda es el aprendizaje de políticas de manipulación condicionadas por lenguaje en escenarios de tipo pick-and-place: el robot debe recoger un cubo de color concreto y depositarlo sobre un plato del color indicado en la instrucción. Se entrenó en cinco salas simuladas con materiales y colores distintos (roble, mármol blanco, mármol negro, escritorio de nogal y banco de taller de acero), lo que lo convierte en una referencia útil para estudiar generalización visual y localización espacial en políticas VLA pequeñas.

Es relevante ahora porque ejemplifica el patrón de fine-tuning ligero sobre SmolVLA para tareas robóticas concretas, con un coste de entrenamiento muy bajo (unas 1,4 horas en una RTX 5070 Ti con 7,7 GB de VRAM) y una licencia permisiva Apache 2.0. No obstante, su tasa de éxito en bucle cerrado es del 14 %, por lo que debe interpretarse como una línea base reproducible más que como una política lista para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SmolVLA (backbone SmolVLM2-500M con 16 capas VLM + experto de acción con flow matching) |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; sin versiones GGUF publicadas) |
| Idiomas soportados | inglés (instrucciones de tarea) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot 0.7.0) |

## Arquitectura y entrenamiento

El modelo parte de lerobot/smolvla_base, que combina un backbone de visión-lenguaje SmolVLM2-500M de 16 capas con un experto de acción entrenado mediante flow matching. La política consume dos cámaras: la frontal a 240×320 píxeles (renombrada internamente a camera1) y la de muñeca a 120×160 (camera2), ambas redimensionadas con relleno a 512×512. La entrada de estado es un vector de 6 dimensiones (5 articulaciones en radianes más apertura de pinza en metros) y la salida es un chunk de 50 objetivos de posición articular.

El fine-tuning se realizó con LeRobot 0.7.0 mediante `lerobot-train` con los valores por defecto de SmolVLA: optimizador AdamW, tasa de aprendizaje 1e-4 con calentamiento y decaimiento coseno, tamaño de chunk 50 y batch de 32. Se entrenaron 10.000 pasos (aproximadamente 10,5 épocas) sobre Roboarm-v1, un dataset de 200 episodios, 30.632 fotogramas a 20 fps y 115 instrucciones distintas. La pérdida descendió de 0,75 a 0,20 en el paso 800, a 0,047 en el paso 5.000 y a 0,026 en el paso 10.000. El entrenamiento completo requirió unas 1,4 horas en una única RTX 5070 Ti con 7,7 GB de VRAM.

## Capacidades

- Generación de acciones motoras condicionadas por lenguaje: traduce instrucciones como "Put the blue cube on the green plate" en secuencias de 50 objetivos de posición articular para un brazo de 5 grados de libertad más pinza.
- Percepción visual multi-cámara: integra una vista frontal fija y una vista de muñeca para localizar cubos y platos.
- Comprensión de instrucciones con referencias a color y objeto (cubo, plato) en inglés.
- Ejecución de la estructura completa de la tarea: aproximación, cierre de pinza, elevación y transporte hacia el plato objetivo; según la model card, cuando el modelo se aproxima a menos de 3 cm del cubo, siempre lo eleva.
- Control en bucle cerrado con re-planificación: la política puede re-evaluarse cada 10, 25 o 50 acciones (la model card indica que re-planificar cada 10 o 25 acciones no cambió el resultado a 5.000 pasos).
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM; es una política robótica, no un agente conversacional.
- Capacidad multilingüe: no disponible; solo se documenta inglés.

## Casos de uso

- Línea base reproducible para investigación en VLA: sirve como punto de partida y referencia de comparación para nuevos fine-tunings sobre Roboarm-v1, dado que la model card documenta el recetario completo, la pérdida por paso y los scripts de evaluación en `eval/`.
- Estudio de localización visual en manipulación: al ser el cuello de botella identificado la precisión de alcance (el 74 % de los episodios falla por cerrar la pinza a varios centímetros del cubo), es útil para experimentar con aumentos de datos, distractores o arquitecturas de percepción.
- Evaluación de generalización a nuevas disposiciones: el conjunto de evaluación usa posiciones, colores, iluminación y ruido de cámara distintos a los del entrenamiento (semilla 777), lo que permite medir robustez ante cambios de layout.
- Docencia y prototipado en robótica simulada: con 450 M de parámetros y 0,9 GB de repositorio, se puede ejecutar en una GPU de consumo y desplegar en MuJoCo para prácticas de aprendizaje por imitación.
- Pruebas de re-planificación y control: permite comparar frecuencias de re-planificación (cada 10, 25 o 50 acciones) y su efecto en tareas de pick-and-place en simulación.
- Desarrollo de pipelines LeRobot: ejemplifica la integración de `SmolVLAPolicy`, `make_pre_post_processors` y el renombrado de cámaras en un flujo de entrenamiento e inferencia con LeRobot 0.7.0.
- Generación de datos sintéticos y aumentos: el código de generación de Roboarm-v1 está disponible y puede reutilizarse para ampliar demostraciones y atacar la limitación de localización.

## Benchmarks y rendimiento

Evaluación en bucle cerrado en MuJoCo sobre disposiciones nuevas (semilla 777), éxito definido como cubo reposando sobre el plato solicitado en menos de 12 segundos:

| Checkpoint | Episodios | Alcanza el cubo (< 3 cm) | Eleva el cubo | Éxito |
|---|---|---|---|---|
| 2.500 pasos | 10 | no disponible | no disponible | 10 % |
| 5.000 pasos | 20 | no disponible | no disponible | 10 % |
| 10.000 pasos (este modelo) | 50 | 26 % | 26 % | 14 % |

Desglose por sala del checkpoint de 10.000 pasos (10 episodios por sala):

| Sala | Éxito |
|---|---|
| kitchen_oak | 20 % |
| marble_white_studio | 0 % |
| marble_black_lounge | 0 % |
| office_walnut | 20 % |
| workshop_steel | 30 % |

Una segunda ejecución de 50 episodios del mismo checkpoint dio un 12 % de éxito. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM de entrenamiento documentada: 7,7 GB en una RTX 5070 Ti para 10.000 pasos con batch 32 y chunk 50.
- VRAM de inferencia estimada: no disponible de forma explícita; con 450 M de parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 1,8 GB, y en fp16/bf16 alrededor de 0,9 GB, a lo que hay que sumar activaciones y memorias intermedias del backbone visual.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para entrenamiento según la experiencia del autor; para inferencia, una GPU de consumo reciente (RTX 5070 Ti o superior) es suficiente.
- Cabe en GPU de consumo: sí, el autor entrenó en una RTX 5070 Ti; no se documentan pruebas en GPUs de gama baja.
- Opciones de despliegue: LeRobot 0.7.0 (`SmolVLAPolicy.from_pretrained`) con PyTorch y CUDA; la model card no menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la evaluación se realiza en MuJoCo con episodios de hasta 12 segundos, pero no se publican cifras de latencia por acción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA-Roboarm | 450 M | no disponible | 14 % de éxito en Roboarm-v1 (MuJoCo) | Apache 2.0 | Hugging Face (LeRobot) |
| lerobot/smolvla_base | 450 M | no disponible | no disponible (modelo base sin fine-tuning específico) | no disponible en la información | Hugging Face (LeRobot) |
| Alternativas VLA de mayor tamaño (p. ej. familias OpenVLA o RT-2) | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar con el modelo base del que deriva; no se dispone de datos de benchmarks de alternativas comparables en la búsqueda realizada.

## Limitaciones y advertencias

- Tasa de éxito baja (14 %): debe tratarse como línea base de Roboarm-v1, no como una tarea resuelta.
- Solo simulación: entrenado y evaluado sobre renders rasterizados de MuJoCo; no hay evidencia de transferencia a un robot físico.
- Cuello de botella de localización: en aproximadamente tres cuartos de los episodios la pinza se cierra a varios centímetros del cubo; 200 demostraciones en cinco salas, ocho colores y distractores aleatorios no bastan para una localización visual fiable.
- Fuerte dependencia de la sala: éxito del 0 % en las dos salas de mármol (blanco y negro) frente al 30 % en el banco de taller de acero.
- Idioma: las instrucciones solo se documentan en inglés; no hay soporte multilingüe verificado.
- Sin soporte de tool calling ni razonamiento agéntico: es una política de acción, no un modelo de lenguaje general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base lerobot/smolvla_base y del dataset Roboarm-v1 antes de un despliegue comercial.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card advierte de un fallo de rutas con repo-id en Windows en LeRobot 0.7, por lo que se recomienda descargar el snapshot a una carpeta local.
- Riesgo de alucinación en el sentido de acciones incorrectas: el modelo puede ejecutar la secuencia de transporte con la pinza vacía, lo que en un sistema real podría provocar colisiones o manipulaciones erróneas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedCatTeam/SmolVLA-Roboarm
- Dataset Roboarm-v1: https://huggingface.co/datasets/RedCatTeam/Roboarm-v1
- Colección Roboarm: https://huggingface.co/collections/RedCatTeam/roboarm-6b16d7b39e0082a4a8a8b7e6
- Organización RedCatTeam: https://huggingface.co/RedCatTeam
- Modelo base SmolVLA: https://huggingface.co/lerobot/smolvla_base
