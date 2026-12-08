# sunnypilot/worldmodel-4B-4step

## Resumen

sunnypilot/worldmodel-4B-4step es un modelo de mundo (world model) para conduccion autonoma derivado de commaai/worldmodel-4B mediante destilacion de un proceso de muestreo de 15 pasos a solo 4 pasos. Lo desarrolla sunnypilot, el fork comunitario del sistema de asistencia a la conduccion openpilot de comma.ai, y se publica con licencia MIT. El modelo base pertenece a comma.ai y se ha afinado sobre el dataset commaai/comma5k, un conjunto de datos de conduccion real.

El modelo resuelve el problema de la generacion eficiente de predicciones de escenas de conduccion: al reducir el numero de pasos de inferencia de 15 a 4, disminuye la latencia computacional, algo critico en un sistema que opera en tiempo real embarcado en vehiculos. Con 3.667.299.772 parametros (aproximadamente 3,7 mil millones) y un repositorio de 7,4 GB en formato safetensors, es un modelo de tamano medio orientado a despliegue en hardware de automocion.

La relevancia actual radica en la tendencia hacia modelos de mundo generativos para planificacion y simulacion en conduccion autonoma, donde la eficiencia de muestreo (destilacion de pasos) permite acercar estos modelos a requisitos de tiempo real. No se dispone de informacion sobre la longitud de contexto ni sobre los idiomas soportados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de mundo derivado de commaai/worldmodel-4B) |
| Parametros totales | 3.667.299.772 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se detalla en la informacion disponible la arquitectura interna del modelo base commaai/worldmodel-4B (si es un transformer de difusion, un modelo generativo de video o una arquitectura hibrida). Lo que si se especifica es el proceso de destilacion: el modelo original emplea un muestreo de 15 pasos y esta variante lo reduce a 4 pasos, una tecnica tipica de destilacion de trayectorias de difusion o de destilacion de pasos de muestreo que busca mantener la calidad de generacion con una fraccion del coste computacional.

El entrenamiento parte del modelo base commaai/worldmodel-4B y utiliza el dataset commaai/comma5k, compuesto por datos de conduccion real. La model card incluye imagenes y videos de ejemplo (logged_path, drift_1m, lane_change_3.5m, lane_change_5m) que ilustran la generacion de trayectorias y maniobras como cambios de carril y deriva, lo que sugiere que el modelo predice escenas y trayectorias de conduccion. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de escenas y trayectorias de conduccion: la model card muestra ejemplos de path registrado, deriva y cambios de carril, lo que indica capacidad de predecir la evolucion de la escena y la trayectoria del vehiculo.
- Generacion de video o secuencias visuales de escenas de conduccion, segun los videos de ejemplo incluidos en el repositorio.
- Inferencia eficiente con 4 pasos de muestreo, frente a los 15 del modelo base, lo que reduce la latencia.
- Modelado de maniobras: los ejemplos de cambio de carril a 3,5 m y 5 m sugieren capacidad de representar maniobras con distintos margenes.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matematicas ni vision general; el modelo esta especializado en el dominio de conduccion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Simulacion de escenas de conduccion para validacion de planificadores: el modelo puede generar la evolucion de una escena a partir de un estado inicial, permitiendo probar planificadores de trayectoria en escenarios sinteticos sin necesidad de conducir en el mundo real.
- Prediccion de trayectorias en sistemas ADAS: integrado en un pipeline de asistencia a la conduccion, el modelo puede predecir la trayectoria del vehiculo y compararla con la planificada, aprovechando sus 4 pasos de muestreo para operar con baja latencia.
- Generacion de datos sinteticos para entrenamiento: las escenas generadas pueden aumentar datasets de conduccion real (como comma5k) con maniobras poco frecuentes, como cambios de carril con distintos margenes.
- Evaluacion de maniobras de cambio de carril: los ejemplos de lane_change_3.5m y lane_change_5m permiten estudiar como se comporta el modelo en maniobras con distintos margenes laterales, util para analisis de seguridad.
- Investigacion en modelos de mundo para automocion: al ser un fork destilado de un modelo de comma.ai con licencia MIT, sirve como base para experimentar con destilacion de pasos y eficiencia de muestreo en modelos de mundo.
- Prototipado en hardware embarcado: la reduccion a 4 pasos y el tamano de 3,7 mil millones de parametros facilitan el despliegue en plataformas con recursos limitados, comparado con el modelo de 15 pasos.
- Analisis de deriva (drift): el ejemplo drift_1m permite estudiar la prediccion de desviaciones de trayectoria, relevante para sistemas de mantenimiento de carril.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3.667.299.772 parametros, en precision completa (fp32) se requieren aproximadamente 14,7 GB; en fp16/bf16, unos 7,3 GB; en cuantizacion de 8 bits, unos 3,7 GB; en 4 bits, unos 1,8 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, una GPU con 16 GB o mas (RTX 4080/4090, A100, H100) permite inferencia en fp16 sin cuantizar.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB de VRAM en fp16, o en 4-6 GB con cuantizacion de 4-8 bits (estimacion).
- Opciones de despliegue: no se especifican en la model card; al publicarse en safetensors, es compatible con frameworks de inferencia estandar, aunque no se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; la reduccion de 15 a 4 pasos de muestreo implica una mejora de velocidad de aproximadamente 3,75 veces en el numero de pasos, aunque no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pasos de muestreo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sunnypilot/worldmodel-4B-4step | 3.667.299.772 | no disponible | 4 | MIT | Hugging Face |
| commaai/worldmodel-4B (base) | no disponible (nombre sugiere 4B) | no disponible | 15 | no disponible en la informacion | Hugging Face |

No se dispone de informacion sobre otros modelos de mundo comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en conduccion: no es un modelo de lenguaje general; no se documentan capacidades de texto, codigo, matematicas ni conversacion.
- Riesgo de alucinacion en la generacion de escenas: como modelo generativo, puede producir trayectorias o escenas fisicamente implausibles, lo que exige validacion antes de cualquier uso en seguridad critica.
- La destilacion de 15 a 4 pasos puede degradar la calidad respecto al modelo base; no se publican metricas que cuantifiquen esa perdida.
- No se documentan sesgos conocidos, pero al entrenarse sobre comma5k, hereda las caracteristicas y posibles sesgos de ese dataset (condiciones de conduccion, geografia y estilo de conduccion de comma.ai).
- No se especifican limitaciones de contexto ni de idioma.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el usuario asume la responsabilidad del uso; no se ofrece garantia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion externa.
- No se confirma soporte de herramientas de despliegue habituales (vLLM, llama.cpp, Ollama) ni cuantizaciones publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sunnypilot/worldmodel-4B-4step
- Modelo base: https://huggingface.co/commaai/worldmodel-4B
- Dataset: https://huggingface.co/datasets/commaai/comma5k
- Proyecto sunnypilot: no disponible en la informacion proporcionada.
- Videos de ejemplo: https://huggingface.co/sunnypilot/worldmodel-4B-4step/resolve/main/assets/videos/0.mp4 (y 1.mp4, 2.mp4, 3.mp4)
