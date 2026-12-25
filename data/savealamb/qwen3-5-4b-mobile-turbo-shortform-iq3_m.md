# savealamb/Qwen3.5-4B-Mobile-Turbo-Shortform-IQ3_M

## Resumen

Qwen3.5-4B-Mobile-Turbo-Shortform-IQ3_M es un ajuste fino (fine-tuning) del modelo Qwen3.5-4B de Qwen, publicado por el usuario savealamb, orientado a respuestas cortas en ingles y a la generacion de JSON compacto de un solo campo. Se distribuye como un unico archivo GGUF de 2,20 GB con la tokenizadora, la plantilla de chat y el adaptador ya fusionado, lo que permite ejecutarlo directamente en llama.cpp y en dispositivos moviles con llama.cpp y cuantizacion IQ3_M.

El modelo parte de una conversion solo-texto de Qwen3.5-4B a la que se le aplico un adaptador LoRA de rango 16 con 188.416 parametros entrenado sobre 128 peticiones sinteticas en ingles. No incorpora el codificador de vision ni la capa auxiliar de prediccion multi-token del modelo original. Su relevancia practica radica en el uso de salidas estructuradas con muy pocos tokens: en una prueba de 60 peticiones reservadas, acerto 58 frente a las 53 del modelo Mobile Turbo base, con una mejora notable en la generacion de JSON compacto exacto (19/20 frente a 14/20).

El modelo tiene 4.205.751.296 parametros en los pesos completos segun los metadatos del Hub, licencia Apache 2.0 y soporte documentado unicamente para ingles. La longitud de contexto no se especifica en la informacion disponible; en la evaluacion del autor se uso una ventana compartida de 4.096 tokens con decodificacion voraz y un limite de 20 tokens por respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B, adaptada a solo texto) |
| Parametros totales | 4.205.751.296 (pesos completos segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (4.096 tokens usados en la evaluacion del autor) |
| Tipos de cuantizacion | IQ3_M (archivo GGUF de 2,20 GB) y IQ3_S (usada en la seleccion del adaptador) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico con tokenizadora y plantilla de chat embebidas) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3.5-4B, un transformer de 4.205.751.296 parametros. La variante publicada es solo texto: omite el codificador de vision y la capa auxiliar de prediccion multi-token presentes en el modelo original. Sobre una conversion cuantizada de Qwen3.5-4B se entreno un adaptador de rango 16 con 188.416 parametros, que modifica unicamente la proyeccion de salida del ultimo bloque feed-forward. No se aplico ningun tipo de edicion de abliteracion.

El entrenamiento uso 128 peticiones sinteticas en ingles y reservo 52 adicionales para validacion. Se optimizo con AdamW y entropia cruzada sobre un subconjunto de tokens objetivo y competidores, evaluando los candidatos con redondeo IQ3_S y el vocabulario completo. La actualizacion seleccionada corresponde a la epoca 4, con tasa de aprendizaje 0,00055 y una fuerza de fusion del 45%. Tras la fusion a F16, la proyeccion se cuantizo con los pesos de calibracion originales. Los otros 377 tensores, la tokenizadora y la plantilla de chat son identicos byte a byte a los de Mobile Turbo. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles con respuestas breves y directas.
- Salida en JSON compacto de un solo campo (clave, valor y tipo correctos).
- Aritmetica basica y comprobaciones de paridad (par/impar) sobre entradas cortas.
- Tareas de copia literal y respeto de mayusculas en respuestas simples.
- Conversacion con plantilla de chat embebida y modo de razonamiento desactivable mediante `--reasoning off`.
- Decodificacion voraz recomendada (`--temp 0`) para maximizar la consistencia de la salida estructurada.
- Compatibilidad con endpoints del Hub (`endpoints_compatible`).
- No dispone de vision, audio ni capacidades multimodales en esta variante.

## Casos de uso

- Extraccion de campos en formularios: dado un texto breve en ingles, el modelo devuelve un JSON compacto con la clave y el valor solicitados, util para pipelines de extraccion de entidades sin dependencias de gramatica forzada.
- Clasificacion binaria ligera: preguntas de si/no o de paridad numerica que requieren una respuesta booleana de un solo token, adecuadas para filtros rapidos en el borde.
- Asistentes en dispositivos moviles: el archivo GGUF de 2,20 GB cabe en memoria de telefonos de gama media-alta y se ejecuta con llama.cpp, permitiendo respuestas cortas sin conexion.
- Relleno de campos en argumentos de herramientas: generacion determinista de parametros JSON para function calling en agentes locales con presupuesto de tokens muy reducido.
- Normalizacion de respuestas en tuberias de datos: conversion de texto libre a JSON de un campo para alimentar bases de datos o colas de mensajes.
- Pruebas de extraccion estructurada en CI: validacion de que un pipeline de inferencia produce JSON compacto exacto y sin derivas de formato, con la referencia de 19/20 en la evaluacion del autor.
- Juguete de aritmetica y paridad en entornos educativos: comprobaciones de paridad y operaciones elementales con respuestas de una palabra, utiles para demostraciones sin infraestructura en la nube.

## Benchmarks y rendimiento

Los datos disponibles proceden de la evaluacion del autor sobre 60 peticiones sinteticas reservadas, ejecutadas en CPU Linux con llama.cpp build 12870, hasta ocho peticiones paralelas, plantilla de chat embebida, razonamiento desactivado, decodificacion voraz, contexto compartido de 4.096 tokens y limite de 20 tokens por respuesta, sin gramaticas que restrinjan la salida.

| Medida | Mobile Turbo | Shortform |
|---|---:|---:|
| Respuestas exactas totales | 53/60 | 58/60 |
| Respuestas planas exactas | 39/40 | 39/40 |
| Aritmetica y paridad | 14/15 | 14/15 |
| Copia y mayusculas | 10/10 | 10/10 |
| Otras respuestas planas | 15/15 | 15/15 |
| JSON compacto exacto | 14/20 | 19/20 |
| JSON con clave, valor y tipo correctos | 19/20 | 20/20 |
| JSON parseable | 20/20 | 20/20 |
| Respuestas que alcanzaron el limite de tokens | 0/60 | 0/60 |

Las cinco ganancias se concentran en peticiones JSON: cuatro corrigen el formato de una respuesta ya correcta y una corrige ademas el contenido. Los dos fallos de exactitud se deben a que ambos modelos respondieron "no" a la pregunta de si 38 es par, y a que Shortform devolvio un booleano con un espacio tras la clave en otra peticion. Este conjunto no mide razonamiento general ni conversaciones largas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB para el archivo IQ3_M, mas la memoria adicional que exige el runtime (el autor indica que no se ha medido).
- GPU recomendadas: no disponible; no se documentan pruebas en GPU.
- Cabe en GPU de consumo: si, siempre que el runtime y la cuantizacion IQ3_M esten soportados; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (build 12870 en la evaluacion del autor) y runtimes compatibles con Qwen3.5 y IQ3_M; Ollama, vLLM o TGI no estan documentados para esta variante.
- Latencia y throughput: no medidos. La evaluacion del autor uso hasta ocho peticiones paralelas en CPU Linux, sin publicar tiempos.
- Consumo en movil: velocidad, memoria y bateria en telefono quedan sin medir segun el propio autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Prueba del autor (exactas) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen3.5-4B-Mobile-Turbo-Shortform-IQ3_M | 4.205.751.296 | no disponible | 58/60 | Apache 2.0 | GGUF IQ3_M, 2,20 GB |
| Qwen3.5 4B Mobile Turbo | 4.205.751.296 (base) | no disponible | 53/60 | Apache 2.0 | GGUF IQ3_M |
| Qwen/Qwen3.5-4B | no disponible | no disponible | no evaluado en la comparativa | Apache 2.0 | pesos originales en el Hub |

La comparativa se limita a las variantes documentadas en la model card. No se proporcionan datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: el ajuste se realizo sobre datos sinteticos muy reducidos (128 peticiones en ingles), por lo que no hay medicion de sesgos.
- Riesgo de alucinacion: el autor advierte explicitamente de que no se deben confiar en hechos, calculos ni valores JSON sin verificar; el modelo fallo en una comprobacion de paridad.
- Limitaciones de idioma: solo soporta ingles; no hay evaluacion en castellano ni en otros idiomas.
- Limitaciones de contexto: la ventana de contexto no esta documentada; el evaluador uso 4.096 tokens compartidos y respuestas limitadas a 20 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial; la variante es una derivacion independiente del modelo Qwen original bajo la misma licencia.
- Advertencias de produccion: la prueba de 60 peticiones no mide razonamiento general ni conversaciones largas; el runtime necesita memoria adicional mas alla del tamano del archivo; requiere un runtime que soporte Qwen3.5 e IQ3_M; la salida JSON puede ser parseable pero contener un valor incorrecto.
- El archivo GGUF publicado tiene el digest SHA-256 `5fcbbd7e51be1e56e1dbfc890f207976dec8a34304c98dcbe7239b91302501c1`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/savealamb/Qwen3.5-4B-Mobile-Turbo-Shortform-IQ3_M
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Fuente del ajuste (Qwen3.5 4B Mobile Turbo, revision 439f7a4): https://huggingface.co/savealamb/Qwen3.5-4B-mobile-turbo/tree/439f7a4c957e874fb2da9ee9e0a1fc703a792cbd
