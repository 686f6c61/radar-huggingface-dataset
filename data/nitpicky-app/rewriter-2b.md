# nitpicky-app/rewriter-2b

## Resumen

Nitpicky Rewriter 2B es un modelo especializado en reescritura de texto en ingles, desarrollado por nitpicky-app y afinado a partir de Qwen/Qwen3.5-2B. Su funcion es reescribir pasajes para mejorar su claridad manteniendo la voz del autor original, una tarea especifica distinta de la generacion general de texto. El modelo se distribuye como un unico fichero GGUF de 2,0 GB (cuantizacion de 8 bits) pensado para ejecutarse con llama.cpp en CPU, lo que reduce la barrera de hardware a un ordenador convencional.

Con 1.881.825.128 parametros (aproximadamente 1,88 B), el modelo es el rewriter por defecto de la aplicacion Nitpicky. El autor reporta un 80,0% de reescrituras "usables" (mejor de hasta cuatro intentos) sobre 250 pasajes de desarrollo, y un 72,8% con un intento mas un reintento. Es relevante ahora porque combina un tamano small (2 B) con una especializacion muy concreta y un formato de despliegue local (GGUF, llama.cpp), alejandose de los enfoques genericos de modelos grandes en la nube para una tarea cotidiana de edicion de texto.

La licencia es CC BY-SA 4.0, lo que implica atribucion y compartir-igual al reutilizar el modelo o sus obras derivadas. El modelo solo responde a la tarea de reescritura cuando se le pide explicitamente, segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de Qwen/Qwen3.5-2B; arquitectura base no detallada en la informacion) |
| Parametros totales | 1.881.825.128 (~1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de 8 bits (un unico fichero de 2,0 GB); no se detallan otras cuantizaciones |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF |

Otros metadatos: pipeline text-generation, tags gguf, text-rewriting, llama.cpp, text-generation, en, conversational, endpoints_compatible; modo conversacional; tamano del repositorio 2,0 GB; base model: Qwen/Qwen3.5-2B (quantized).

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos de la arquitectura interna del modelo en la informacion proporcionada; la model card solo indica que esta afinado (fine-tuned) a partir de Qwen/Qwen3.5-2B y que se distribuye como GGUF de 8 bits. No se indican numero de capas, tipo de atencion, ni si existen innovaciones como decodificacion especulativa.

Sobre el entrenamiento, la model card menciona un "teacher" (profesor) denominado Smaug-Humanizer 12B y que la version 1,7B del rewriter se compara contra el. Los datos de entrenamiento no se detallan (numero de tokens, composicion, uso de RLHF o DPO). Si se indica que las comprobaciones automaticas de la evaluacion estan proximas a las usadas para filtrar los datos de entrenamiento, y que el modelo fue ajustado para reescribir solo cuando se le solicita explicitamente.

## Capacidades

- Reescritura de texto en ingles para mayor claridad, manteniendo la voz del escritor original.
- Conservacion de nombres propios, cifras, negaciones y significado general, segun las comprobaciones automaticas descritas.
- Control de estilo y reduccion de frases de IA sobreutilizadas, segun las verificaciones automaticas reportadas.
- Solo reescribe cuando se le pide (comportamiento condicionado al peticion).
- Modo conversacional (tag "conversational") y compatibilidad con endpoints (tag "endpoints_compatible").
- Ejecucion local con llama.cpp en CPU mediante fichero GGUF de 8 bits.
- No se describen capacidades de codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Depuracion de frases administrativas: reescribir textos como comunicaciones sobre estados de solicitudes ("We are currently reviewing your application...") para eliminar cirunloquios y redundancias en correos y notificaciones.
- Edicion de prosa de ficcion: pulir pasajes de libros con cambios de construccion (por ejemplo, "mode of speech" a "the way the man spoke") preservando el tono narrativo, como muestran los ejemplos con textos de dominio publico.
- Correccion de mensajes personales: mejorar la redaccion de correos y mensajes informales manteniendo el registro del autor (ejemplo del perro golden retriever y la cena del fin de semana).
- Procesado por lotes en local: reescribir cientos de pasajes sin depender de la nube gracias a llama.cpp en CPU (el autor reporta 10,8 segundos por 100 palabras en una version comparable de 1,7B; el dato de 2B esta en la tabla de benchmarks con 10,8 s por 100 palabras).
- Herramienta integrada en un editor o aplicacion de escritorio: es el rewriter por defecto de la app Nitpicky, por lo que encaja en flujos donde el usuario selecciona un texto y solicita una reescritura concreta.
- Filtrado editorial previo a publicacion: aplicar comprobaciones automaticas de coherencia (nombres, numeros, negacion) sobre las reescrituras generadas antes de que un humano revise, aprovechando que el modelo mantiene esos elementos en la mayoria de casos (fallos de comprobacion de significado del 6,8% al 7,6% segun los jueces).

## Benchmarks y rendimiento

La model card no incluye MMLU, HumanEval ni GSM8K; presenta una evaluacion propia de reescritura. Las cifras son las publicadas por el autor:

| Metrica (250 pasajes de desarrollo) | 2B | 4B |
|---|---:|---:|
| Reescrituras usables, mejor de hasta cuatro intentos | 80,0% | 82,4% |
| Usables, un intento y un reintento | 72,8% | 75,6% |
| Segundos por 100 palabras (CPU) | 10,8 | 44,7 |
| Descarga | 2,0 GB | 4,5 GB |

Evaluacion de conservacion del significado con dos jueces LLM sobre 920 pasajes:

| Modelo | Juez 1 | Juez 2 | Muestra |
|---|---:|---:|---|
| Rewriter 2B | 6,8% | 7,6% | 920 pasajes |
| Rewriter 4B | 5,6% | 6,6% | muestra menor |

Comparativa contra otros modelos (prueba previa de 200 pasajes, con una version anterior y mas pequena del rewriter del autor):

| Modelo | Usables | Fallos en comprobacion de significado | Segundos por 100 palabras |
|---|---:|---:|---:|
| Ours, 1,7B (con un reintento) | 68,0% | 13,5% | 12,2 |
| Smaug-Humanizer 12B (profesor) | 37,5% | 18,5% | 61,7 |
| Qwen3-1.7B sin afinar | 36,5% | 16,5% | 8,7 |
| Gemma 4 26B-A4B instruct | 35,5% | 5,5% | 24,3 |
| Qwen3.5-2B sin afinar | 18,5% | 10,0% | no cronometrado |

El autor advierte que estas comprobaciones favorecen a sus modelos, que estan cerca de las usadas para filtrar los datos de entrenamiento, y que los pasajes se emplearon para elegir entre versiones, por lo que cabe esperar cifras algo menores en texto nuevo.

## Requisitos de hardware

- VRAM estimada: con cuantizacion GGUF de 8 bits sobre ~1,88 B de parametros, el fichero ocupa 2,0 GB; la ejecucion en CPU con llama.cpp es posible sin GPU dedicada (la model card indica expresamente "runs with llama.cpp on a CPU").
- GPU recomendadas: no disponible (no se enumeran modelos concretos en la informacion).
- Cabe en GPU de consumo: no se confirma en la informacion; al ser un modelo de 1,88 B en 8 bits (2,0 GB), es compatible con cualquier GPU con al menos unos 3 GB de VRAM libre, segun el tamano del fichero, aunque el fabricante no lo especifica.
- Opciones de despliegue: llama.cpp (formato GGUF); tag endpoints_compatible. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 10,8 segundos por 100 palabras en CPU (2B) frente a 44,7 en el 4B, segun la tabla de benchmarks; no se proporcionan cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nitpicky Rewriter 2B | ~1,88 B | no disponible | 80,0% usables (mejor de 4 intentos) | CC BY-SA 4.0 | GGUF en Hugging Face, 235 descargas |
| Nitpicky Rewriter 4B | no disponible (el autor lo llama 4B) | no disponible | 82,4% usables | no indicada en la informacion | referenciado en la coleccion del autor |
| Smaug-Humanizer 12B | 12 B | no disponible | 37,5% usables | no disponible | usado como profesor |
| Qwen3.5-2B (base sin afinar) | no disponible | no disponible | 18,5% usables | no indicada | Hugging Face |
| Qwen3-1.7B (sin afinar) | 1,7 B | no disponible | 36,5% usables | no indicada | no indicada |
| Gemma 4 26B-A4B instruct | 26 B (A4B activos) | no disponible | 35,5% usables | no indicada | no indicada |

Los datos de la tabla de comparacion provienen de una prueba previa de 200 pasajes con una version anterior del rewriter, no con el 2B actual, y las comprobaciones estan sesgadas hacia los modelos del autor, segun su propio aviso.

## Limitaciones y advertencias

- Solo idioma ingles: la model card y los metadatos indican exclusivamente "en".
- Riesgo de cambios de significado: los jueces LLM marcaron entre un 6,8% y un 7,6% de reescrituras como modificadoras del significado; no es un porcentaje despreciable en produccion.
- Evaluacion sesgada: las comprobaciones automaticas estan proximas a las usadas para filtrar los datos de entrenamiento y los pasajes ayudaron a elegir entre versiones; el rendimiento en texto nuevo sera previsiblemente menor.
- Evaluacion sin revision humana: los jueces son modelos de lenguaje, no personas, y las reescrituras no han sido comparadas por humanos.
- Licencia CC BY-SA 4.0: exige atribucion y compartir igual; hay que revisar las implicaciones para uso comercial y para obras derivadas.
- No reescribe salvo peticion explicita; su comportamiento fuera de esa tarea no esta documentado.
- No se han publicado datos de contexto maximo, cuantizaciones alternativas ni requisitos de hardware detallados, lo que dificulta planificar despliegues en produccion.
- El modelo base y el profesor (Smaug-Humanizer 12B) tienen sus propias licencias y condiciones; no se detallan en la informacion.
- Uso del modelo con datos privados: al ejecutarse en local con llama.cpp, la privacidad es una ventaja, pero el autor no ofrece garantias ni auditorias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nitpicky-app/rewriter-2b
- Coleccion de rewriters del autor: https://huggingface.co/collections/nitpicky-app/rewriting-6b328166162a2412661f5516
- Aplicacion Nitpicky (GitHub): https://github.com/nitpicky-app/nitpicky
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Otros enlaces (papers, demo web, blogs): no disponibles en la informacion proporcionada.
