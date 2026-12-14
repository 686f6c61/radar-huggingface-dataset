# Uhama/dictai-lfm2.5-350m-gguf

## Resumen

DictAI LFM2.5-350M es un ajuste fino (fine-tune) del modelo LiquidAI/LFM2.5-350M, desarrollado por el usuario Uhama y distribuido en formato GGUF cuantizado Q4_0. Su proposito es muy concreto: formatear dictados de voz en frances sobre dispositivos locales, convirtiendo transcripciones habladas en listas con viñetas o correos electronicos estructurados, sin etiquetas HTML ni Markdown, y devolviendo siempre un JSON estricto con la clave `text`.

El modelo base es un transformer pequeno de Liquid AI (familia LFM2.5) con 354.483.968 parametros, orientado a inferencia en el borde (edge). La derivada de Uhama anade una especializacion de tarea muy estrecha: dos modos de formateo (`list` y `email`) que respetan negaciones, cifras, nombres propios, vocabulario protegido y autocorrecciones del hablante. Esta pensado para ejecutarse en telefonos Android con 6 GB de RAM y en Macs con Apple Silicon.

Su relevancia actual radica en el nicho de la dictacion on-device con privacidad: al ser un modelo de ~350M parametros cuantizado a ~219 MB, puede correr en CPU con latencia mediana de 330 ms (4 hilos) en dictados tipicos, sin enviar audio ni texto a la nube. La licencia es la LFM Open License v1.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM2.5 de Liquid AI; detalles especificos no disponibles) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card usa `n_ctx=1024` en sus mediciones de RAM) |
| Tipos de cuantizacion | Q4_0 (unico publicado en este repo) |
| Idiomas soportados | Frances (fr) |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base LiquidAI/LFM2.5-350M, un transformer de 354 millones de parametros. No se dispone de informacion detallada sobre la arquitectura interna del base (numero de capas, atencion, etc.) ni sobre el dataset de preentrenamiento original en la informacion proporcionada. La model card del derivado no documenta el proceso de ajuste fino: no se indica el numero de ejemplos de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF o DPO.

Lo que si se documenta es la validacion del ajuste: 150 casos de frances no vistos, con 150/150 salidas JSON validas, 150/150 sin fugas de HTML/Markdown, 76/76 listas con viñetas (puras y mixtas) y 74/74 correos sin asunto inventado. La cuantizacion Q4_0 esta optimizada para ARMv8.2+ con `i8mm` / KleidiAI en Android y para Metal en Apple Silicon, lo que sugiere que el objetivo de despliegue es la inferencia en el borde mas que en servidor.

## Capacidades

- Formateo de dictados en frances en modo `list`: convierte habla transcrita en listas con viñetas `• `, incluyendo mensajes mixtos que conservan prosa de introduccion y cierre alrededor de los elementos enumerados.
- Formateo de dictados en frances en modo `email`: genera correos electronicos estructurados en texto plano, incluyendo correos con listas de viñetas incrustadas.
- Salida en JSON estricto con la clave `text`, sin etiquetas HTML ni Markdown.
- Preservacion de negaciones, cifras, nombres propios, vocabulario protegido y autocorrecciones del hablante.
- No inventa asunto, destinatario ni firma en los correos generados.
- Capacidad conversacional segun los tags del Hub (tag `conversational`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Dictado en movil Android: integrado en una app de teclado o dictado, el modelo recibe la transcripcion del reconocedor de voz y devuelve una lista limpia en JSON; su tamano de ~219 MB y sus ~280 MB de RAM a `n_ctx=1024` lo hacen viable en telefonos de 6 GB.
- Redaccion de correos por voz en escritorio Mac: el modo `email` permite dictar un correo con puntos enumerados y obtener texto plano estructurado sin asunto ni firma inventados, listo para pegar en el cliente de correo.
- Notas de reunion en frances: el modo `list` con mensajes mixtos conserva la introduccion hablada y convierte los puntos enumerados en viñetas, util para actas rapidas sin postprocesado.
- Asistentes de accesibilidad: personas con movilidad reducida pueden dictar listas de tareas o correos y obtener salida formateada localmente, sin depender de servicios en la nube.
- Pipelines de privacidad: al ejecutarse en llama.cpp sobre CPU, el texto no sale del dispositivo, lo que encaja en entornos con requisitos de confidencialidad (sanidad, legal, administracion).
- Prototipado de interfaces de voz: el JSON estricto con clave `text` simplifica la integracion en apps que necesitan parsear la respuesta sin limpiar Markdown.
- Formateo por lotes de transcripciones: con 330 ms de mediana por dictado en CPU de 4 hilos, se pueden procesar lotes de transcripciones francesas en un portatil sin GPU.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si documenta una validacion propia sobre 150 casos de frances no vistos:

| Metrica | Resultado |
|---|---|
| Salidas JSON validas | 150/150 |
| Fugas de HTML/Markdown | 150/150 sin fugas |
| Listas con viñetas (puras y mixtas) | 76/76 |
| Correos sin asunto inventado | 74/74 |
| Latencia mediana CPU 4 hilos (dictados tipicos) | 330 ms |
| Latencia global (150 casos) | 450 ms |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~280 MB de RAM total a `n_ctx=1024` con la cuantizacion Q4_0 (~219 MB de pesos).
- Cabe en cualquier GPU consumer moderna y en telefonos de 6 GB de RAM; el objetivo declarado son dispositivos ARMv8.2+ con `i8mm` / KleidiAI y Apple Silicon con Metal.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos 1 GB de VRAM libre es suficiente, aunque el diseno apunta a CPU.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), y por extension los runners compatibles con GGUF (Ollama, entre otros). No se documenta soporte de vLLM ni TGI.
- Latencia: 330 ms de mediana en CPU de 4 hilos para dictados tipicos; 450 ms de media sobre los 150 casos de validacion. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DictAI LFM2.5-350M (este) | 354.483.968 | no disponible | Formateo de dictados en frances, GGUF Q4_0 | LFM Open License v1.0 | Hugging Face (repo Uhama) |
| LiquidAI/LFM2.5-350M (base) | 354.483.968 | no disponible | Modelo generalista de Liquid AI | LFM Open License v1.0 | Hugging Face |
| Alternativas de formateo de dictado | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en frances: no se documenta soporte de otros idiomas, y el tag de idioma del Hub es solo `fr`.
- Tarea muy estrecha: solo formatea dictados en modo `list` o `email`; no es un modelo generalista de conversacion, codigo ni matematicas.
- Riesgo de alucinacion: aunque la validacion reporta 74/74 correos sin asunto inventado, no se documentan tasas de error en produccion ni sobre dominios distintos al de validacion.
- La validacion (150 casos) es interna del autor y no ha sido replicada de forma independiente.
- Licencia LFM Open License v1.0: es una licencia "other" que puede imponer restricciones al uso comercial; conviene revisar el texto completo en el enlace del modelo base antes de desplegar en produccion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Solo se publica la cuantizacion Q4_0; no hay variantes Q5, Q8 ni FP16 en este repositorio.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a acentos, ruido o errores del reconocedor de voz.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Uhama/dictai-lfm2.5-350m-gguf
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM2.5-350M
