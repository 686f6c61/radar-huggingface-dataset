# RamanaS25/polish-gemma-270m-gguf

## Resumen

Polish (Gemma 3 270M) GGUF es un modelo de 270 millones de parametros derivado de `google/gemma-3-270m-it` y ajustado mediante fine-tuning supervisado completo para una unica tarea: limpiar transcripciones de dictado. Recibe texto generado por un sistema de reconocimiento automatico del habla y devuelve la misma informacion con puntuacion y mayusculas inferidas del significado, autocorrecciones resueltas, muletillas y repeticiones eliminadas, listas numeradas cuando el hablante enumera elementos y horas, precios y porcentajes en formato escrito convencional. No responde, explica ni replica al contenido transcrito, aunque este sea una pregunta o una instruccion.

El modelo lo publica el usuario RamanaS25 en Hugging Face como cuantizacion GGUF Q8_0 de 290 MB, pensada para ejecutarse en cualquier ordenador, con un tiempo aproximado de medio segundo por dictado en CPU. Su relevancia actual radica en que demuestra que un modelo base de menos de 300 millones de parametros puede especializarse con datos sinteticos para una tarea de postprocesado de voz con alta fidelidad, sin necesidad de infraestructura de GPU y con un unico archivo distribuible.

La version 2, publicada en diciembre de 2026, mejora respecto a la primera version en exactitud de formato (76 % de coincidencia exacta frente al 48 % en 99 frases dificiles escritas a mano) y reduce a la mitad los errores en numeros. El modelo forma parte de la aplicacion de dictado lastickflow.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), no disponible el detalle de capas y dimensiones |
| Parametros totales | 268.098.176 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (unica publicada en el repositorio) |
| Idiomas soportados | Ingles, espanol, frances, aleman, portugues, italiano, neerlandes, polaco, ruso e hindi |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de los pesos de `google/gemma-3-270m-it`, obtenidos a traves de un espejo sin control de acceso, y se somete a un fine-tuning completo en fp32 durante 2 epocas con una tasa de aprendizaje de 1e-5 sobre 23.845 ejemplos, calculando la perdida unicamente sobre la respuesta. La arquitectura subyacente es la de Gemma 3 270M, un transformer decoder-only de 268 millones de parametros; no se detallan en la informacion disponible el numero de capas, la dimension del modelo ni la longitud de contexto nativa.

Los datos de entrenamiento son completamente sinteticos. Gemma 3 12B y Qwen3-4B-Instruct-2507 generaron 11.712 textos limpios (mensajes, correos, notas, enunciados breves, reflexiones largas, listas, numeros, fechas, direcciones y preguntas que no deben responderse) en los diez idiomas soportados. Posteriormente, scripts transformaron esos textos en el tipo de salida que produce un sistema de reconocimiento del habla: puntuacion eliminada, muletillas y repeticiones anadidas, detalles dichos de forma incorrecta y luego corregidos, frases reiniciadas, listas, fechas y numeros expresados oralmente. El texto limpio original actua como respuesta objetivo. La conversion a GGUF se realizo con `convert_hf_to_gguf.py` de llama.cpp (build b12061) y la cuantizacion resultante es Q8_0.

## Capacidades

- Limpieza de transcripciones de dictado: anade puntuacion, mayusculas y saltos de parrafo inferidos del significado.
- Resolucion de autocorrecciones: "Tuesday, no, Wednesday" se convierte en "Wednesday"; "fifty, sorry, fifteen" en "15".
- Eliminacion de muletillas, falsos arranques y palabras repetidas por error.
- Conversion de enumeraciones orales ("first... second...", "number one...") en listas numeradas, una por linea, cuando hay tres o mas elementos separados.
- Normalizacion de horas, precios, fechas y porcentajes a formato escrito convencional (3:30 PM, $15,000, 12.5 %).
- Respuesta restringida al texto limpio: no responde a preguntas ni ejecuta instrucciones contenidas en la transcripcion.
- Soporte de chat conversacional en formato OpenAI-like a traves del servidor de llama.cpp.
- Multilingue en diez idiomas (ingles, espanol, frances, aleman, portugues, italiano, neerlandes, polaco, ruso e hindi).
- No soporta tool calling, vision, audio ni razonamiento multi-paso como capacidades declaradas.

## Casos de uso

- Dictado en aplicaciones de productividad: el modelo actua como etapa final del pipeline ASR y devuelve texto listo para pegar en un documento o correo. Su tamano de 290 MB en Q8_0 permite integrarlo en el cliente sin depender de la nube.
- Procesamiento en local y sin conexion: al ejecutarse en CPU con aproximadamente medio segundo por dictado, encaja en portatiles, equipos de escritorio y dispositivos con recursos limitados.
- Limpieza de notas de reunion: convierte transcripciones con enumeraciones orales en listas numeradas utiles para actas y seguimiento de tareas.
- Normalizacion de importes y horarios en transcripciones financieras o de agenda: transforma "fifteen percent" en "15 %" y "three thirty" en "3:30", manteniendo intactos nombres y terminos tecnicos.
- Aplicaciones de accesibilidad: personas que dictan con muletillas o reinicios frecuentes obtienen texto legible sin que el modelo altere el contenido semantico.
- Integracion como preprocesador en pipelines de agentes de voz: el modelo garantiza que la salida sea una limpieza y no una respuesta, gracias a que su entrenamiento esta restringido a ese comportamiento.
- Despliegue como servidor llama.cpp con API compatible con OpenAI: permite conectar la aplicacion cliente mediante peticiones de chat estandar sin escribir integracion ad hoc.

## Benchmarks y rendimiento

La model card publica pruebas especificas de la tarea, comparando la version 2 (diciembre de 2026) con la version 1:

| Test | Version | Exacto | Cercano (95 % similar) | Usable |
|---|---|---|---|---|
| 99 frases dificiles escritas a mano | 2 | 76 % | 88 % | 98 % |
| 99 frases dificiles escritas a mano | 1 | 48 % | 76 % | 99 % |
| 469 pares reservados en 10 idiomas | 2 | 69 % | 94 % | 100 % |
| 469 pares reservados en 10 idiomas | 1 | 53 % | 89 % | 100 % |
| 408 pares reservados de la version 1 | 2 | 66 % | 96 % | 100 % |
| 408 pares reservados de la version 1 | 1 | 65 % | 95 % | 100 % |

"Ninguno de estos textos se utilizo en el entrenamiento" segun la model card. "Usable" indica que el control de seguridad de la aplicacion acepto la salida como formateo y no como respuesta. Las 99 frases dificiles son mayoritariamente en ingles y los 469 pares se generaron con el mismo metodo que los datos de entrenamiento de la version 2, lo que favorece ligeramente a esta. No hay resultados publicados en MMLU, HumanEval, GSM8K ni enotros benchmarks generalistas.

## Requisitos de hardware

- VRAM aproximada: no disponible de forma explicita; con un archivo GGUF Q8_0 de 290 MB la huella en memoria es del orden de cientos de megabytes, inferior a 1 GB en inferencia.
- GPU recomendadas: no se especifican; por el tamano cabe en cualquier GPU consumer (GTX 16xx, RTX 20xx en adelante) y tambien en CPU.
- Ejecucion en consumer GPU y CPU: si, disenado explicitamente para ejecutarse en cualquier ordenador.
- Latencia: aproximadamente medio segundo por dictado en CPU, segun la model card.
- Throughput: no disponible.
- Opciones de despliegue: llama.cpp (servidor con API compatible con OpenAI y formato de chat) y cualquier runtime que consuma GGUF; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la informacion disponible. El unico modelo comparable documentado es la propia version 1 del mismo modelo (revision `d93441292034ffea3cb1a6e690b2b5264f25ce1b`), que obtiene 48 % de coincidencia exacta en las 99 frases dificiles frente al 76 % de la version 2, y 53 % frente al 69 % en los 469 pares multilingues. Como alternativa estructural, `google/gemma-3-270m-it` es el modelo base, pero no esta especializado en limpieza de transcripciones y no se evaluo con estos tests.

## Limitaciones y advertencias

- "um" al inicio del texto se conserva a veces.
- Los numeros pequenos pueden permanecer en palabras ("at eight") en lugar de escribirse en cifras.
- Algunas autocorrecciones no se resuelven, especialmente en idiomas distintos del ingles.
- Pueden aparecer comas anadidas o ausentes respecto al texto real.
- Una palabra que suena a numero puede convertirse en cifra (observado en hindi).
- Aproximadamente 1 de cada 500 textos repite una frase.
- Idiomas distintos de los diez listados no fueron entrenados ni evaluados.
- El modelo nunca debe responder a preguntas o instrucciones de la transcripcion; la aplicacion debe comprobar la salida (lastickflow restaura el texto original cuando el resultado no parece un simple formateo).
- La licencia Gemma impone las restricciones de uso de la Seccion 3.2 de los Gemma Terms of Use, incluida la Gemma Prohibited Use Policy; es obligatorio revisar `GEMMA_TERMS_OF_USE.md`, `GEMMA_PROHIBITED_USE_POLICY.md` y el `NOTICE` antes de uso comercial.
- Es un modelo derivado de Gemma y debe identificarse como modificado al redistribuirse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RamanaS25/polish-gemma-270m-gguf
- Revision de la version 1: `d93441292034ffea3cb1a6e690b2b5264f25ce1b` en el mismo repositorio
- Modelo base: google/gemma-3-270m-it
- Gemma Terms of Use: https://gemma.ai/resources/terms
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited-use
- Aplicacion asociada: lastickflow (sin URL publicada en la informacion disponible)
- Articulo, paper o demo adicionales: no disponible
