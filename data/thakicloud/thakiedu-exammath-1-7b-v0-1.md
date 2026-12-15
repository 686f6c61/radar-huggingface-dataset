# ThakiCloud/ThakiEdu-ExamMath-1.7B-v0.1

## Resumen

ThakiEdu-ExamMath-1.7B-v0.1 es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por ThakiCloud, disenado para generar items de examen de matematicas en coreano (opcion multiple y respuesta corta) con clave de respuestas y solucion razonada. El modelo se distribuye como adaptador, no como pesos completos, y se entrena sobre problemas sinteticos con soluciones generadas por un profesor destilado (un Qwen de 27B en bf16 sin LoRA).

El problema que aborda es la generacion automatica controlada de items de evaluacion matematica en coreano con formato estricto y claves correctas verificables. Es relevante ahora porque propone una metodologia de evaluacion pre-registrada con puertas de calidad (gates) y votacion por autoconsistencia, algo poco comun en adaptadores educativos publicados.

Se trata de una vista previa de investigacion (research preview) con un alcance muy acotado: seis plantillas de problemas, idioma coreano unicamente y evaluacion realizada por un modelo juez interno (27B), no por humanos. El checkpoint publicado corresponde a la semilla de profesor 28 (semilla de estudiante 20261128) y se apoya en votacion por autoconsistencia de 8 muestras para superar las puertas de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3-1.7B |
| Parametros totales | 1,7B (modelo base); adaptador LoRA de tamano no disponible en detalle |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos son safetensors del adaptador LoRA) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT, repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA montado sobre Qwen/Qwen3-1.7B (revision 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e, Apache-2.0). El adaptador se entreno con datos generados por un profesor destilado: un Qwen3.8-27B Base en bf16, sin LoRA, con `enable_thinking=False`, temperatura 0,7 y top-p 0,95. Los problemas de entrenamiento son sinteticos y las soluciones fueron escritas por ese profesor.

La innovacion metodologica destacable es el protocolo de evaluacion pre-registrado (`prereg-exam-d0-teacher-1211`): se entrenaron tres estudiantes con tres semillas de profesor distintas (28, 29 y 30) y se verifico que los tres superan las siete puertas de calidad sobre un conjunto de evaluacion nuevo (E2: 480 items, 240 de opcion multiple y 240 de respuesta corta, con 6 plantillas de problema y sin solapamiento con entrenamiento). El checkpoint publicado es el de la semilla 28. Se verifico ausencia de fuga entre entrenamiento y E2 (0 coincidencias por 8-gramas y coincidencia exacta sobre 12.708 textos).

Un dato critico: la generacion greedy de una sola muestra no supera las puertas (mcq_key_correct 0,875 y short_key_correct 0,8583, ambas por debajo de 0,90). El aprobado requiere votacion por autoconsistencia con 8 muestras (temperatura 0,7, top-p 0,95, voto mayoritario sobre el valor final, abstencion en caso de empate o menos de 4 votos validos), con un promedio de unas 2441 tokens generados por item.

## Capacidades

- Generacion de items de examen de matematicas en coreano: opcion multiple y respuesta corta.
- Produccion de clave de respuestas y solucion razonada paso a paso para cada item.
- Generacion restringida a un conjunto fijo de seis plantillas de problema.
- Votacion por autoconsistencia (self-consistency) con 8 muestras y abstencion en empates.
- Modos de inferencia `full_vote` (8 muestras simultaneas) y `adaptive_vote` (parada temprana si las 3 primeras muestras son validas y unanimes).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- Capacidad multilingue limitada al coreano; no se reporta soporte de otros idiomas.

## Casos de uso

- Generacion de bancos de preguntas de matematicas para examenes coreanos: el adaptador produce items de opcion multiple y respuesta corta con clave y solucion, listos para revision docente, siempre que se use el procedimiento de votacion de 8 muestras.
- Evaluacion automatizada de calidad de items: al estar acotado a seis plantillas, permite validar formato y coherencia de clave de forma sistematica antes de publicar un banco de preguntas.
- Generacion masiva por lotes con `adaptive_vote`: en escenarios de produccion en lote (vLLM offline batching) reduce un 40,6% el numero de generaciones y un 39,7% los tokens generados con una perdida de precision de 0,13 pp, adecuado para construir bancos grandes con coste controlado.
- Investigacion en destilacion de profesores a estudiantes: el modelo sirve como caso reproducible de destilacion con evaluacion pre-registrada y verificacion de fuga, util para estudiar tecnicas de entrenamiento con datos sinteticos.
- Prototipado de sistemas de evaluacion educativa en coreano: integrable via transformers + peft con el ejemplo `examples/vote_example.py`, para validar pipelines de generacion de items antes de escalar a modelos mayores.
- Generacion de items con abstenccion controlada: la tasa de abstencion del 0,0146 bajo votacion permite descartar automaticamente items dudosos en lugar de emitir respuestas potencialmente incorrectas.
- Comparacion de modos de inferencia: el par de scripts `full_vote` y `adaptive_vote` permite medir el compromiso entre latencia por peticion (aumenta a 1,38x con adaptive) y eficiencia en lote.

## Benchmarks y rendimiento

Resultados sobre E2 (480 items: 240 opcion multiple + 240 respuesta corta, 6 plantillas) con el brazo `F_full` = adaptador + autoconsistencia (M=8, temperatura 0,7, top-p 0,95, voto mayoritario, abstencion en empate). Juez: Qwen3.8-27B interno a temperatura 0.

| Puerta (E2, 480 items) | Umbral | seed 28 (publicado) | seed 29 | seed 30 |
|---|---|---|---|---|
| mcq_fmt | >= 0,95 | 0,9958 | 0,9792 | 0,9792 |
| short_fmt | >= 0,95 | 0,975 | 0,9792 | 0,9792 |
| mcq_distinct | >= 0,95 | 0,9958 | 0,975 | 0,9792 |
| mcq_key_correct | >= 0,90 | 0,9875 | 0,9625 | 0,975 |
| short_key_correct | >= 0,90 | 0,9542 | 0,9708 | 0,9583 |
| mcq_marm_agree | >= 0,90 | 0,9875 | 0,9625 | 0,975 |
| short_marm_agree | >= 0,90 | 0,9542 | 0,9708 | 0,9583 |

Datos adicionales:

- Generacion greedy de una sola muestra (seed 28, E2): mcq_key_correct 0,875 y short_key_correct 0,8583, ambas por debajo del umbral de 0,90.
- Tasa de abstencion bajo votacion: 0,0146.
- Evaluacion `adaptive_vote` frente a `full_vote` (`prereg-exam-adaptive-1212`, 1.008 items nuevos, 3 semillas de decodificacion, vLLM en una GPU): perdida de precision 0,13 pp (IC 95%: 0,03-0,26 pp), -40,6% generaciones, -39,7% tokens generados, tiempo de pared en lote 0,49-0,58x, latencia media por peticion 1,38x (0,75 s a 1,03 s).
- Modelo base sin adaptador + votacion: no se pudo leer ningun valor de las lineas de calculo en las 8.064 muestras del base, por lo que abstuvo el 100% (resultado estructural, no medida de calidad). Analisis exploratorio post-hoc fuera de pre-registro: con voto mayoritario sobre el valor de la respuesta, correccion de clave del base 0,175 en opcion multiple (muestra unica 0,162, formato 0,906) y 0,079 en respuesta corta (muestra unica 0,128, abstencion 0,488, formato 0,494).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la documentacion; el modelo base tiene 1,7B parametros y el adaptador LoRA ocupa 0,1 GB en el repo.
- GPU recomendadas: no disponible de forma explicita; la evaluacion de `adaptive_vote` se realizo con vLLM en una sola GPU (modelo concreto no indicado).
- Cabe en GPU de consumo: previsiblemente si, al tratarse de un modelo de 1,7B con adaptador LoRA, aunque no se documentan GPUs concretas.
- Opciones de despliegue: transformers + peft (ejemplos `examples/vote_example.py` y `examples/adaptive_vote_example.py`); vLLM offline batching para el modo `adaptive_vote`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia media por peticion 0,75 s en `full_vote` y 1,03 s en `adaptive_vote` (48 items); tiempo de pared en lote 0,49-0,58x para `adaptive_vote` frente a `full_vote` en vLLM offline batching.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El unico punto de referencia documentado es el propio modelo base Qwen/Qwen3-1.7B sin adaptador, cuyos resultados con votacion se describen en la seccion de benchmarks (abstencion del 100% en el protocolo original y correccion de clave de 0,175 en opcion multiple en el analisis exploratorio).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ThakiEdu-ExamMath-1.7B-v0.1 | 1,7B (base) + LoRA | no disponible | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Vista previa de investigacion: todos los numeros provienen de conjuntos de evaluacion sinteticos internos juzgados por un modelo de 27B interno, no por humanos.
- El aprobado de las puertas aplica al adaptador junto con votacion por autoconsistencia (8 muestras, voto mayoritario, abstencion en empate), no a generacion greedy de una sola muestra, que no supera los umbrales.
- No se ha medido la generalizacion a nuevas estructuras de frase, a las plantillas de numeros consecutivos y de razon, ni a la redaccion de examenes reales.
- Alcance acotado a seis plantillas de problema fijas y al idioma coreano.
- El margen de no inferioridad de 0,005 (0,5 pp) para `adaptive_vote` es un valor exploratorio de E2 y no se valido de forma independiente.
- En `adaptive_vote` la latencia por peticion individual aumenta (1,38x); los ahorros son en lote y en coste de tokens.
- El modelo base sin adaptador no produce el formato esperado (abstencion del 100% en el protocolo original), lo que indica dependencia fuerte del formato aprendido por el adaptador.
- Riesgo de alucinacion en la clave de respuestas: aunque la tasa de acierto es alta bajo votacion, no es del 100% (short_key_correct 0,9542 en la semilla publicada).
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen/Qwen3-1.7B tambien es Apache-2.0; conviene verificar obligaciones de atribucion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/ThakiEdu-ExamMath-1.7B-v0.1
- Tarjeta en coreano: https://huggingface.co/ThakiCloud/ThakiEdu-ExamMath-1.7B-v0.1/blob/main/MODEL_CARD.ko.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Ejemplo de votacion: examples/vote_example.py (en el repositorio del modelo)
- Ejemplo de voto adaptativo: examples/adaptive_vote_example.py (en el repositorio del modelo)
- Datos de benchmark: benchmarks/exam_adaptive_vote.json (en el repositorio del modelo)
