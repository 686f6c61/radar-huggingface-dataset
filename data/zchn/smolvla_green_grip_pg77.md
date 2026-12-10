# zchn/smolvla_green_grip_PG77

## Resumen

PG77 es una política de robótica basada en SmolVLA, un modelo de visión-lenguaje-acción (VLA) afinado para controlar un brazo robótico SO-101 en una tarea concreta: agarrar un arco rojo ("grip the red arch") tumbado de lado. Lo desarrolla el usuario zchn como checkpoint de investigación y se distribuye bajo licencia Apache 2.0. El modelo parte de la base lerobot/smolvla_base y se ha afinado sobre un conjunto de episodios de demostración reales recogidos con el propio brazo.

El modelo recibe una imagen de cámara frontal fija, una imagen de cámara de muñeca, ambas a 480 x 640, y un vector de estado de 24 valores (posiciones, cargas, corrientes y velocidades de las 6 articulaciones). Devuelve trozos de acciones, cada una con 6 objetivos articulares. Con 450 millones de parámetros, es un modelo compacto pensado para inferencia en hardware modesto, integrado en el ecosistema LeRobot 0.6.2 con el tipo de política `smolvla`.

Su relevancia es acotada: se trata de un checkpoint de investigación sin validación en el brazo real, con resultados preliminares en un gemelo MuJoCo del SO-101. No es un modelo de propósito general ni está pensado para producción; sirve como referencia de afinado de SmolVLA para tareas de manipulación específicas y para estudiar la relación entre la orientación del agarre planificado y el éxito de la tarea.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SmolVLA (visión-lenguaje-acción), política de imitación sobre base lerobot/smolvla_base |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el prompt de tarea está en inglés: "grip the red arch") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

PG77 es un afinado de SmolVLA, la política de visión-lenguaje-acción ligera del ecosistema LeRobot. La arquitectura combina un codificador visual que procesa dos cámaras (frontal fija y de muñeca) con un codificador de instrucción en lenguaje natural y una cabeza de acciones que emite trozos de comandos articulares. La entrada de estado es un vector de 24 valores que agrega posiciones, cargas, corrientes y velocidades de las 6 articulaciones del SO-101. La salida son chunks de acciones con 6 objetivos articulares por acción.

El entrenamiento parte de una cadena de afinados: lerobot/smolvla_base, seguido de PG52 (paso 20.000, entrenado 6.000 pasos adicionales sobre 434 episodios reales) y PG67 (paso 6.000, no publicado), que es el checkpoint de arranque de este modelo. PG77 se entrenó durante 2.000 pasos sobre 183 episodios de arco del dataset DG39 (eliminado; sus episodios son los primeros de DG41 y DG44), con tamaño de lote 4 y tasa de aprendizaje 1e-5 sobre un Mac con MPS. Los episodios de entrenamiento están en el dataset zchn/so101_green_grip_DG44. La configuración completa y la lista de episodios están en `train_config.json`.

## Capacidades

- Control de manipulación robótica: genera trayectorias de 6 articulaciones para un brazo SO-101 en la tarea de agarrar un arco rojo tumbado de lado.
- Percepción visual multimodal: procesa simultáneamente una cámara frontal fija y una cámara de muñeca a 480 x 640.
- Condicionamiento por instrucción en lenguaje natural: acepta el texto de tarea "grip the red arch".
- Fusión de estado propioceptivo: integra posiciones, cargas, corrientes y velocidades de las 6 articulaciones como vector de 24 valores.
- Emisión de acciones por chunks: predice secuencias de objetivos articulares en lugar de comandos aislados.
- Arranque desde posición de descenso: la política asume que un planificador previo coloca el brazo en el hover sobre la pieza ("descent start").
- No soporta tool calling, function calling, agentes multi-paso, diálogo multilingüe ni otras capacidades de propósito general: es una política de imitación específica de tarea.

## Casos de uso

- Investigación en aprendizaje por imitación: reproducir el pipeline de afinado de SmolVLA sobre un brazo SO-101 y estudiar cómo varía el éxito con el número de pasos y episodios, usando `train_config.json` como referencia.
- Estudio de la relación entre orientación de agarre y éxito: el autor documenta que la dirección del agarre planificado predice el resultado (11 de 12 intentos exitosos a unos -140 o 180 grados respecto a la línea radial, frente a 9 de 28 en el rango +130 a +171), lo que permite analizar el sesgo geométrico de la política.
- Validación en gemelo digital: ejecutar la política en un gemelo MuJoCo del SO-101 antes de transferirla al brazo real, como hace el propio autor (9 de 20 intentos exitosos en el gemelo).
- Docencia y demostración de VLA ligeros: servir como ejemplo práctico de un modelo de 450 millones de parámetros que cabe en hardware de consumo y se integra con LeRobot 0.6.2.
- Punto de partida para nuevos afinados: reutilizar PG77 como checkpoint intermedio en la cadena de entrenamiento para otras tareas de agarre sobre el mismo brazo y mesa.
- Análisis de límites articulares: el autor observa que 8 de los 11 fallos terminaron en el límite de rotación de muñeca, lo que convierte al modelo en material útil para estudiar saturación de articulaciones en políticas de imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la información disponible. El autor sí reporta una evaluación en gemelo MuJoCo:

| Evaluación | Resultado |
|---|---|
| Intentos en gemelo MuJoCo | 9 de 20 exitosos (10 posiciones, 2 intentos cada una) |
| Fallos por límite de rotación de muñeca | 8 de 11 fallos |
| Éxito según orientación del agarre (≈ -140° o 180°) | 11 de 12 intentos |
| Éxito según orientación del agarre (+130° a +171°) | 9 de 28 intentos |
| Prueba en brazo real | no realizada |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 450 millones de parámetros en safetensors, el peso del modelo ronda 1,2 GB en el repositorio, por lo que en precisión completa cabría en GPUs de consumo con holgura.
- GPU recomendadas: no disponible. El autor entrenó en un Mac con backend MPS, lo que indica que el modelo es ejecutable en hardware Apple Silicon.
- Cabe en GPU de consumo: probablemente sí por tamaño, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: LeRobot 0.6.2 con el tipo de política `smolvla`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a una política robótica de este tipo).
- Latencia y throughput: no disponibles.
- Hardware robótico asociado: un brazo SO-101 con cámara frontal fija (`observation.images.front`) y cámara de muñeca (`observation.images.handeye`) a 480 x 640, más un planificador externo que coloca el brazo en la posición de descenso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zchn/smolvla_green_grip_PG77 | 450 M | no disponible | Agarre de arco rojo con SO-101 | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | Política VLA base para manipulación | no disponible en la información | Hugging Face |
| Otros afinados de la cadena (PG52, PG67) | no disponible | no disponible | Misma tarea, distintos pasos de entrenamiento | no disponible | PG52 no publicado, PG67 no publicado |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación sin pruebas de seguridad: el autor lo declara explícitamente no validado para seguridad.
- Sin evaluación en el brazo real: los únicos resultados son en un gemelo MuJoCo (9 de 20 intentos exitosos).
- Funciona solo en el montaje para el que fue entrenado: un único brazo SO-101, sus cámaras concretas y su mesa.
- Requiere un planificador externo que coloque el brazo en la posición de descenso antes de cada episodio; no gestiona la aproximación desde posiciones arbitrarias.
- Sesgo geométrico documentado: el éxito depende fuertemente de la orientación del agarre planificado, con peor rendimiento en el rango +130 a +171 grados.
- Saturación de articulaciones: 8 de los 11 fallos en el gemelo terminaron en el límite de rotación de muñeca, lo que sugiere un problema de alcance o de planificación que la política no resuelve.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí de generalización limitada: al ser una política de imitación sobre 183 episodios, cualquier cambio de iluminación, posición de cámara u objeto puede degradar el comportamiento.
- Idiomas: no se documenta soporte multilingüe; la instrucción de tarea está en inglés.
- Licencia Apache 2.0: permite uso comercial, pero la falta de validación y de pruebas de seguridad desaconseja su uso en producción sin una evaluación propia exhaustiva.
- Dataset de entrenamiento parcialmente eliminado (DG39), lo que dificulta la reproducibilidad exacta del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zchn/smolvla_green_grip_PG77
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/zchn/so101_green_grip_DG44
- LeRobot (librería): https://github.com/huggingface/lerobot
