# zealerx/voicestudio-director-0.8b

## Resumen

VoiceStudio director 0.8B es un modelo de lenguaje especializado desarrollado por el usuario zealerx como componente central de VoiceStudio, un estudio de audiolibros que se ejecuta en local. Se trata de un ajuste fino completo (todos los pesos, sin adaptadores LoRA) del modelo base Qwen/Qwen3.5-0.8B, orientado a ejecutar las tareas de texto de un pipeline de produccion de audiolibros: segmentacion de pasajes en lineas de dialogo con atribucion de hablante, resumen de trama y personajes, direccion interpretativa de cada linea, seleccion de clips de referencia, planificacion de edicion de audio, descripcion y casting de voces, y etiquetado de hablantes en bancos de voces.

El modelo sustituye al modelo de 27B que el estudio utilizaba anteriormente, con el objetivo de reducir los requisitos de hardware manteniendo una calidad aceptable en tareas acotadas. Cada tarea se formula como un unico mensaje de usuario cuya respuesta se devuelve en JSON conforme a un esquema estricto, lo que lo hace adecuado para integracion programatica pero poco util como asistente general.

Con 1.107 millones de parametros reales, licencia Apache-2.0 y soporte para ingles y chino, el modelo esta disenado para ejecutarse en hardware de consumo, con un peso en disco de 2,1 GB en bfloat16 y un consumo de memoria de aproximadamente 1,5 GB al cargarse. Su relevancia actual radica en demostrar que la destilacion de un modelo docente grande hacia uno pequeno puede cubrir tareas estructuradas de produccion con perdidas medibles y acotadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5, familia qwen3_5) |
| Parametros totales | 1.107.265.600 (1,1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2,2 GB |
| Memoria estimada en carga | ~1,5 GB |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Libreria | transformers (tambien mlx-lm en Apple silicon) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Qwen3.5-0.8B y se ha ajustado mediante entrenamiento supervisado sobre las respuestas de un modelo docente de mayor tamano, Qwen/Qwen3.8-27B, que razonaba antes de responder en los pasos mas complejos. El conjunto de entrenamiento consta de 41.410 ejemplos distribuidos en doce pasos del pipeline, en ingles y chino, con 3 epocas de entrenamiento. Las fuentes de los pasajes incluyen ficcion de dominio publico en ingles y chino, el Project Dialogism Novel Corpus, conjuntos publicados de atribucion de hablantes en chino y material de audiolibros del propio autor.

Una innovacion destacable del proceso es la incorporacion de etiquetas humanas donde estaban disponibles: en las tareas de atribucion de hablante, la etiqueta humana sustituia a la del docente, lo que ancla parte del entrenamiento a criterio humano real y no solo a la imitacion del profesor. El modelo espera un unico mensaje de usuario, la plantilla de chat con `enable_thinking=False`, decodificacion greedy y una respuesta constrenida al esquema JSON de la peticion (el estudio emplea xgrammar para ello). No se documenta el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Segmentacion de pasajes en lineas de dialogo con atribucion de hablante, devolviendo que personaje pronuncia cada linea.
- Resumen de trama y de personajes de una obra.
- Direccion interpretativa de lineas: indicaciones breves de como decirlas o una ficha estructurada de estado de animo, velocidad, tono y volumen.
- Seleccion del clip de referencia vocal mas adecuado para una linea.
- Planificacion de ediciones de una grabacion a partir de una nota del usuario.
- Descripcion de voces y de personajes, y clasificacion (ranking) de voces para un personaje concreto.
- Etiquetado de hablantes en frases de un audiolibro durante la construccion de un banco de voces.
- Generacion de texto estructurado en JSON conforme a esquema, con soporte de decodificacion constrenida.
- Capacidades multilingues limitadas a ingles y chino.
- No soporta tool calling general, agentes multi-paso ni vision, audio o modo thinking, segun la informacion disponible.

## Casos de uso

- Produccion automatizada de audiolibros: el modelo divide un capitulo en lineas de dialogo e identifica al hablante de cada una, paso previo imprescindible para asignar voces distintas a cada personaje en el pipeline de sintesis.
- Direccion interpretativa de narracion: para cada linea genera una ficha de estado de animo, velocidad, tono y volumen que alimenta el motor de sintesis de voz, permitiendo una interpretacion consistente sin intervencion manual.
- Casting de voces: dado un personaje descrito en el texto, el modelo describe la voz adecuada y clasifica las voces disponibles del banco, reduciendo el trabajo de seleccion manual.
- Edicion de audio asistida por nota: a partir de una indicacion en lenguaje natural ("recorta la pausa del minuto tres"), el modelo planifica las ediciones necesarias sobre la grabacion, con una tasa de planes ejecutables del 98,0%.
- Construccion de bancos de voces: etiqueta las frases de un audiolibro con su hablante para alimentar el banco de referencias, con un 89,3% de acierto en la segunda pasada.
- Resumen y documentacion de obras: genera resumenes de trama y personajes utiles para fichas de catalogo, metadatos o guiones de presentacion.
- Despliegue en equipos de usuario final: al ocupar aproximadamente 1,5 GB de memoria y 2,1 GB en disco, puede integrarse en la aplicacion de escritorio VoiceStudio y ejecutarse en portatiles sin GPU dedicada de gama alta.

## Benchmarks y rendimiento

Resultados publicados sobre 7.087 peticiones de libros excluidos del entrenamiento. Ambos tamanos vieron los mismos datos. La mayoria de filas miden acuerdo con el docente, no con una persona.

| Paso | 0.8B | 2B | Referencia |
|---|---|---|---|
| Division: lineas citadas con el hablante etiquetado por humano | 69,8% | 79,5% | 80,6% (docente) |
| Palabras del director: lineas dirigidas por el docente que se dirigen | 80,0% | 82,8% | 91,4% (docente contra si mismo) |
| Palabras del director: idioma y forma correctos | 99,9% | 99,9% | no disponible |
| Ficha del director: mismos niveles de animo, velocidad, tono y volumen | 53,9% | 60,5% | 62,8% (docente contra si mismo) |
| Eleccion de clip: mismo clip que el docente | 76,8% | 78,9% | no disponible |
| Planes de edicion: todas las ediciones ejecutables | 98,0% | 98,3% | 95,4% (docente) |
| Resumen de trama: personajes del docente nombrados | 80,5% | 83,4% | no disponible |
| Perfil de casting: mismo genero que el docente | 89,9% | 92,6% | no disponible |
| Casting: primera opcion coincide con la del docente | 80,4% | 82,5% | no disponible |
| Etiquetado de banco, pasada 2: frase dado el hablante de referencia | 89,3% | 90,6% | no disponible |
| Peticiones sin respuesta utilizable (de 7.087) | 1 | 0 | no disponible |

Las filas de division y etiquetado de banco se evaluan contra etiquetas humanas o de referencia; el resto mide concordancia con el docente. Las filas de division son un 89% en ingles. Los modelos no han sido comparados por escucha humana.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en bfloat16; menos de 1 GB con cuantizacion a 8 bits o 4 bits, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090); tambien funciona en CPU y en Apple silicon mediante mlx-lm.
- Cabe en GPU consumer: si, practicamente en cualquier GPU dedicada moderna e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: transformers (referencia), mlx-lm en Apple silicon; vLLM, llama.cpp, Ollama o TGI no estan documentados oficialmente para este modelo, aunque al derivar de Qwen3.5 deberian ser viables previa conversion de formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| voicestudio-director-0.8b | 1,1B | no disponible | Apache-2.0 | Tareas de audiolibro, salida JSON | Hugging Face |
| voicestudio-director-2b | no disponible | no disponible | Apache-2.0 (presumible) | Misma tarea, mayor calidad | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | Apache-2.0 (presumible) | Asistente general | Hugging Face |

La comparacion principal es interna: el modelo de 2B supera al de 0,8B en todas las filas publicadas (por ejemplo, 79,5% frente a 69,8% en division de lineas y 82,8% frente a 80,0% en direccion), a costa de mayor memoria. Frente al modelo base Qwen3.5-0.8B, este ajuste gana en las tareas especificas del estudio pero pierde utilidad como asistente general. No se dispone de comparaciones con modelos de terceros de la misma categoria.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente sobre las peticiones del estudio VoiceStudio; fuera de ese contexto su utilidad como asistente general es muy limitada.
- La mayoria de las metricas publicadas miden acuerdo con el modelo docente, no calidad objetiva ni percepcion humana; no se ha realizado evaluacion por escucha.
- La ficha del director (animo, velocidad, tono y volumen) solo coincide con el docente en un 53,9%, el resultado mas bajo de todas las tareas.
- La division de lineas con atribucion de hablante alcanza un 69,8% frente a etiquetas humanas, lo que implica errores frecuentes en un paso critico del pipeline.
- Solo soporta ingles y chino; no hay soporte documentado de otros idiomas.
- Riesgo de alucinacion en resumenes de trama y descripciones de personajes, aunque la salida constrenida a JSON reduce respuestas malformadas.
- Requiere plantilla de chat con `enable_thinking=False`, decodificacion greedy y validacion de esquema JSON; usarlo fuera de esas condiciones puede degradar la calidad.
- La licencia Apache-2.0 permite uso comercial, pero no se documentan sesgos especificos ni garantias de calidad en produccion.
- No se publican datos sobre longitud de contexto, cuantizaciones oficiales ni rendimiento en latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zealerx/voicestudio-director-0.8b
- Modelo de 2B: https://huggingface.co/zealerx/voicestudio-director-2b
- Repositorio del proyecto VoiceStudio: https://github.com/xiaozealer/voicestudio
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
