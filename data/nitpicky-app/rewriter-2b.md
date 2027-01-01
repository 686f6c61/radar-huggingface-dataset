# nitpicky-app/rewriter-2b

## Resumen

Nitpicky Rewriter 2B es un modelo de generacion de texto especializado en reescritura de pasajes para mejorar su claridad manteniendo la voz del autor original. Lo desarrolla nitpicky-app y se distribuye como una unica cuantizacion GGUF de 8 bits de 2,0 GB, pensada para ejecutarse en CPU con llama.cpp. Deriva de Qwen/Qwen3.5-2B mediante un ajuste fino que le ensena a reescribir solo cuando se le pide, sin alterar nombres, cifras ni el significado.

Su relevancia radica en que cubre una tarea concreta (correccion de estilo generativa) con un modelo pequeno, ejecutable localmente y con un coste computacional reducido. Segun la model card, el 80,0 % de los pasajes obtienen una reescritura utilizable en la mejor de hasta cuatro intentos sobre un conjunto de desarrollo de 250 pasajes, con 10,8 segundos por cada 100 palabras en CPU.

El modelo tiene 1.881.825.088 parametros en los pesos completos segun metadatos del Hub, responde en ingles y usa licencia CC BY-SA 4.0. Las etiquetas del repositorio indican compatibilidad con endpoints y formato conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-2B (no se detalla variante concreta en la informacion disponible) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de 8 bits (unico archivo publicado, 2,0 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de 1,88 mil millones de parametros, y se somete a ajuste fino para la tarea de reescritura de texto. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de alineacion como RLHF o DPO. Si se menciona que el modelo fue destilado o entrenado tomando como profesor a Smaug-Humanizer 12B, segun la tabla comparativa que lo lista como "our teacher".

La innovacion practica no esta en la arquitectura sino en el pipeline de filtrado de datos: las comprobaciones automaticas usadas en los benchmarks (nombres, numeros, negacion, significado, estilo y frases genericas de IA) son cercanas a las empleadas para filtrar los datos de entrenamiento. El modelo se disena para reescribir solo cuando se le solicita, evitando disparos no deseados. Se distribuye unicamente cuantizado a 8 bits con formato conversacional.

## Capacidades

- Generacion de texto y reescritura de pasajes para mejorar claridad preservando la voz del autor.
- Modificacion controlada de estilo: elimina frases genericas de IA y reduce redundancia.
- Preservacion de entidades: mantiene nombres, cifras y negaciones segun las comprobaciones automaticas descritas.
- Ajuste fino selectivo: solo reescribe cuando se le indica explicitamente.
- Conversacional: etiquetado como conversational y compatible con endpoints.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponible; la informacion no menciona ninguna.

## Casos de uso

- Edicion de textos literarios y de dominio publico: la model card muestra reescrituras sobre fragmentos de obras de dominio publico en los que se reformula la sintaxis sin alterar personajes ni acciones, lo que lo hace util para limpiar reediciones o digitalizaciones.
- Correccion de correos y comunicaciones profesionales: reescribe frases largas y redundantes ("We are currently in the process of reviewing...") por versiones mas compactas manteniendo el contenido, como muestran los ejemplos de la model card.
- Limpieza de descripciones y fichas de producto: usando la capacidad de eliminar frases genericas, puede aligerar textos comerciales o notas de prensa con estructuras repetitivas.
- Revision de publicaciones emanadas de un mismo autor: el entrenamiento busca conservar la voz del escritor, lo que encaja en flujos editoriales donde hay que depurar sin perder tono personal.
- Procesamiento por lotes en equipos sin GPU: al ser un GGUF de 2,0 GB ejecutado con llama.cpp en CPU (10,8 segundos por 100 palabras segun la tabla), permite pipelines de reescritura masiva en servidores modestos.
- Aplicacion de escritorio integrada: la app Nitpicky lo usa como rewriter por defecto, por lo que es adecuado como componente local de herramientas de escritura sin dependencia de API externa.
- Generacion de variantes para pruebas A/B de textos: con hasta cuatro intentos por pasaje y una tasa de utilizabilidad del 80 %, permite obtener alternativas y seleccionar las que pasen comprobaciones.

## Benchmarks y rendimiento

La model card publica evaluaciones especificas de la tarea (no MMLU, HumanEval ni GSM8K):

| Metrica (250 pasajes de desarrollo) | Rewriter 2B | Rewriter 4B |
|---|---:|---:|
| Utilizable, mejor de hasta 4 intentos | 80,0 % | 82,4 % |
| Utilizable, un intento y un reintento | 72,8 % | 75,6 % |
| Segundos por 100 palabras (CPU) | 10,8 | 44,7 |
| Descarga | 2,0 GB | 4,5 GB |

Una define "utilizable" como la reescritura que cambia realmente la redaccion y supera comprobaciones automaticas sobre nombres, numeros, negacion, significado, estilo y frases genericas de IA.

Evaluacion de preservacion del significado con dos jueces automaticos (920 pasajes):

| Modelo | Juez 1 | Juez 2 | Muestra |
|---|---:|---:|---|
| Rewriter 2B | 6,8 % | 7,6 % | 920 pasajes |
| Rewriter 4B | 5,6 % | 6,6 % | muestra menor |

Comparativa historica contra otros modelos (prueba de 200 pasajes con una version anterior del rewriter, 1.7B):

| Modelo | Utilizable | Fallos de comprobacion de significado | Segundos por 100 palabras |
|---|---:|---:|---:|
| Rewriter 1.7B (con un reintento) | 68,0 % | 13,5 % | 12,2 |
| Smaug-Humanizer 12B (profesor) | 37,5 % | 18,5 % | 61,7 |
| Qwen3-1.7B sin ajuste fino | 36,5 % | 16,5 % | 8,7 |
| Gemma 4 26B-A4B instruct | 35,5 % | 5,5 % | 24,3 |
| Qwen3.5-2B sin ajuste fino | 18,5 % | 10,0 % | no medido |

Nota de la model card: estas comprobaciones favorecen a los modelos propios por ser cercanas a las usadas para filtrar datos de entrenamiento, no miden legibilidad humana y los pasajes ayudaron a elegir versiones, por lo que el rendimiento esperado en texto nuevo sera algo menor.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el unico archivo publicado es un GGUF de 8 bits de 2,0 GB; con el overhead de llama.cpp se requiere un entorno de aproximadamente 2-3 GB de memoria, con carga parcial opcional a GPU.
- GPU recomendadas: no disponibles especificamente en la informacion; por tamano, cualquier GPU consumer con al menos 3-4 GB de memoria puede alojar el modelo completo.
- Cabe en GPU consumer: si, por su tamano de 2,0 GB en cuantizacion 8 bits.
- Opciones de despliegue: llama.cpp (documentado en las etiquetas), endpoints compatibles segun tags; vLLM, Ollama y TGI no estan confirmados en la informacion.
- Latencia y throughput: la model card reporta 10,8 segundos por 100 palabras en CPU para la mejor de cuatro intentos, y reticencias de la tabla comparativa con 12,2 segundos por 100 palabras para la version 1.7B con un reintento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (utilizable) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rewriter 2B | 1,88B | no disponible | 80,0 % (mejor de 4) | CC BY-SA 4.0 | GGUF, Hub |
| Rewriter 4B | no disponible | no disponible | 82,4 % (mejor de 4) | no disponible | GGUF 4,5 GB, Hub |
| Smaug-Humanizer 12B | 12B | no disponible | 37,5 % (version anterior evaluada) | no disponible | uso como profesor en entrenamiento |
| Qwen3.5-2B sin ajuste fino | no disponible | no disponible | 18,5 % | no disponible | modelo base en Hugging Face |
| Gemma 4 26B-A4B instruct | 26B (MoE A4B) | no disponible | 35,5 % | no disponible | instruct generico |

La comparativa procede de una prueba de 200 pasajes con una version anterior de 1,7B, por lo que las cifras no son estrictamente equivalentes a las del Rewriter 2B actual. Los numeros de licencia y contexto de los modelos alternativos no aparecen en la informacion proporcionada y se marcan como no disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos.
- Riesgo de alucinacion: reducido por diseno y medido con comprobaciones automaticas (6,8 % y 7,6 % de fallos en preservacion de significado con dos jueces automaticos), pero persiste; en el ejemplo "and then and there" la reescritura produce "And there at that", error reconocido en la propia model card.
- Limitacion de idioma: solo ingles; no esta disenado para textos en castellano ni otros idiomas.
- Restriccion de licencia: CC BY-SA 4.0 obliga a atribuir y a compartir derivados bajo la misma licencia, lo que puede condicionar su uso comercial en productos cerrados.
- Caveats de produccion: las comprobaciones de los benchmarks son cercanas a las usadas en el filtrado de entrenamiento y favorecen al modelo; ademas, los pasajes de evaluacion participaron en la eleccion de versiones, por lo que el rendimiento en texto nuevo sera menor que el reportado.
- Los jueces de la evaluacion de significado son modelos de lenguaje, no personas, segun la propia model card.
- El modelo esta disenado para reescribir bajo peticion; puede requerir prompt adecuado para activarse y no se garantiza comportamiento fuera de esa tarea.
- La longitud de contexto no esta documentada, lo que limita la planificacion para pasajes muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nitpicky-app/rewriter-2b
- Coleccion de los dos rewriters: https://huggingface.co/collections/nitpicky-app/rewriting-6b328166162a2412661f5516
- Aplicacion Nitpicky (GitHub): https://github.com/nitpicky-app/nitpicky
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
