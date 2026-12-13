# Superstar111/pi05-yam-sharpa-pickscoop-blockrest-p1-6k

## Resumen

π0.5 es un modelo vision-language-action (VLA) desarrollado por Physical Intelligence, disenado para controlar robots manipuladores a partir de instrucciones en lenguaje natural e imagenes de camaras. Este repositorio concreto, publicado por el usuario Superstar111, contiene un fine-tune del checkpoint base `pi05_base` de openpi para un brazo YAM equipado con una mano Sharpa Wave de 22 articulaciones, orientado a una tarea simulada de coger una cuchara y recoger garbanzos.

El modelo se ha entrenado exclusivamente en simulacion con 300 trayectorias generadas por un controlador profesor autonomo, y no se ha ejecutado en un robot real. El autor lo presenta explicitamente como un checkpoint de comparacion, no como el modelo elegido para publicacion, con una tasa de exito de 31/50 en el mejor de los protocolos de evaluacion descritos, frente a 25/25 del controlador profesor.

La relevancia de este repositorio es acotada: sirve como referencia tecnica para investigadores que trabajen con openpi y quieran reproducir o comparar politicas de dos habilidades encadenadas en un mismo episodio, con un horizonte de accion de 10 pasos a 10 Hz y 28 articulaciones de control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π0.5 de openpi), transformer multimodal con entrada de estado discreto y salida de acciones |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: prompt de texto, 3 imagenes de 284 x 160 y vector de estado de 56 dimensiones) |
| Tipos de cuantizacion | no disponible (pesos en formato nativo de openpi, presumiblemente bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (sujeta a los terminos de openpi y del modelo base `pi05_base`) |
| Formato de pesos | parametros de openpi en `checkpoint/params/` (pesos EMA), con `norm_stats.json` y `SHA256SUMS` |
| Articulaciones controladas | 28 (6 del brazo como offsets, 22 de la mano en absoluto) |
| Horizonte de accion | 10 pasos a 10 Hz |
| Tamano del repositorio | 12,4 GB |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` de Physical Intelligence y se ha afinado completamente (full fine-tune) con openpi en el commit `d197906`, una version modificada que anade las configuraciones del autor y que no se incluye en el repositorio. La configuracion `pi05_…_2skill_hcw_nojit` usa estado discreto como entrada, horizonte de accion de 10 a 10 Hz y 28 articulaciones: 6 del brazo expresadas como offsets respecto al comando anterior y 22 de la mano en valores absolutos. La entrada combina un prompt de texto, tres imagenes RGB de 284 x 160 (camara de cabeza, muneca y cam1) y un vector `observation/state` de 56 dimensiones (28 angulos medidos seguidos de 28 objetivos previos en radianes).

El entrenamiento se realizo durante 6.000 pasos con batch 32, semilla 43 y las estadisticas de normalizacion del propio dataset, en una unica NVIDIA H200. Los datos son 300 trayectorias simuladas grabadas el 21 de noviembre de 2026 por el controlador final de una sesion de profesor basada en agente de codificacion autonomo, sobre una escena con una cuchara apoyada en un soporte sobre una pila de bloques y garbanzos. Tras el filtro de inactividad del empaquetador quedaron 93.600 filas de entrenamiento, cada una con un chunk de 10 objetivos de articulaciones a 10 Hz, todas bajo el mismo prompt: "pick up the spoon and scoop the beans". El checkpoint publicado corresponde al paso 5.999 (ultimo guardado) con pesos EMA.

## Capacidades

- Generacion de acciones de control de 28 articulaciones a 10 Hz a partir de observaciones multimodales (texto, tres camaras y estado de articulaciones).
- Ejecucion de dos habilidades encadenadas en un mismo episodio bajo una unica instruccion en lenguaje natural: coger la cuchara y recoger garbanzos.
- Control en bucle cerrado en simulacion, con reevaluacion de la observacion en cada consulta.
- Manejo de manos antropomorficas de 22 articulaciones con objetivos absolutos y brazo de 6 articulaciones con objetivos relativos al comando previo.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso simbolico, vision general, audio ni modo thinking; es un modelo de politica robotica, no un asistente conversacional.
- Capacidades multilingues: no disponible; el unico prompt documentado esta en ingles.

## Casos de uso

- Investigacion en VLA con openpi: servir como punto de comparacion reproducible frente a otros checkpoints del mismo run o de runs distintos, dado que el autor lo etiqueta explicitamente como checkpoint de comparacion.
- Estudio de encadenamiento de habilidades: analizar como una unica instruccion compuesta ("pick up the spoon and scoop the beans") se descompone en dos subtareas dentro de un mismo episodio de 329 pasos.
- Benchmarking de protocolos de ejecucion de chunks: el autor evalua ejecutando 2, 5 o 7 de las 10 filas predichas por consulta, lo que permite estudiar el compromiso entre reactividad y suavidad del control.
- Validacion de pipelines de simulacion a real: aunque el modelo no se ha probado en robot, el formato de observacion y accion (28 articulaciones, tres camaras, 10 Hz) es reutilizable como referencia para integrar politicas en un stack YAM con mano Sharpa Wave.
- Docencia y divulgacion en robotica de manipulacion: ilustra el flujo completo de openpi (dataset, normalizacion, fine-tune, evaluacion en bucle cerrado) con numeros concretos de exito.
- Reproduccion de infraestructura de entrenamiento: la configuracion documentada (batch 32, semilla 43, H200 unica, 6.000 pasos) permite estimar coste y planificar experimentos equivalentes.

## Benchmarks y rendimiento

| Protocolo (filas ejecutadas por consulta) | Exito | Total episodios |
|---|---|---|
| 2 filas | 12 | 50 |
| 5 filas | 29 | 50 |
| 7 filas | 31 | 50 |
| Controlador profesor (referencia) | 25 | 25 |

Protocolo: bucle cerrado en simulacion sobre 25 inicios reservados, 2 muestras por inicio (50 episodios de 329 pasos a 10 Hz), juzgado por el evaluador propio de la tarea. Criterio de exito: al menos un garbanzo transportado, la cuchara aun en la mano al final y respeto de los limites del robot. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni tiene sentido aplicarlos a un modelo de politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 12,4 GB, lo que da una cota inferior orientativa del espacio en disco necesario para los pesos.
- GPU de entrenamiento documentada: 1 NVIDIA H200 para 6.000 pasos con batch 32.
- GPU recomendadas para inferencia: no disponible. Por tamano del repositorio, es plausible que quepa en GPUs de 24 GB o mas, pero el autor no lo confirma.
- Cabe en GPU de consumo: no confirmado; no disponible.
- Opciones de despliegue: openpi (flujo nativo del checkpoint); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la politica opera a 10 Hz (100 ms por paso) y produce chunks de 10 acciones; no se publican latencias medidas por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (π0.5 fine-tune, paso 5.999) | no disponible | 10 acciones a 10 Hz, 28 articulaciones | 12/50, 29/50 y 31/50 segun protocolo | no disponible | publico en Hugging Face |
| `pi05_base` (openpi, Physical Intelligence) | no disponible | no disponible | no evaluado en esta tarea | terminos de openpi | publico |
| Controlador profesor (referencia de la tarea) | no aplica (no es una politica neuronal) | no disponible | 25/25 | no disponible | no publico |

No se dispone de datos de otros checkpoints del mismo autor ni de modelos VLA comparables evaluados con el mismo protocolo en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulacion: no se ha ejecutado en un robot real, por lo que el gap sim a real no esta caracterizado.
- Checkpoint de comparacion, no de publicacion: el propio autor indica que no es el modelo elegido para release.
- Tasa de exito limitada: 12/50 con 2 filas ejecutadas, 29/50 con 5 y 31/50 con 7, frente a 25/25 del profesor; la politica esta lejos de la referencia.
- Dominio muy estrecho: una unica tarea, una unica escena (cuchara sobre soporte en pila de bloques), un unico prompt en ingles y 300 trayectorias de un solo controlador profesor.
- Riesgo de sobreajuste a las estadisticas de normalizacion del dataset; el `norm_stats.json` debe usarse tal cual y la carpeta lleva el id del dataset que openpi busca.
- Licencia no disponible: no se puede asumir uso comercial; ademas hereda los terminos de openpi y de `pi05_base`, que deben revisarse.
- Reproducibilidad parcial: el commit de openpi usado es una version modificada que no se incluye, y el registro del job de entrenamiento no esta en el repositorio (nombra maquinas del cluster).
- Sin datos de sesgos, alucinacion linguistica ni cobertura multilingue; no aplica el analisis habitual de LLM, pero tampoco hay evaluacion de robustez ante cambios de iluminacion, oclusiones o variaciones de la escena.
- El tamaño del repositorio (12,4 GB) y la necesidad de verificar `SHA256SUMS` anaden friccion operativa antes de cualquier prueba.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-pickscoop-blockrest-p1-6k
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
- Modelo base `pi05_base` (openpi, Physical Intelligence): no disponible como enlace directo en la informacion proporcionada
- Paper o blog de π0.5: no disponible en la informacion proporcionada
- Demo o video: no disponible en la informacion proporcionada
