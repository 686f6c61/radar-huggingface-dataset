# nicktitterton/nanollm

## Resumen

nanoLLM es un adaptador LoRA publicado por Nick Titterton sobre el modelo base `openai/gpt-oss-120b`, orientado a tareas de ciencia de materiales: seleccion de disenos de engranajes y rodamientos bajo restricciones operativas, y respuesta a preguntas estructuradas sobre entornos atomicos y propiedades calculadas. El adaptador se distribuye como un repositorio PEFT de 0,6 GB que contiene unicamente los pesos del adaptador, ejemplos, metadatos y avisos; el modelo base debe descargarse por separado en la revision fijada `b5c939de8f754692c1647ca79fbf85e8c1e70f8a`.

El proyecto se organiza en ramas independientes (`main`, `force`, `assembly`, `revision`, `library`, `motor`, `commission`), cada una con un adaptador distinto para el mismo GPT-OSS base; solo debe cargarse uno a la vez. La rama `main` esta entrenada sobre el conjunto de datos AtomPile v1 y combina entrenamiento supervisado con autoaprendizaje por duelos, con 2.904.192 parametros entrenables en las ultimas cuatro capas de atencion y una cabeza de salida dispersa.

Su relevancia es acotada pero interesante como caso practico de especializacion de un modelo MoE de 120.000 millones de parametros mediante LoRA de bajo rango y autoaprendizaje, con un esquema de decodificacion restringida por menu de tokens legales por campo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE `openai/gpt-oss-120b` |
| Parametros totales | No disponible para el adaptador; el base es `openai/gpt-oss-120b` (120.000 millones) |
| Parametros activos | No disponible en la informacion proporcionada |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el ejemplo de inferencia asume runtime MXFP4 para el base |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (adaptador); el modelo base conserva sus propios terminos |
| Formato de pesos | Safetensors (repositorio PEFT; sin codigo personalizado en el Hub) |

Datos adicionales del adaptador: 2.904.192 parametros entrenados en las proyecciones de atencion de las ultimas 4 capas mas un adaptador de salida disperso con 201.088 filas y cero actualizaciones fuera de 1.026 tokens de accion. Tamano del repositorio: 0,6 GB. Descargas: 50; likes: 0.

## Arquitectura y entrenamiento

El adaptador modifica unicamente las proyecciones de atencion de las ultimas cuatro capas del modelo base, que permanece congelado, y anade un factor de salida disperso que solo actua sobre 1.026 tokens de accion. Durante el entrenamiento se reutiliza la entrada a la primera capa adaptada y se recalculan las capas restantes en cada actualizacion. La seleccion del modelo padre se hizo mediante una comparacion emparejada de la capa de salida contra Inkling-2-Mini-Base.

El entrenamiento tiene dos fases. La fase supervisada usa 51.209 ejemplos, 4 epocas, 1.895 actualizaciones y 47.102.000 tokens de prompt procesados. La fase de autoaprendizaje usa 13.008 peticiones separadas, 6 epocas, 814 actualizaciones, 23.964.853 tokens de prompt y 1.248.768 duelos, con rivales muestreados y repeticion supervisada. Los grupos de maquinas se mantienen juntos entre particiones para evitar fuga de datos. El checkpoint desplegado es el de autoaprendizaje de la epoca 4; la mejor puntuacion supervisada fue 0,4751 y la mejor de autoaprendizaje tras actualizacion fue 0,4813. Los recuentos de tokens incluyen pasadas repetidas.

La inferencia se realiza con decodificacion restringida: cada campo se decodifica desde la misma posicion final usando su propio menu de tokens legales, y las respuestas cientificas emplean tokens de letra. El ejemplo incluido muestra que dos lectores distintos coinciden en la propuesta codiciosa, con una distancia de variacion total maxima dentro de menu de 0,0129788.

## Capacidades

- Seleccion y ordenacion de disenos discretos de engranajes y rodamientos bajo restricciones operativas, eligiendo entre las opciones de un menu suministrado.
- Respuesta a preguntas estructuradas sobre entornos atomicos y propiedades calculadas, con salida en tokens de letra.
- Decodificacion restringida por campo: cada campo del diseno se genera desde la misma posicion final con su propio conjunto de tokens legales.
- Aprendizaje por refuerzo mediante autoaprendizaje con duelos y rivales muestreados.
- Soporte de inferencia tanto con la ruta empaquetada del proyecto como con un lector minimo basado en `transformers` + `peft`.
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Diseno asistido de transmisiones por engranajes: el modelo propone una colocacion discreta de engranajes dentro del menu de opciones legales, lo que permite explorar configuraciones bajo restricciones de presupuesto y relaciones de transmision sin generar texto libre.
- Seleccion de rodamientos en entornos industriales: dado un conjunto de restricciones operativas, el adaptador ordena disenos de rodamientos candidatos y devuelve la opcion preferida con su probabilidad condicional dentro del menu.
- Analisis de estructuras atomicas: el modelo responde preguntas sobre entornos atomicos y propiedades calculadas, util como capa de consulta estructurada sobre resultados de simulacion.
- Generacion de propuestas con presupuesto limitado: la CLI del proyecto (`nanollm design drive ... --budget 1`) permite producir una unica propuesta reproducible a partir de un fichero de configuracion, adecuada para pipelines de evaluacion automatizada.
- Verificacion de kernels de inferencia: el ejemplo incluido permite comparar la ruta empaquetada del proyecto con un lector minimo y comprobar igualdad de tensores, rankings de acciones y masa permitida al cambiar kernels o formas de batch.
- Investigacion en especializacion de MoE grandes: sirve como referencia metodologica para adaptar un modelo de 120.000 millones de parametros con LoRA de bajo rango y autoaprendizaje sobre un dominio cientifico acotado.
- Replicacion de experimentos: el repositorio incluye `example.json`, `forward.json` y `audit.json`, lo que facilita reproducir exactamente la propuesta de ejemplo y auditar los pesos seleccionados.

## Benchmarks y rendimiento

Resultados en el conjunto de test de 4.934 prompts. La utilidad de componentes de maquina se promedia por grupo y se reescala de [-1, 1] a [0, 1]; ciencia es la precision media por tipo de tarea. La puntuacion combinada pondera engranajes y movimiento al 25% cada uno, rodamientos al 30% y ciencia al 20%.

| Metodo | Combined | Gear | Motion | Bearing | Science |
|---|---:|---:|---:|---:|---:|
| pretrained | 0.4269 | 0.3856 | no disponible | no disponible | no disponible |
| adaptador nanoLLM (main) | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo incluye la fila `pretrained` completa para la columna Combined y parcialmente para Gear; el resto de valores no esta disponible. Tampoco se detallan resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El adaptador en si ocupa 0,6 GB, pero la inferencia requiere cargar el modelo base `openai/gpt-oss-120b` completo, con memoria suficiente para un modelo de 120.000 millones de parametros.
- El ejemplo de la model card asume un runtime MXFP4 localmente soportado; no se especifica VRAM exacta.
- No cabe en GPU de consumo (RTX 4090 y similares) en su configuracion completa; se requiere hardware de centro de datos (A100 80 GB, H100, o configuraciones multi-GPU) o cuantizacion agresiva del base.
- Opciones de despliegue documentadas: ruta de inferencia empaquetada del proyecto AtomPile y lector minimo con `transformers` + `peft` (`AutoModelForCausalLM.from_pretrained` + `PeftModel.from_pretrained`), con `device_map="auto"` y `trust_remote_code=False`.
- No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanoLLM (main) | Adaptador de 2.904.192 parametros sobre gpt-oss-120b | No disponible | Combined 0.4269 del base pretrained; adaptador sin datos completos | Apache 2.0 (adaptador) | Hugging Face, repo de 0,6 GB, 50 descargas |
| openai/gpt-oss-120b | 120.000 millones | No disponible | Base de referencia del adaptador | Terminos propios del base | Hugging Face |
| Inkling-2-Mini-Base | No disponible | No disponible | Usado como comparador en la seleccion del padre | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoria (adaptadores cientificos sobre modelos MoE grandes).

## Limitaciones y advertencias

- Modelo en desarrollo activo: la rama v1 esta completa y verificada, pero el autor continua investigando disenos nuevos y pruebas de movimiento mas largas.
- Solo ingles; no hay soporte multilingue documentado.
- El adaptador no es autonomo: requiere el modelo base `openai/gpt-oss-120b` en la revision exacta `b5c939de8f754692c1647ca79fbf85e8c1e70f8a`, con sus propios terminos de licencia.
- Las probabilidades impresas son condicionales dentro de un menu de tokens legales; no estiman la probabilidad de exito mecanico del diseno.
- Cada rama del repositorio es un adaptador independiente para el mismo base y debe cargarse de una en una.
- Los ficheros exactos de v1 (`cc1b98c7550bf9de18637674dba6aca5d0487288`) son anteriores al aviso de licencia publico; deben usarse con el indice de checksums original. Ambas versiones contienen los mismos pesos.
- La decodificacion es restringida por campo: fuera del esquema de menus y tokens legales el modelo no esta disenado para generar texto libre.
- Riesgo de alucinacion en preguntas cientificas no cubiertas por AtomPile v1: el adaptador se entreno sobre un subconjunto acotado del conjunto de datos.
- Los grupos de maquinas se mantienen juntos entre particiones, lo que reduce la fuga pero limita la generalizacion a familias de maquinas no vistas.
- Uso comercial permitido por Apache 2.0 en el adaptador, sujeto a los terminos del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nicktitterton/nanollm
- Modelo base: https://huggingface.co/openai/gpt-oss-120b/tree/b5c939de8f754692c1647ca79fbf85e8c1e70f8a
- Codigo y ejemplos: https://github.com/NTitterton/atompile
- Conjunto de datos AtomPile v1: https://huggingface.co/datasets/nicktitterton/atompile
- Instalacion y evaluacion: https://github.com/NTitterton/atompile/blob/main/docs/training.md
- Revision exacta v1: https://huggingface.co/nicktitterton/nanollm/tree/cc1b98c7550bf9de18637674dba6aca5d0487288
- Rama `force`: https://huggingface.co/nicktitterton/nanollm/tree/force
- Rama `assembly`: https://huggingface.co/nicktitterton/nanollm/tree/assembly
- Rama `revision`: https://huggingface.co/nicktitterton/nanollm/tree/revision
- Rama `library`: https://huggingface.co/nicktitterton/nanollm/tree/library
- Rama `motor`: https://huggingface.co/nicktitterton/nanollm/tree/motor
- Rama `commission`: https://huggingface.co/nicktitterton/nanollm/tree/commission
