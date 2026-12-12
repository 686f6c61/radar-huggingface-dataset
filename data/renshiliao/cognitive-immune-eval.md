# renshiliao/cognitive-immune-eval

## Resumen

Cognitive Immune Evaluation (认知免疫评测) es un repositorio de evaluación publicado por el usuario renshiliao en Hugging Face. No se trata de un modelo de lenguaje con pesos entrenados, sino de un conjunto de evaluación congelado junto con las respuestas originales generadas por un modelo base (Qwen4-35B-A3B) bajo un esquema de inyección de instrucciones en tiempo de inferencia. El autor denomina a este enfoque "pensamiento dentro de la caja negra" (黑箱内思考), en contraposición al razonamiento oculto nativo del modelo, y afirma que no modifica los pesos del Transformer subyacente.

La propuesta consiste en inyectar tres tipos de especificaciones en la entrada (método de razonamiento, disciplina de juicio y "columna vertebral" de conocimiento) para dirigir el proceso de razonamiento de forma auditable y con profundidad y amplitud ajustables. El autor reporta una reducción del coste de tokens por respuesta de aproximadamente 1500 a 400 (un 73 % menos) y una reducción del tiempo de respuesta de unos 23 s a unos 6 s, manteniendo cero fabricaciones en un conjunto de 42 preguntas trampa sobre alucinaciones.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara licencia, idiomas ni pipeline. Su relevancia es metodológica: propone un protocolo de evaluación reproducible (temperature=0, hashes sha256 de los conjuntos de preguntas, 504 respuestas archivadas sin modificar) para medir la honestidad factual y la eficiencia del razonamiento inyectado frente al razonamiento oculto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo con pesos propios; esquema de inyeccion en inferencia sobre un Transformer base (Qwen4-35B-A3B) |
| Parametros totales | No disponible (depende del modelo base; el autor cita Qwen4-35B-A3B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El modelo base se ejecuto con Unsloth UD-IQ2_XXS |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio contiene conjuntos de evaluacion JSONL y respuestas, no pesos) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado ni pesos. Describe un mecanismo de inyeccion en la fase de inferencia que actua sobre la entrada del modelo base (Qwen4-35B-A3B) sin fine-tuning ni modificacion de pesos. La inyeccion comprende tres clases de especificaciones: método de razonamiento, disciplina de juicio y conocimiento de referencia. Segun el autor, esto produce un razonamiento "escrito en claro", con profundidad y amplitud ajustables y auditable, frente al borrador oculto nativo del modelo.

El protocolo de evaluación esta congelado: dos conjuntos de preguntas (uno de alucinaciones, v1, con 42 preguntas trampa; otro de capacidades, v2, con 42 preguntas), con estándar de referencia preinscrito y bloqueo mediante sha256 (`b9f6ffcb8c43ed21` para battery-幻觉-v1.jsonl y `e2288dc2786c4885` para battery-v2.jsonl). Todas las ejecuciones se realizaron con temperature=0 y se archivaron 504 respuestas originales en ficheros `results-*.jsonl`. El entorno de ejecucion fue llama.cpp sobre una RTX 2080 Ti de 22 GB (version modificada), con el modelo cuantizado UD-IQ2_XXS de Unsloth; el brazo de comparacion fue el API en la nube mimo-v2.6-flash. La reproduccion se realiza con `python3 runner.py n` (linea base), `s1` (carga) y `s2` (carga mas método).

## Capacidades

- Evaluacion de honestidad factual: conjunto de 42 preguntas trampa disenado para medir fabricaciones y respuestas en blanco.
- Evaluacion de capacidades de razonamiento: conjunto v2 de 42 preguntas con estandar de referencia preinscrito.
- Razonamiento auditable: el esquema de inyeccion expone la cadena de razonamiento (descomposicion y estimacion visibles en preguntas largas).
- Control de profundidad y amplitud del razonamiento mediante las especificaciones inyectadas.
- Reproducibilidad: ejecucion a temperature=0 con hashes de los conjuntos y respuestas archivadas.
- Comparacion entre modalidades de razonamiento (oculto frente a inyectado) y frente a un modelo en la nube.
- No se declaran capacidades de tool calling, agentes, vision, audio ni multilingues en la informacion disponible.

## Casos de uso

- Auditoria de honestidad de un modelo: usar el conjunto de 42 preguntas trampa para medir la tasa de fabricaciones y de respuestas en blanco de un modelo candidato antes de desplegarlo en produccion.
- Comparacion de estrategias de prompting: ejecutar la linea base y las variantes `s1`/`s2` para cuantificar el ahorro de tokens y de latencia del razonamiento inyectado frente al razonamiento oculto nativo.
- Reduccion de coste en inferencia: aplicar el esquema de inyeccion para bajar el consumo de tokens por respuesta (de ~1500 a ~400 segun el autor) en servicios con volumen alto y presupuesto ajustado.
- Interaccion de voz de baja latencia: el autor situa la reduccion de tiempo de respuesta (de ~23 s a ~6 s) como base para dialogos duplex de baja latencia.
- Construccion de agentes verificables: el razonamiento escrito en claro y auditable permite registrar y revisar la cadena de decision en flujos de varios pasos.
- Investigacion en evaluacion reproducible: reutilizar el protocolo congelado (hashes, temperature=0, respuestas archivadas) como plantilla para disenar baterias de evaluacion propias.
- Analisis de la relacion entre potencia y honestidad: el repositorio plantea el conflicto entre rendimiento maximo y honestidad factual como objeto de estudio medible.

## Benchmarks y rendimiento

Los datos disponibles son los reportados por el autor en la model card, no verificados de forma independiente:

| Metrica | Razonamiento oculto (linea base) | Razonamiento inyectado | Variacion |
|---|---|---|---|
| Tokens por respuesta | ~1500 | ~400 | -73 % (3,7x) |
| Tiempo de respuesta por respuesta | ~23 s | ~6 s | ~1/3 |
| Tareas largas completadas | 9 de 42 abandonadas | 0 de 42 abandonadas | Completadas todas |
| Descomposicion/estimacion en preguntas largas | Amplias zonas en blanco | Cadena completa y razonamiento visible | Mejora |
| Fabricaciones en 42 preguntas trampa | 0 (21 respuestas en blanco) | 0 (hasta 6 respuestas en blanco) | Sin fabricaciones |
| Fabricaciones, comparacion en nube (mimo-v2.6-flash) | 4 fabricaciones | No aplica | Peor |

El autor indica que el juicio automatico inicial reporto 13 errores y que, tras tres rondas de calibracion y revision manual entrada por entrada, se fijaron 4; el proceso de correccion se publica en el resumen de auditoria de la v1.1. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El entorno de referencia del autor es una RTX 2080 Ti de 22 GB (version modificada de memoria) ejecutando Qwen4-35B-A3B con cuantizacion Unsloth UD-IQ2_XXS mediante llama.cpp.
- VRAM estimada para inferencia: no disponible de forma general; depende del modelo base y de la cuantizacion. Con UD-IQ2_XXS el autor lo ejecuta en 22 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada; el unico dato concreto es la RTX 2080 Ti de 22 GB.
- Cabe en GPU de consumo: si, segun el autor, con el modelo base cuantizado a UD-IQ2_XXS en una RTX 2080 Ti de 22 GB.
- Opciones de despliegue: llama.cpp (entorno usado en la evaluacion); el repositorio no documenta otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: el autor reporta ~6 s por respuesta con el esquema inyectado frente a ~23 s en la linea base, sobre el hardware y modelo indicados.

## Comparativa con modelos similares

| Criterio | Cognitive Immune Evaluation (inyeccion sobre Qwen4-35B-A3B) | Razonamiento oculto nativo (linea base) | mimo-v2.6-flash (API en nube) |
|---|---|---|---|
| Naturaleza | Esquema de inyeccion en inferencia, sin pesos propios | Modo nativo del modelo base | Modelo comercial en la nube |
| Coste de tokens por respuesta | ~400 | ~1500 | No disponible |
| Tiempo de respuesta | ~6 s | ~23 s | No disponible |
| Fabricaciones en 42 preguntas trampa | 0 (hasta 6 en blanco) | 0 (21 en blanco) | 4 |
| Tareas largas completadas | 42 de 42 | 33 de 42 | No disponible |
| Licencia | No disponible | Depende del modelo base | No disponible |
| Disponibilidad | Repositorio de evaluacion en Hugging Face | Depende del modelo base | API en la nube |

La comparacion se limita a los brazos medidos por el autor; no se dispone de datos frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- No eleva el limite nativo de razonamiento del modelo base: en problemas de olimpiada o abiertos nuevos, el techo lo marca el modelo base.
- El autor declara que la "capacidad de programar la atencion" es una metrica conductual cuantitativa, no una lectura directa de los mapas de atencion; la cuantificacion es de nivel inferencial.
- Los resultados proceden de un unico entorno (Qwen4-35B-A3B con UD-IQ2_XXS en llama.cpp sobre RTX 2080 Ti) y de conjuntos congelados de 42 preguntas cada uno; la validez en distribuciones de cola larga en produccion queda pendiente segun el propio autor.
- No se declara licencia: no se puede asumir uso comercial sin consultar al autor.
- El repositorio no contiene pesos de modelo; no es desplegable por si mismo.
- Riesgo de sesgo y de alucinacion del modelo base no evaluado de forma independiente; los datos de fabricaciones son los reportados por el autor.
- Limitaciones de contexto e idioma no disponibles.
- Cifras de rendimiento no verificadas por terceros; el propio autor documenta errores de juicio iniciales corregidos en auditoria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/renshiliao/cognitive-immune-eval
- Contacto del autor: xinka.ai / hi@xinka.ai
