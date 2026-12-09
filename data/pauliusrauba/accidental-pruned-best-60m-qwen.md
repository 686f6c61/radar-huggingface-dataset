# pauliusrauba/accidental-pruned-best-60m-qwen

## Resumen

Accidental-60M es un modelo de lenguaje de tipo chat derivado de Qwen3-0.6B mediante un proceso de destilación y compartición de pesos que reduce el checkpoint almacenado de aproximadamente 596 millones a 58,2 millones de parámetros, manteniendo la ejecución de las 28 pasadas del transformer original. Lo desarrolla el investigador independiente pauliusrauba y se publica bajo licencia Apache 2.0. El modelo nace de forma accidental durante experimentos de destilación y de conversión de transformers estándar en transformers con bucles (looped transformers), y su objetivo es ofrecer un modelo conversacional con capacidad de tool calling en el rango sub-100M de parámetros.

El interés principal reside en su relación entre tamaño almacenado y rendimiento en tareas de formato chat: según la model card, obtiene un 40,4 % de media en cinco tareas de chat y un 67,8 % en tool calling de un solo turno, los mejores resultados entre los 13 modelos públicos sub-100M comparados. No obstante, estas cifras proceden de una evaluación propia con subconjuntos reconstruidos y no de benchmarks completos, por lo que deben interpretarse con cautela.

Arquitectónicamente es un transformer denso con 28 pasadas sobre tres bancos de pesos compartidos (inicializados desde las capas 5, 15 y 24 del profesor Qwen3-0.6B), con un vocabulario reducido de 32K tokens y soporte de plantilla de chat Qwen3 con bloque de razonamiento (etiquetas think). Está pensado para entornos con recursos muy limitados y para experimentación con arquitecturas eficientes, no como sustituto de modelos de mayor escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con bucles: 28 pasadas sobre 3 bancos de pesos compartidos (10, 9 y 9 pasadas), inicializados desde las capas 5, 15 y 24 de Qwen3-0.6B |
| Parametros totales | 58.233.868 almacenados (el cargador por defecto expande los pesos por pasada en memoria, unos 0,9 GB en BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; la model card solo menciona BF16 en GPU y float32 en CPU) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con codigo personalizado (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo conserva la forma de Qwen3-0.6B pero reorganiza sus pesos en tres bancos (temprano, medio y tardio) que se reutilizan a lo largo de 28 pasadas. Para cada uno de los siete tipos de matriz, cada pasada construye sus propios pesos mediante una combinacion lineal aprendida de los tres bancos; ademas, cada pasada dispone de sus propias normas, ganancias de cabezas de atencion y ganancias de neuronas MLP. El resultado es un modelo que ejecuta las 28 pasadas completas pero cuyo checkpoint almacenado es mucho menor: la reduccion de 596M a 451M multiplicaciones de pesos por token se debe principalmente al vocabulario reducido de 32K tokens, mientras que la comparticion reduce sobre todo el tamano del checkpoint.

El entrenamiento se basa en destilacion desde el profesor Qwen3-0.6B, con datos de tool calling y function calling publicos, y utiliza la plantilla de chat de Qwen3 con bloque de razonamiento (etiquetas think). La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni confirma el uso de RLHF o DPO. Como innovacion tecnica destacable, el modelo demuestra que es posible convertir un transformer estandar en un transformer con bucles y pesos parcialmente compartidos sin colapsar el rendimiento en tareas de formato chat, aunque con perdida notable en conocimiento factual y matematicas.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat Qwen3.
- Razonamiento con bloque de pensamiento previo a la respuesta (etiquetas think).
- Tool calling y function calling de un solo turno: el modelo puede emitir una llamada a herramienta con argumentos estructurados.
- Formato de instrucciones: sigue instrucciones basicas con un 47,7 % en IFEval segun la evaluacion del autor.
- Conocimiento factual limitado y matematicas basicas (35,4 % en MMLU-Redux y 28,4 % en MATH-500 en la evaluacion propia).
- Capacidad de codigo practicamente nula en la evaluacion reportada (0,0 % en LiveCodeBench).
- Multilingue: solo ingles declarado; no se reporta soporte de otros idiomas.
- No soporta vision, audio ni uso del resultado de una herramienta en turnos posteriores (no entrenado ni evaluado para ello).

## Casos de uso

- Prototipado de agentes con tool calling en entornos con recursos minimos: el modelo puede generar llamadas a funciones en formato JSON siguiendo la plantilla de Qwen3, lo que permite construir demos de asistentes que consultan APIs sencillas (clima, busquedas, calculos) en una maquina sin GPU dedicada.
- Educacion e investigacion sobre arquitecturas eficientes: sirve como banco de pruebas para estudiar transformers con bucles, comparticion de pesos y destilacion, ya que su codigo personalizado expone la expansion de pesos por pasada y permite experimentar con variantes.
- Asistente conversacional ligero en ingles para tareas acotadas: con 58M parametros almacenados y unos 0,9 GB en BF16, puede desplegarse en CPU para chatbots de proposito general con respuestas de baja latencia en escenarios de bajo riesgo.
- Clasificacion y extraccion de informacion con formato chat: aunque su conocimiento factual es limitado, el modelo puede usarse para tareas de etiquetado o extraccion guiada por instrucciones cuando se proporciona el contexto en el prompt.
- Evaluacion comparativa de modelos pequenos: util como linea base en estudios de eficiencia (parametros almacenados frente a rendimiento) gracias a sus cifras publicadas en cinco tareas y en BFCL v3 de un solo turno.
- Generacion de llamadas a herramientas en pipelines de automatizacion simples: integrable en scripts que necesiten decidir que funcion invocar y con que argumentos, siempre que no se requiera encadenar el resultado en turnos posteriores.
- Despliegue en dispositivos de borde o entornos sin GPU: al ejecutarse en CPU con `transformers` (probado con las versiones 4.51 y 5.23), es adecuado para demos locales y entornos de desarrollo con memoria limitada.

## Benchmarks y rendimiento

Resultados de la evaluacion del autor (una muestra por caso, porcentaje de acierto, 2.708 casos, subconjuntos reconstruidos; la columna LiveCodeBench es especifica de esta ejecucion y no una puntuacion completa del benchmark):

| Modelo | Parametros almacenados | MMLU-Redux | MATH-500 | LiveCodeBench | BFCL v3 (1 turno) | IFEval | Media 5 tareas |
|---|---|---|---|---|---|---|---|
| Qwen3-0.6B (profesor) | 596M | 57,1 | 65,8 | 9,6 | 77,2 | 60,1 | 60,1 |
| **Este modelo** | **58,2M** | **35,4** | 28,4 | 0,0 | **67,8** | 47,7 | **40,4** |
| Falcon-H1-Tiny-90M-Instruct | 91,1M | 28,5 | 12,6 | 0,0 | 17,2 | **61,7** | 28,4 |
| Falcon-H1-Tiny-Tool-Calling-90M | 91,1M | 25,1 | 6,2 | 0,0 | 41,6 | 25,1 | 23,1 |
| Falcon-H1-Tiny-R-90M | 91,1M | 17,3 | **34,0** | 0,0 | 19,8 | 3,9 | 17,1 |
| Flan-T5-Small | 77,0M | 29,6 | 0,8 | 0,0 | 20,0 | 10,9 | 17,0 |

Advertencias del autor sobre estas cifras: el modelo se entreno con los formatos de prompt de estos benchmarks, mientras que los modelos publicos usaron sus propias plantillas y decodificacion por defecto; los Falcon decodifican de forma codiciosa y su modelo de razonamiento alcanzo el limite de tokens en el 67 % de los casos, por lo que sus filas pueden estar infravaloradas. La puntuacion de herramientas del checkpoint anterior al ultimo cambio de datos era 62,4, y la seleccion de datos se hizo tras observar totales por categoria. Dos semillas de muestreo difieren en 1,8 puntos en la media de cinco tareas (40,4 y 38,6). En texto plano (sin plantilla de chat): eleccion multiple por verosimilitud 35,0 (azar 32,8), BLiMP 54,6 (azar 50) y LAMBADA 1,6, frente a 47,9, 80,0 y 36,4 de modelos publicos de este tamano. En 200 casos de herramientas (BFCL simple y multiple) el codigo del repositorio obtuvo 152 en CPU, frente a 149 y 148 de las ejecuciones en GPU del codigo original.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa unos 0,1 GB, pero el cargador por defecto expande los pesos por pasada en memoria hasta unos 0,9 GB en BF16; en float32 en CPU el consumo es mayor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para BF16; funciona tambien en CPU sin GPU dedicada.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (probado en las versiones 4.51 y 5.23); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y el codigo personalizado y la expansion de pesos en memoria probablemente complican esos despliegues.
- Latencia y throughput: no disponibles en la informacion proporcionada; el modelo ejecuta 28 pasadas por token, lo que aumenta el coste de computo respecto a un transformer de 0,6B de una sola pasada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 5 tareas | BFCL v3 (1 turno) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Accidental-60M | 58,2M almacenados | No disponible | 40,4 | 67,8 | Apache 2.0 | Hugging Face |
| Falcon-H1-Tiny-90M-Instruct | 91,1M | No disponible | 28,4 | 17,2 | No disponible en la informacion | Hugging Face |
| Falcon-H1-Tiny-Tool-Calling-90M | 91,1M | No disponible | 23,1 | 41,6 | No disponible en la informacion | Hugging Face |
| Flan-T5-Small | 77,0M | No disponible | 17,0 | 20,0 | No disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos incluidos en la evaluacion del autor; no se dispone de datos de otros modelos sub-100M comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Conocimiento factual y matematicas muy degradados respecto al profesor: 35,4 frente a 57,1 en MMLU-Redux y 28,4 frente a 65,8 en MATH-500.
- Rendimiento nulo en generacion de codigo en la evaluacion reportada (0,0 en LiveCodeBench).
- Tool calling solo de un solo turno: no fue entrenado ni probado para usar el resultado de una herramienta en un turno posterior.
- Solo soporta ingles; no se declara ni evalua soporte multilingue.
- Riesgo elevado de alucinacion en conocimiento factual, coherente con su tamano y con la perdida frente al profesor.
- Las cifras de benchmarks proceden de subconjuntos reconstruidos por el autor, con posible contaminacion de formato: el modelo se entreno con los formatos de prompt de los benchmarks y la seleccion de datos se hizo tras observar totales por categoria.
- Variabilidad entre semillas de muestreo de 1,8 puntos en la media de cinco tareas.
- Requiere `trust_remote_code=True` y codigo personalizado, lo que anade superficie de riesgo y complica la integracion con herramientas estandar de despliegue.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-0.6B tiene sus propias condiciones que conviene revisar.
- No se documenta la longitud de contexto soportada, lo que impide planificar cargas con prompts largos.

## Enlaces

- Hugging Face: https://huggingface.co/pauliusrauba/accidental-pruned-best-60m-qwen
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
