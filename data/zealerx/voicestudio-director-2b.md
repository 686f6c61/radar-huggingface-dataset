# zealerx/voicestudio-director-2b

## Resumen

VoiceStudio director 2B es un modelo de lenguaje especializado desarrollado por el usuario zealerx como componente central de VoiceStudio, un estudio de audiolibros que se ejecuta en local. Se trata de un ajuste fino completo (todos los pesos, sin adaptadores) sobre Qwen/Qwen3.5-2B, con 2.721.801.024 parámetros reales según los safetensors del repositorio. Su función no es la conversación general, sino resolver cada uno de los pasos de texto del estudio de audiolibros mediante un único mensaje de usuario y una respuesta en JSON validada contra un esquema.

El modelo sustituye a un modelo de 27B que el estudio utilizaba anteriormente, con el objetivo de reducir latencia y requisitos de hardware manteniendo una calidad aceptable. Cubre doce tareas concretas: división de pasajes en líneas con atribución de hablante, resumen de historia y personajes, dirección de cada línea (indicaciones de interpretación o ficha de estado de ánimo, ritmo, tono y volumen), selección de clip de referencia, planificación de edición de grabaciones, descripción de voces y personajes, casting y etiquetado de hablantes en bancos de voces.

Es relevante ahora porque demuestra un patrón de destilación de un modelo grande (Qwen/Qwen3.8-27B como profesor) hacia un modelo pequeño de 2B para una tarea vertical muy acotada, con resultados medidos sobre 7.087 peticiones de libros no vistos durante el entrenamiento. La licencia Apache-2.0 y el formato safetensors facilitan su integración en pipelines propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; detalles internos de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | 2.721.801.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor menciona bfloat16 como formato de referencia; no se listan cuantizaciones publicadas) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; compatible tambien con mlx-lm en Apple silicon) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ha ajustado con todos los pesos (no es un adapter LoRA). La arquitectura subyacente es la del modelo base Qwen3.5, un transformer; la model card no detalla innovaciones arquitectonicas adicionales (atención lineal, decodificación especulativa u otras) mas alla de lo que aporta el modelo base. El repositorio ocupa 5,5 GB y la carpeta en bfloat16 son 5,4 GB.

El entrenamiento se basa en destilación desde Qwen/Qwen3.8-27B como profesor, que razonaba antes de responder en los pasos mas dificiles. Se generaron 41.410 ejemplos en doce pasos, en ingles y chino, con 3 épocas. Cuando existian etiquetas humanas de atribución de hablante, estas sustituyeron a las del profesor. Los datos de pasajes provienen de ficción de dominio publico en ingles y chino, del Project Dialogism Novel Corpus, de conjuntos publicados de atribución de hablante en chino y de material de audiolibro propio del autor. No se menciona RLHF ni DPO; el ajuste se orienta a imitar las salidas del profesor y a respetar esquemas JSON.

El uso previsto es muy especifico: una sola instrucción de usuario, plantilla de chat con `enable_thinking=False`, decodificación greedy y respuesta restringida al esquema JSON de la petición (el estudio usa xgrammar para ello). Los prompts de referencia estan en el codigo fuente del proyecto (`script.py`, `director.py`, `casting.py`, `speech_edit.py`, `pipeline/tag.py`).

## Capacidades

- Division de pasajes en lineas y atribución del hablante de cada una.
- Resumen de la historia y de sus personajes.
- Direccion de interpretación por linea: indicaciones breves de como decirla o ficha estructurada de estado de animo, ritmo, tono y volumen.
- Selección del clip de referencia vocal adecuado para una linea.
- Planificación de edición de una grabación a partir de una nota.
- Descripción de voces y de personajes.
- Casting: ordenación de voces candidatas para un personaje.
- Etiquetado de frases de un audiolibro con su hablante al construir un banco de voces.
- Salida estructurada en JSON sujeta a esquema (requiere decoding restringido para un uso fiable).
- Multilingue limitado a ingles y chino.
- No soporta tool calling ni function calling generico, ni razonamiento multi-paso como asistente general; no es un modelo conversacional.

## Casos de uso

- Produccion de audiolibros automatizada: el modelo divide el texto en lineas, asigna hablantes y genera la ficha de dirección de cada linea, lo que permite alimentar un motor TTS con instrucciones de interpretación coherentes a lo largo de un capitulo.
- Preproduccion de casting: a partir de la descripción de un personaje, el modelo genera su perfil y ordena las voces del banco segun adecuación, reduciendo la revision manual antes de grabar.
- Construccion de bancos de voces: el etiquetado de frases por hablante (con una segunda pasada de refinamiento) permite montar un banco de referencias a partir de audiolibros existentes.
- Edicion asistida de grabaciones: el modelo convierte una nota del editor ("recorta la pausa del minuto 3 y sube el tono") en un plan de edición cuyas acciones son ejecutables, lo que encaja en herramientas de postproduccion de audio.
- Resumen y fichas de personajes para documentación de proyecto: util para generar material de referencia interno de una obra antes de dirigir la narración.
- Integración en un pipeline local sin GPU de gama alta: al ser un modelo de 2B en bfloat16 (unos 5,4 GB), puede ejecutarse en equipos de consumo y en Apple silicon via mlx-lm, lo que permite un estudio de audiolibros completamente local.
- Sustitucion de un modelo de 27B en produccion: reduce coste y latencia manteniendo, segun las metricas del autor, entre el 78% y el 93% de acuerdo con el profesor en la mayoria de pasos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 7.087 peticiones de libros excluidos del entrenamiento. Ambos tamanos (0.8B y 2B) vieron los mismos datos. La columna de comparación corresponde al modelo profesor (Qwen3.8-27B) cuando se indica.

| Paso | 0.8B | 2B | Comparacion |
|---|---|---|---|
| Division: lineas entrecomilladas con el hablante etiquetado por una persona | 69,8% | 79,5% | 80,6% (profesor) |
| Palabras del director: lineas que el profesor dirige son dirigidas | 80,0% | 82,8% | 91,4% (profesor contra si mismo) |
| Palabras del director: idioma y forma correctos | 99,9% | 99,9% | no disponible |
| Ficha del director: mismos niveles de animo, ritmo, tono y volumen | 53,9% | 60,5% | 62,8% (profesor contra si mismo) |
| Elección de clip: mismo clip que el profesor | 76,8% | 78,9% | no disponible |
| Planes de edición: todas las ediciones son realizables | 98,0% | 98,3% | 95,4% (profesor) |
| Resumen de historia: los personajes del profesor aparecen nombrados | 80,5% | 83,4% | no disponible |
| Perfil de casting: mismo genero que el profesor | 89,9% | 92,6% | no disponible |
| Casting: primera opción coincide con la del profesor | 80,4% | 82,5% | no disponible |
| Etiquetado de banco, pasada 2: frase dado el hablante de referencia | 89,3% | 90,6% | no disponible |
| Peticiones sin respuesta utilizable (de 7.087) | 1 | 0 | no disponible |

Advertencias del propio autor: la mayoria de filas miden acuerdo con el profesor, no con una persona; solo las filas de division y de etiquetado de banco se puntuan contra etiquetas humanas o de referencia. Las filas de division son un 89% en ingles. Los modelos no se han comparado por escucha.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16 el modelo ocupa unos 5,4 GB de pesos, por lo que se necesitan aproximadamente 6-8 GB de VRAM considerando cache de activaciones y contexto; en cuantizaciones de 8 bits o 4 bits no se han publicado pesos oficiales, pero el tamano permitiria bajar de 3 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16; A100, H100 o RTX 4090 ofrecen margen sobrado y mayor throughput. En GPUs de 6 GB seria necesario cuantizar.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas (RTX 3060 8 GB, RTX 4060 Ti, RTX 4070, RTX 4090, entre otras).
- Apple silicon: soportado mediante mlx-lm, segun el autor.
- Opciones de despliegue: transformers (libreria declarada), mlx-lm. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; al no publicarse pesos GGUF, llama.cpp y Ollama no estarian disponibles de forma directa.
- Latencia y throughput: no disponibles. La decodificacion greedy y la restriccion por esquema con xgrammar condicionan el rendimiento real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| VoiceStudio director 2B | 2,72B | no disponible | Apache-2.0 | Destilado para tareas de audiolibro (12 pasos, JSON) | Hugging Face, 359 descargas |
| VoiceStudio director 0.8B | no disponible (aprox. 0,8B por el nombre) | no disponible | no disponible en la informacion | Misma familia, menor tamano y velocidad | Hugging Face, referenciado por el autor |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | no disponible en la informacion | Modelo generalista | Hugging Face |
| Qwen/Qwen3.8-27B (profesor) | no disponible (aprox. 27B por el nombre) | no disponible | no disponible en la informacion | Profesor de destilacion, modelo grande | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de terceros de la misma categoria; las unicas comparaciones publicadas son internas (0.8B frente a 2B frente al profesor).

## Limitaciones y advertencias

- No es un asistente general: fue entrenado con los prompts propios del estudio y su utilidad fuera de ese contexto es limitada.
- Requiere una unica instruccion de usuario, plantilla de chat con `enable_thinking=False`, decodificacion greedy y salida restringida al esquema JSON de la peticion; sin decoding restringido la fiabilidad cae.
- La mayoria de metricas miden acuerdo con el modelo profesor, no calidad real percibida; no se ha evaluado por escucha.
- El acuerdo con el profesor es moderado en la ficha del director (60,5% en 2B frente a 62,8% del profesor contra si mismo), lo que sugiere variabilidad en esa tarea.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- Riesgo de alucinacion en tareas generativas como resumen de historia o descripcion de personajes, especialmente con material fuera de dominio.
- Sesgos: no se documentan sesgos especificos; al entrenarse con ficcion de dominio publico y corpus academicos, puede heredar sesgos de esos corpus y del profesor.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre calidad en produccion ni sobre el cumplimiento de los esquemas JSON en todos los casos.
- El modelo tiene 0 likes y 359 descargas, lo que indica una validacion externa muy limitada.
- No se publican pesos cuantizados oficiales ni soporte declarado para vLLM, llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zealerx/voicestudio-director-2b
- Modelo pequeno de la misma familia: https://huggingface.co/zealerx/voicestudio-director-0.8b
- Repositorio del proyecto VoiceStudio: https://github.com/xiaozealer/voicestudio
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3.8-27B
- Project Dialogism Novel Corpus: no disponible (enlace no proporcionado en la informacion)
