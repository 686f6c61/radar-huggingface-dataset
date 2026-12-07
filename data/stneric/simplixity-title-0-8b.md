# stneric/simplixity-title-0.8b

## Resumen
simplixity-title-0.8b es un ajuste fino (LoRA fusionado) del modelo Qwen3.5-0.8B de Alibaba, desarrollado por stneric para una tarea muy concreta: generar titulos de conversacion de como maximo seis palabras en ingles a partir del primer mensaje de un chat. Forma parte del proyecto Simplixity, un asistente de investigacion autoalojado, y su funcion es puramente de interfaz: nombrar chats en la barra lateral de la aplicacion.

El modelo no pretende ser un asistente general. Es un modelo pequeno (873 millones de parametros) especializado en una unica plantilla de prompt, entrenado con datos sinteticos y pensado para ejecutarse localmente con latencia minima. Su relevancia practica esta en demostrar como un fine-tuning quirurgico sobre un modelo de menos de mil millones de parametros puede resolver una tarea de producto concreta con un coste computacional minimo.

La version publicada es la v4, que corrige errores de formato y vocabulario respecto a la v1 mediante limpieza manual del dataset y un entrenamiento completo con PEFT sobre CUDA. La licencia es Apache 2.0, igual que la del modelo base, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), ajuste fino LoRA fusionado sobre las capas lineales del modelo de lenguaje |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; la entrada se trunca a 1.000 caracteres y la generacion se limita a 24 tokens |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (GGUF); el repo principal contiene safetensors en bf16 |
| Idiomas soportados | en, de (entrada); salida siempre en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo separado simplixity-title-0.8b-GGUF) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-0.8B, un transformer decoder-only con torre de vision (el pipeline declarado es image-text-to-text, aunque la tarea entrenada es puramente textual). El ajuste se realizo con LoRA de rango 16, alpha 320 y dropout 0.05 sobre las mismas 186 capas lineales del modelo de lenguaje que se habian tuneado en la v1. La perdida se calcula unicamente sobre el titulo generado. El entrenamiento uso batch 1 con acumulacion de gradiente 8, learning rate 2e-5, autocast bf16 con adaptadores en fp32, y se ejecuto con PEFT y transformers 5 sobre CUDA.

Los datos son 2.057 primeros mensajes sinteticos con sus titulos, generados por Claude Haiku 5.5 a traves del prompt de titulos de Simplixity y filtrados hasta 1.874 ejemplos, de los que 1.781 se usaron para entrenamiento y 93 para validacion. En la v4 se corrigieron a mano 199 titulos de la v1 (titulos en aleman, titulos truncados y 9 casos en los que el modelo seguia instrucciones incrustadas en el mensaje). El checkpoint final es el 250, aproximadamente 1,1 epocas de una ejecucion de dos epocas; la segunda epoca empeoro los resultados. Se probaron sin mejora un learning rate de 1e-5, dropout 0.1 y DPO sobre las propias muestras que rompian reglas. La exportacion copia los pesos lineales ajustados de vuelta al checkpoint original, preservando intactos los tensores `mtp.*` y la torre de vision.

## Capacidades
- Generacion de titulos de conversacion de como maximo seis palabras en ingles a partir del primer mensaje de un chat.
- Comprension de mensajes de entrada en ingles y aleman, con salida siempre en ingles independientemente del idioma de entrada.
- Cierre automatico del bloque de pensamiento vacio de Qwen (etiquetas think), por lo que no es necesario desactivar el modo de razonamiento.
- Generacion determinista y acotada: `generation_config.json` detiene la generacion en `<|im_end|>`, de modo que `generate` de transformers termina tras el titulo.
- No soporta tool calling, function calling ni razonamiento multi-paso; no esta entrenado para ello.
- No se ha validado para generacion de texto libre, codigo, matematicas ni vision, aunque herede la torre de vision del modelo base.

## Casos de uso
- Nombrado automatico de chats en asistentes autoalojados: es el caso disenado. Se envia el primer mensaje del usuario (truncado a 1.000 caracteres) con el prompt de sistema fijo y se obtiene un titulo de seis palabras como maximo, con una latencia mediana de 0,04-0,05 segundos en una RTX 3070 Ti.
- Etiquetado de conversaciones en herramientas de soporte o CRM: dado el primer mensaje de un ticket, el modelo produce una etiqueta corta en ingles que puede usarse para agrupar o filtrar conversaciones en paneles internos.
- Generacion de asuntos para hilos de correo o mensajeria: integrado en un backend que reciba el primer mensaje, devuelve un asunto conciso y consistente en formato, util para interfaces que exigen titulos homogeneos.
- Indexacion y busqueda de historiales de chat: los titulos generados sirven como metadatos legibles para listar conversaciones en una base de datos o un buscador interno.
- Clasificacion ligera de temas en pipelines de analitica: el titulo actua como resumen de una linea que alimenta dashboards o sistemas de categorizacion sin coste de un LLM grande.
- Prototipado de funciones de interfaz en aplicaciones de investigacion: al ser un modelo de 0,8B con licencia Apache 2.0, se puede desplegar en local dentro de un producto sin dependencia de APIs externas ni costes por token.

## Benchmarks y rendimiento
Los resultados publicados corresponden a un conjunto de validacion reservado de 60 primeros mensajes (30 en aleman, 30 en ingles) con temas ausentes del entrenamiento, evaluado en Ollama 0.40 con ficheros GGUF, tres ejecuciones por configuracion.

| Metrica | v1 Q8_0 | v4 Q8_0 | v1 Q4_K_M | v4 Q4_K_M |
|---|---|---|---|---|
| Todas las reglas de formato | 77% | 91% | 84% | 91% |
| Mensajes en ingles | 86% | 94% | 90% | 93% |
| Mensajes en aleman | 68% | 88% | 78% | 89% |
| Siete palabras o mas | 10% | 3% | 6% | 3% |
| Titulo en aleman | 14% | 6% | 11% | 6% |
| Termino clave del mensaje nombrado | 81% | 88% | 86% | 88% |
| Mediana por titulo (RTX 3070 Ti) | 0,04 s | 0,05 s | 0,04 s | 0,04 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: en torno a 1 GB en Q4_K_M y 1,5-2 GB en Q8_0 para un modelo de 873 millones de parametros, mas el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor reporta una RTX 3070 Ti con latencias medianas de 0,04-0,05 segundos por titulo. Tambien cabe en CPU para uso ocasional.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, y en Apple Silicon mediante Ollama en macOS.
- Opciones de despliegue: Ollama (soporte nativo via GGUF; en macOS se puede crear desde el repo con `ollama create` y `--quantize q8_0`), llama.cpp y LM Studio mediante los ficheros GGUF, y transformers con PEFT para los safetensors. En Linux y Windows Ollama no importa safetensors, por lo que hay que usar el repo GGUF.
- Latencia y throughput: mediana de 0,04-0,05 segundos por titulo en RTX 3070 Ti con Ollama 0.40; no se han publicado cifras de throughput agregado.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| simplixity-title-0.8b (v4) | 873 M | no disponible | Titulos de chat (en/de a en) | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen3.5-0.8B (base) | 0,8 B | no disponible | Generacion general, vision | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B + prompt de titulos sin ajuste | 0,8 B | no disponible | Titulos de chat | Apache 2.0 | Hugging Face |
| Modelos de titulacion genericos de mayor tamano (p. ej. 7-8B) | 7-8 B | variable | Titulos y generacion general | variable | variable |

No se dispone de datos de benchmarks comparativos frente a alternativas en la informacion proporcionada; la comparacion con el modelo base sin ajuste no esta cuantificada en la model card.

## Limitaciones y advertencias
- Vocabulario aleman limitado: palabras que el modelo de 0,8B no conoce salen mal traducidas (el autor cita "Schweinebraten" convertido en "Grainy Beef Stew Crust"). La limpieza de datos corrigio errores de formato pero no de vocabulario.
- Aproximadamente uno de cada dieciséis mensajes en aleman sigue produciendo un titulo en aleman en lugar de en ingles.
- El modelo esta entrenado para una unica plantilla de prompt; usarlo con otro prompt o sin el mensaje de sistema predefinido degrada la calidad y el cumplimiento de formato.
- Riesgo de alucinacion en terminos clave: en torno al 12% de los titulos no nombran el termino clave del mensaje, segun la evaluacion del autor.
- La entrada se trunca a 1.000 caracteres, por lo que mensajes muy largos pueden perder el tema principal.
- No es un modelo de proposito general: no debe usarse para generacion de texto libre, codigo, matematicas ni tareas de agente, aunque herede la torre de vision del base.
- Licencia Apache 2.0 sin restricciones comerciales adicionales, pero el uso en produccion debe asumir la tasa de error de formato medida (91% de cumplimiento total de reglas en el conjunto reservado).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/stneric/simplixity-title-0.8b
- Repo GGUF: https://huggingface.co/stneric/simplixity-title-0.8b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Proyecto Simplixity: https://github.com/stneric/simplixity
