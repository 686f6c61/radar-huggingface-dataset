# swedishembedded/minilm-l6-option-head

## Resumen

`minilm-l6-option-head` es un modelo de decision disenado por Swedish Embedded AB (Martin Schroder) para sistemas embebidos y dispositivos edge que necesitan elegir la siguiente accion entre un conjunto de opciones definido en tiempo de ejecucion. En lugar de emplear un modelo generativo completo, el repositorio publica una cabeza de 445 000 parametros (1,7 MB) montada sobre un codificador de frases congelado (MiniLM-L6), que recibe una situacion y una lista de opciones y devuelve una probabilidad para cada una.

El problema que resuelve es acotar la salida del modelo al conjunto de acciones validas: la cabeza puntua unicamente las opciones que el sistema ofrece, de modo que no puede inventar acciones fuera de la lista. Esto lo hace adecuado para controladores de dispositivos, automatizacion industrial o cualquier escenario donde un LLM generativo resulta demasiado grande, lento o impredecible.

El repositorio es, segun su propia model card, la arquitectura de referencia del enfoque; el servicio comercial asociado incluye el diseno de las descripciones textuales de situaciones y opciones, el entrenamiento de la cabeza por imitacion de un controlador existente y posterior aprendizaje por refuerzo, y la integracion en el hardware del cliente. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de clasificacion de opciones (445k parametros) sobre codificador de frases MiniLM-L6 congelado |
| Parametros totales | 445 000 en la cabeza; el codificador MiniLM-L6 subyacente no se detalla en la informacion disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el codificador base es MiniLM, orientado a texto; no se especifica cobertura) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio ocupa 1,7 MB) |

## Arquitectura y entrenamiento

La arquitectura consta de dos piezas: un codificador de frases MiniLM-L6 congelado que transforma en vectores la situacion y cada una de las opciones candidatas, y una cabeza de 445 000 parametros que combina esas representaciones y produce una probabilidad por opcion. Al mantener el codificador congelado, el entrenamiento se limita a la cabeza, lo que reduce drasticamente el coste computacional y el tamano del artefacto (1,7 MB).

El proceso de entrenamiento descrito por el autor para tareas de cliente es en dos fases: primero imitacion de un controlador existente y despues aprendizaje por refuerzo. No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni detalles de la funcion de perdida o del algoritmo de RL empleado.

## Capacidades

- Clasificacion y ranking de opciones: dada una situacion textual y una lista de acciones definida en tiempo de ejecucion, devuelve una probabilidad para cada opcion.
- Salida acotada: al puntuar solo las opciones suministradas, no genera acciones fuera de la lista.
- Decision de bajo coste: 445 000 parametros y 1,7 MB, apto para dispositivos con recursos muy limitados.
- Integracion con codificador de frases MiniLM-L6, lo que permite reutilizar representaciones textuales ya disponibles en el dispositivo.
- Soporte de tool calling / function calling: no disponible como tal; el mecanismo de seleccion de opciones cumple una funcion analoga a elegir entre herramientas predefinidas.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Control de dispositivos embebidos: el sistema describe la situacion actual (sensores, estado) y las acciones permitidas; la cabeza devuelve la accion mas probable sin riesgo de generar comandos invalidos. Adecuado por su tamano de 1,7 MB y su salida acotada.
- Automatizacion industrial con controladores existentes: entrenamiento por imitacion de un controlador previo para replicar su politica y, opcionalmente, refinarla con RL en el propio hardware.
- Asistentes de voz o interfaz de usuario en edge: seleccionar la siguiente accion de una lista de intenciones definidas por la aplicacion, evitando respuestas generativas no deterministas.
- Enrutamiento de peticiones entre herramientas o servicios: dado un contexto textual y un catalogo de funciones, elegir cual invocar; el modelo no puede inventar herramientas fuera del catalogo.
- Robotica movil de bajo consumo: seleccion de maniobras o modos de operacion entre un conjunto discreto de opciones validas en cada estado.
- Sistemas de recomendacion de accion en tiempo real: puntuar alternativas generadas dinamicamente por el sistema anfitrion, con latencia reducida al no requerir un LLM generativo.
- Clasificacion de intenciones en pipelines de atencion al cliente: mapear la consulta a una de las opciones de accion configuradas por el operador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; la cabeza ocupa 1,7 MB y el codificador MiniLM-L6 congelado es el componente dominante. No se proporcionan cifras exactas en la informacion disponible.
- GPU recomendadas: no disponible; el diseno esta orientado a CPU y dispositivos embebidos.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna, aunque el caso de uso previsto es ejecucion en CPU o aceleradores edge.
- Opciones de despliegue: no se especifican frameworks en la informacion disponible; el modelo es compatible conceptualmente con cualquier runtime que soporte PyTorch/ONNX, pero no se confirma.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas. Como referencia cualitativa:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| minilm-l6-option-head | 445k (cabeza) + MiniLM-L6 congelado | No disponible | Apache 2.0 | Seleccion de opciones acotada a lista |
| LLM generativo pequeno (p. ej. clase 1B) | ~1B | Variable | Variable | Generacion libre de texto y acciones |
| Clasificadores de intenciones clasicos (TF-IDF, regresion) | Muy pocos | No aplica | Variable | Clasificacion de etiquetas fijas |

La diferencia clave frente a un LLM generativo es que la salida esta restringida al conjunto de opciones suministrado en tiempo de ejecucion, no fijado en entrenamiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al depender de un codificador de frases MiniLM congelado, hereda los sesgos de ese modelo base, que no se detallan.
- Riesgo de alucinacion: bajo en cuanto a acciones, porque solo puntua opciones suministradas; sin embargo, la calidad de la decision depende de la calidad de las descripciones textuales de situaciones y opciones.
- Limitaciones de contexto o idioma: no se especifican; el rendimiento en idiomas distintos del ingles no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; el codificador MiniLM subyacente puede tener su propia licencia que no se detalla en la informacion disponible.
- Caveats para produccion: el repositorio se presenta como arquitectura de referencia; el entrenamiento de la cabeza para una tarea concreta y la integracion en hardware forman parte del servicio comercial del autor. No hay pipeline declarado ni metricas publicadas, por lo que la evaluacion en produccion requiere validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/swedishembedded/minilm-l6-option-head
- LinkedIn del autor: https://www.linkedin.com/in/martinschroder/
- Contacto: info@swedishembedded.com
