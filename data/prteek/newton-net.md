# prteek/newton-net

## Resumen

Newton net es un proyecto de modelo neuro-simbólico desarrollado por el usuario prteek que combina un modelo de lenguaje de pequeno tamano con un planificador newtoniano fijo y diferenciable (las ecuaciones del movimiento y F = m·a) dentro de un mismo grafo de computacion. Su objetivo es responder preguntas cortas de conduccion, del estilo "circulando a 70 mph bajo la lluvia, que distancia necesito para detenerme", con matematicas exactas y una traza de cada paso del calculo, rechazando de forma explicita cualquier consulta que no pueda resolver.

La propuesta se presenta como una alternativa al tool calling de los LLM: en lugar de delegar el calculo fisico a una herramienta externa, la fisica se ejecuta dentro del forward pass del modelo, de modo que el lector aprende a interpretar las preguntas a partir de si la fisica acierta la respuesta. El repositorio esta estructurado en cuatro etapas (extractor, reader/router, assembler y planner) implementadas como scripts de Python.

El estado del proyecto es de trabajo en curso y sin pesos entrenados: la model card indica explicitamente que no hay pesos disponibles y que el reader se sustituye por reglas de palabras clave hasta que se entrene el TinyLLM. La licencia es CC BY 4.0 y el unico idioma declarado es el ingles. No se dispone de informacion sobre arquitectura del modelo de lenguaje, numero de parametros ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neuro-simbolica: TinyLLM (no detallado) + planificador newtoniano diferenciable sobre tensores de torch |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | no disponible (sin pesos entrenados; el repositorio contiene codigo Python) |

## Arquitectura y entrenamiento

El sistema se organiza en cuatro etapas encadenadas. La primera, `extract.py`, es un extractor que identifica cada numero y su unidad mediante expresiones regulares sobre una tabla de unidades, los convierte a dimension y valor en unidades del SI y sustituye los valores del texto por marcadores. La segunda, `reader.py`, cumple las funciones de reader y router: determina que se pregunta y como encajan los valores entre si; en la version actual se implementa con reglas de palabras clave en lugar del TinyLLM. La tercera, `assembler.py`, combina los valores extraidos con las elecciones del reader para producir un valor por magnitud. La cuarta, `planner.py`, encadena las ecuaciones del movimiento hasta la magnitud objetivo y es diferenciable sobre tensores de torch.

El entrenamiento previsto se apoyaria en el dataset `prteek/newton-net-questions`, pero no se han publicado detalles sobre numero de tokens, composicion del dataset, uso de RLHF/DPO ni innovaciones de decodificacion. La innovacion tecnica declarada es la integracion de la fisica en el propio forward pass como sustituto del tool calling, con trazabilidad de cada paso del calculo.

## Capacidades

- Resolucion de preguntas cortas de fisica newtoniana aplicada a conduccion, con matematicas exactas y traza de los pasos intermedios.
- Extraccion de numeros y unidades con conversion al SI mediante reglas y tabla de unidades.
- Encadenamiento de ecuaciones del movimiento hasta la magnitud solicitada.
- Rechazo explicito de consultas que no puede responder.
- Diferenciabilidad del planificador sobre tensores de torch, lo que permite en principio entrenar el reader a partir de la correccion de la fisica.
- Soporte de tool calling: no disponible; la propuesta es precisamente sustituirlo por fisica embebida.
- Soporte de agentes y razonamiento multi-paso: no disponible mas alla del encadenamiento de ecuaciones.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Educacion en fisica basica: el modelo puede generar la resolucion paso a paso de problemas de cinematica con unidades, lo que resulta adecuado para explicar el procedimiento y no solo el resultado.
- Asistencia en simulacion de frenado: dado un vehiculo con velocidad y desaceleracion, calcula tiempo y distancia de parada con trazabilidad, util en herramientas de formacion vial.
- Verificacion de calculos en pipelines de ingenieria: al ser diferenciable y determinista en la parte fisica, puede integrarse como comprobador de magnitudes en flujos de datos donde se exige exactitud.
- Prototipado de asistentes de conduccion: responde consultas acotadas sobre distancias y tiempos de reaccion sin depender de una API externa de herramientas.
- Investigacion en modelos neuro-simbolicos: sirve como banco de pruebas minimo para estudiar si un reader puede aprender a interpretar preguntas a partir de la senal de correccion de la fisica.
- Generacion de trazas auditables: en entornos donde se requiere justificar cada operacion, el planner devuelve los pasos intermedios, lo que facilita la revision manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos entrenados ni tamano de modelo declarado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio se presenta como codigo Python con dependencia de torch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Newton net (prteek) | no disponible | no disponible | Neuro-simbolico con planificador fisico diferenciable | CC BY 4.0 | Codigo sin pesos entrenados |
| Alternativas de razonamiento fisico con LLM + tool calling | no disponible | no disponible | LLM general con herramientas externas | no disponible | no disponible |
| Modelos de matematicas simbolicas (CAS) | no disponible | no disponible | Simbolico puro | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No existen pesos entrenados: el repositorio es un pipeline minimo y el reader se sustituye por reglas de palabras clave, por lo que no puede usarse como modelo de lenguaje en produccion.
- El alcance esta restringido a preguntas cortas de fisica newtoniana orientadas a conduccion; fuera de ese dominio el modelo rechaza la consulta.
- Solo se declara soporte de ingles.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento en contextos largos, al no haber modelo entrenado que evaluar.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero al no haber pesos ni pipeline de inferencia validado, la viabilidad en produccion es nula en el estado actual.
- El uso de expresiones regulares y tablas de unidades limita la robustez ante formatos de entrada no previstos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prteek/newton-net
- Dataset de entrenamiento: https://huggingface.co/datasets/prteek/newton-net-questions
- Demo en Spaces: https://huggingface.co/spaces/prteek/newton-net
- Codigo y notas de diseno: https://github.com/prteek/newton-net
