# savealamb/Qwen3.5-0.8B-Abliterated-Rapid-Shortform-Q4_K_M

## Resumen

Qwen3.5-0.8B-Abliterated-Rapid-Shortform-Q4_K_M es un fine-tune derivado de Qwen/Qwen3.5-0.8B, publicado por el usuario savealamb en formato GGUF y cuantizado a Q4_K_M. El modelo parte de la variante "Abliterated Rapid", a la que se ha aplicado una edicion de pesos heredada sobre los embeddings compartidos y las salidas de atencion y feed-forward. El objetivo concreto del ajuste es generar respuestas muy breves en ingles: una sola palabra, un numero o un objeto JSON compacto.

El problema que aborda es la salida no controlada de modelos pequenos en tareas de extraccion y formato estructurado. Mediante un adaptador LoRA de rango 16 que modifica solo la proyeccion de salida del ultimo bloque feed-forward, el autor incrementa la conformidad con formatos JSON compactos frente al checkpoint previo. El resultado es un GGUF autocontenido de 534,7 MB con tokenizer y plantilla de chat integrados, orientado a ejecucion local en movil y entornos con recursos limitados.

Su relevancia actual es acotada pero especifica: es un ejemplo de pipeline de fine-tuning minimo (256 pares sinteticos, seleccion de checkpoint por validacion) sobre un modelo de menos de mil millones de parametros. No se trata de un modelo de proposito general, sino de una herramienta de salida estructurada corta para uso en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.5 (pesos derivados de Qwen/Qwen3.5-0.8B); texto unicamente, sin codificador de vision ni capa auxiliar de prediccion multi-token |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | No especificada en la model card; el autor evalua con 2.048 y 4.096 tokens segun la prueba |
| Tipos de cuantizacion | Q4_K_M (incluye una matriz del ultimo feed-forward en Q6_K) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF para llama.cpp |

## Arquitectura y entrenamiento

La arquitectura base es la de Qwen3.5-0.8B, un transformer de alrededor de 752 millones de parametros en esta derivacion. Este archivo es solo de texto: elimina el codificador de vision y la capa auxiliar de prediccion multi-token presentes en el modelo original. El checkpoint heredado del que parte ya incluia una edicion sobre los embeddings compartidos y las proyecciones de atencion y feed-forward (la citada "abliteracion"), que no se ha revertido.

El ajuste se realizo sobre 256 pares sinteticos de prompt y respuesta en ingles con el modo de razonamiento desactivado. Se entreno un adaptador LoRA de rango 16 con 73.728 parametros entrenables aplicado unicamente a la proyeccion de salida del ultimo bloque feed-forward, con AdamW y tasa de aprendizaje de 0,0015, usando entropia cruzada sobre vocabulario completo mas una penalizacion sobre grandes cambios de activacion. Se evaluaron tres intensidades de fusion por epoca sobre 64 prompts de validacion y se selecciono la epoca 2 de 5 con una intensidad del 65 %. La fusion se hizo en float32, se redondeo a bfloat16 y se cuantizo a Q6_K dentro del empaquetado Q4_K_M; los 283 tensores restantes y el tokenizer son identicos byte a byte al checkpoint "Rapid".

## Capacidades

- Generacion de texto breve en ingles orientada a respuestas de una palabra, un numero o un objeto JSON compacto.
- Produccion de JSON compacto con clave y tipo de valor especificados en la peticion.
- Tareas acotadas de extraccion (por ejemplo, extraer una cadena de un listado de opciones).
- Operaciones aritmeticas basicas, aunque con fiabilidad limitada.
- Transformaciones de texto cortas: cambios de mayusculas y minusculas, copia de palabras, seleccion de palabras.
- Generacion conformada con plantilla de chat integrada y modo think desactivable (etiquetas think).
- Soporte de structured output limitado a los formatos que ha visto en entrenamiento; no garantiza esquemas JSON arbitrarios.
- No tiene capacidades de vision, audio ni tool calling documentadas.

## Casos de uso

- Extraccion de un campo concreto de un texto controlado: el modelo devuelve un JSON de una sola clave, como `{"item":"mango"}`, lo que permite encadenarlo a un parser en un pipeline local sin servidor intermedio.
- Clasificacion de etiqueta unica en dispositivo: pidiendo una unica palabra o valor booleano, el modelo puede resolver tareas de enrutamiento simple en una aplicacion movil sin conexion, siempre que el esquema este fijado en el prompt.
- Relleno de formularios en local: para campos con tipo conocido (cadena, numero, booleano), la variante "Shortform" reduce la prosa sobrante que rompe los parsers, segun la evaluacion del autor (19/24 respuestas exactas en JSON frente a 6/24 del checkpoint previo).
- Verificacion y transformacion de cadenas: tareas como normalizar mayusculas o copiar una palabra concreta, utiles como paso intermedio en procesos batch de saneamiento de datos de bajo coste computacional.
- Prueba de concepto de fine-tuning minimo: sirve de referencia para quien quiera reproducir un ajuste LoRA sobre un modelo de menos de mil millones de parametros y validar si mejora el formato de salida antes de escalar a un modelo mayor.
- Automatizacion de respuestas cortas en agentes ligeros: puede actuar como eslabon de una cadena donde otro componente decodifica la respuesta JSON, dado que en la prueba con un solo request el 24/24 de las respuestas JSON resulto parseable.

## Benchmarks y rendimiento

El autor publica una evaluacion propia sobre 84 prompts sinteticos en ingles, retenidos fuera del entrenamiento y de la seleccion de checkpoint. Las pruebas se ejecutaron en llama.cpp build 12870 sobre CPU Linux, con plantilla de chat integrada, think desactivado, decodificacion voraz, limite de 20 tokens y salida sin restricciones. En la primera ejecucion se usaron 16 peticiones en paralelo con contexto de 4.096 tokens compartido; en la segunda, un unico request con contexto de 2.048 tokens.

| Medida | Rapid Q4_K_M | Rapid Shortform Q4_K_M (16 en paralelo) | Rapid Shortform Q4_K_M (1 request) |
|---|---:|---:|---:|
| Respuestas exactas totales | 47/84 | 61/84 | 60/84 |
| Respuestas exactas en texto plano | 41/60 | 42/60 | 41/60 |
| JSON compacto exacto | 6/24 | 19/24 | 19/24 |
| JSON con clave, valor y tipo correctos | 13/24 | 19/24 | 19/24 |
| JSON parseable | 19/24 | 24/24 | 24/24 |
| Respuestas que agotan el limite de tokens | 0/84 | 2/84 | 1/84 |
| Comprobaciones basicas | 4/4 | 2/4 | 2/4 |

Desglose por conjunto exacto (16 en paralelo):

| Conjunto | Rapid Q4_K_M | Rapid Shortform Q4_K_M |
|---|---:|---:|
| Conjunto shortform | 15/32 | 26/32 |
| ↳ JSON compacto | 3/16 | 12/16 |
| ↳ Respuestas planas | 12/16 | 14/16 |
| Conjunto separado de respuesta corta | 20/32 | 21/32 |
| Redaccion distinta | 8/16 | 12/16 |
| ↳ JSON compacto | 3/8 | 7/8 |
| ↳ Respuestas planas | 5/8 | 5/8 |
| Comprobaciones basicas | 4/4 | 2/4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). El propio autor advierte que esta prueba sintetica no mide razonamiento general, chat multi-turno, contexto largo ni esquemas JSON arbitrarios, y que la velocidad en telefono, el consumo de memoria y la bateria no se han probado.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 534,7 MB en disco; con KV cache y overhead de runtime se puede mantener comodamente por debajo de 1,5 GB de memoria en CPU o en GPU integrada.
- GPU recomendadas: al ser un modelo de menos de mil millones de parametros y cuantizacion de 4 bits, funciona en practicamente cualquier GPU; no requiere A100 ni H100. Una RTX 4060 o anterior de gama media es sobrada para lotes grandes.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna; tambien en ejecucion puramente en CPU, que es el escenario evaluado por el autor.
- Opciones de despliegue: llama.cpp (build 12870 es la referencia de las pruebas), llama-cli, y cualquier runtime GGUF compatible con Qwen3.5 que permita seleccionar plantilla de chat y desactivar el modo think. vLLM, Ollama y TGI no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El autor no reporta tiempos de ejecucion ni tokens por segundo, ni en CPU ni en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Formato | Observaciones |
|---|---:|---|---|---|
| Qwen3.5-0.8B-Abliterated-Rapid-Shortform-Q4_K_M | 752,4 M | Apache 2.0 | GGUF Q4_K_M | Fine-tune en 256 pares; 61/84 exactas en la prueba del autor con 16 peticiones en paralelo |
| Qwen3.5-0.8B-Abliterated-Rapid Q4_K_M (checkpoint previo) | 752,4 M | Apache 2.0 | GGUF Q4_K_M | 47/84 exactas en la misma prueba; 6/24 en JSON compacto exacto |
| Qwen/Qwen3.5-0.8B (base original) | 0,8 B | Apache 2.0 (segun la model card del autor) | no disponible en la informacion | Modelo base completo, incluye vision; rendimiento en esta prueba no disponible |

La informacion adicional sobre otros modelos comparables (del mismo tamano o de la misma tarea de salida estructurada) no esta disponible en la documentacion proporcionada.

## Limitaciones y advertencias

- La edicion de pesos heredada del checkpoint "abliterated" puede debilitar salvaguardas: el propio autor advierte que el modelo puede producir texto inseguro, respuestas incorrectas y JSON malformado.
- Riesgo de alucinacion y de errores factuales: en la prueba de un solo request el modelo devolvio "Copper" cuando se le pidio copiar "copper" y respondio 48 a 7 x 6.
- Inconsistencia entre configuraciones: en una prueba posterior con llama-cli el mismo prompt aritmetico devolvio 42, lo que indica sensibilidad al entorno y al limite de tokens.
- Idiomas: solo ingles. Solicitudes en castellano u otros idiomas no estan cubiertas ni evaluadas.
- Contexto: la model card no fija una longitud de contexto oficial; se ha probado con 2.048 y 4.096 tokens, y el comportamiento mas alla de esos valores no esta documentado.
- JSON con errores: aunque el 24/24 de las respuestas JSON fueron parseables en la prueba con un solo request, cinco contenian errores de mayusculas, clave, valor o comparacion booleana. Un JSON parseable no garantiza contenido correcto.
- Rareza y maintenimiento: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fecha de creacion 2026-12-21; no hay evidencia de adopcion comunitaria ni de mantenimiento a largo plazo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propio autor indica que el modelo es un derivado independiente que incorpora ediciones de pesos y no cuenta con la bendicion explicita del equipo Qwen.
- Produccion: no se recomienda pasar la salida a otro programa sin validacion previa, segun la advertencia del autor; no es apto para tareas conversacionales, razonamiento general ni esquemas JSON arbitrarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/savealamb/Qwen3.5-0.8B-Abliterated-Rapid-Shortform-Q4_K_M
- Checkpoint previo (Rapid Abliterated): https://huggingface.co/savealamb/Qwen3.5-0.8B-Q4_K_M-Abliterated-rapid/tree/ff4bd6ee89b757d1db570b7d82db30acc9609b6c
- Modelo base (Qwen3.5-0.8B): https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Digest SHA-256 del GGUF: 85dfe0a2a41653984b30b11734d695775409c1986ac78743f961dff313df14db (documentado en la model card)
