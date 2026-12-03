# someone786/daakiya-qwen3-1.7b-v2-lora

## Resumen

Daakiya Qwen3-1.7B v2 es un adaptador LoRA (QLoRA) sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario someone786 en el contexto del QwenLocalHackathon. Su proposito es convertir mensajes desordenados de pedidos contra reembolso (cash-on-delivery) enviados por WhatsApp por clientes paquistanies —en ingles, roman urdu o una mezcla de ambos— en un objeto JSON listo para gestion de mensajeria: receptor, telefono normalizado, ciudad, area, direccion, punto de referencia, articulos, importe COD y lista de campos pendientes de solicitar.

El adaptador se entrena con QLoRA sobre una base cuantizada a 4 bits, con r=16, alpha=32, 2 epocas y learning rate 0.0002, empleando 1500 conversaciones sinteticas (60 de validacion) sin datos reales de clientes. El entrenamiento se realizo en una Tesla T4 gratuita de Kaggle en 1266 segundos, lo que demuestra que es viable afinar un modelo pequeno para una tarea de extraccion estructurada muy concreta con recursos minimos.

La relevancia practica radica en que el adaptador mejora de forma sustancial la precision de extraccion respecto al modelo base: en el conjunto en distribucion pasa de 0% a 91% de pedidos listos para reserva con todos los campos criticos exactos, y la exactitud media por campo sube del 47,9% al 98,8%. Esta pensado para ejecutarse completamente offline en un portatil con CPU, mediante la version GGUF publicada en paralelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3-1.7B) |
| Parametros totales | No disponible (adaptador LoRA; base Qwen3-1.7B con 1.700 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | Base entrenada en 4 bits (QLoRA); adaptador en safetensors; GGUF publicado aparte |
| Idiomas soportados | Ingles (en) y urdu/roman urdu (ur) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parametros. La afinacion emplea QLoRA: la base se cuantiza a 4 bits y se entrenan adaptadores de bajo rango con r=16 y alpha=32 durante 2 epocas con learning rate 0.0002, aplicando la perdida unicamente sobre las respuestas (loss on answers only), lo que concentra el aprendizaje en el JSON de salida y no en el prompt del sistema. El entrenamiento se ejecuto en una Tesla T4 de Kaggle durante 1266 segundos.

El conjunto de datos v2 consta de 1500 conversaciones sinteticas de entrenamiento y 60 de validacion, sin datos reales de clientes. La tarea esta fuertemente guiada por un prompt de sistema fijo que define el esquema JSON, las reglas de normalizacion de telefono (formato 03XXXXXXXXX, conversion de +92, 92 y 0092), la inferencia de ciudad a partir del area (por ejemplo, G-9/2 se resuelve como Islamabad, mientras que areas ambiguas como DHA Phase 2 o Bahria Town devuelven null), la interpretacion de importes en roman urdu (4.5k, dhai hazar, saadhe teen hazar) y el calculo del COD neto restando anticipos y sumando cargos de envio. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Extraccion estructurada de pedidos a JSON con un esquema fijo de nueve claves.
- Normalizacion de numeros de telefono paquistanies a 11 digitos con prefijo 03.
- Inferencia de ciudad a partir de sector o area, con rechazo explicito (null) ante areas ambiguas presentes en varias ciudades.
- Interpretacion de importes en ingles, roman urdu y formas coloquiales (4.5k, char hazar do sau, dhai hazar, saadhe teen hazar).
- Calculo del importe COD neto: suma cargos de envio y resta anticipos; devuelve 0 si el pedido esta totalmente prepagado.
- Deteccion de campos faltantes para que el vendedor sepa que debe preguntar al cliente.
- Manejo de correcciones del cliente dentro de la conversacion (usa el valor corregido).
- Comprension bilingue ingles/roman urdu en un mismo mensaje.
- Ejecucion offline en CPU mediante el GGUF publicado.

## Casos de uso

- Automatizacion de pedidos por WhatsApp: el adaptador recibe el mensaje del cliente y devuelve el JSON de reserva listo para el sistema de mensajeria, eliminando la transcripcion manual que hacen los vendedores.
- Normalizacion de telefonos en CRM: convierte formatos +92, 92 y 0092 a 03XXXXXXXXX, lo que permite deduplicar clientes y validar numeros antes de crear el envio.
- Gestion de ambiguedad geografica: cuando el cliente escribe solo "DHA Phase 2", el modelo devuelve ciudad null y lo incluye en la lista de campos faltantes, forzando una pregunta de aclaracion en lugar de asumir una ciudad incorrecta.
- Calculo de contra reembolso: interpreta importes coloquiales en roman urdu y aplica cargos de envio y anticipos, devolviendo el importe exacto que el rider debe cobrar.
- Asistente de ventas en pequenos comercios: el vendedor pega el mensaje del cliente y obtiene los datos estructurados y la lista de lo que aun falta preguntar, reduciendo errores de direccion y telefono.
- Despliegue en local sin conectividad: al ejecutarse en CPU con el GGUF, puede integrarse en un portatil de tienda o en un servidor modesto sin depender de APIs externas ni exponer datos de clientes.
- Preprocesado para pipelines logisticos: el JSON generado puede alimentar directamente un sistema de creacion de envios o una base de datos, ya que el esquema de salida es estable.

## Benchmarks y rendimiento

Resultados sobre conjuntos de test retenidos, con los mismos prompts, decodificacion greedy y base 4 bits frente a base mas adaptador (antes de exportar a GGUF):

| Conjunto de test | JSON valido | Listo para reserva | Todos los campos exactos | Exactitud media por campo |
|---|---|---|---|---|
| En distribucion (100) | 100,0% → 100,0% | 0,0% → 91,0% | 0,0% → 91,0% | 47,9% → 98,8% |
| Ciudades y redaccion no vistas (80) | 100,0% → 100,0% | 0,0% → 51,2% | 0,0% → 42,5% | 42,3% → 88,8% |
| Mensajes escritos a mano (28) | 100,0% → 100,0% | 0,0% → 71,4% | 0,0% → 71,4% | 62,9% → 94,3% |

Exactitud por campo, base → afinado:

| Campo | En distribucion (100) | Ciudades y redaccion no vistas (80) | Mensajes a mano (28) |
|---|---|---|---|
| customer_name | 94,0% → 100,0% | 85,0% → 93,8% | 89,3% → 96,4% |
| phone | 70,0% → 99,0% | 73,8% → 100,0% | 92,9% → 96,4% |
| city | 43,0% → 93,0% | 42,5% → 68,8% | 82,1% → 96,4% |
| area | 60,0% → 100,0% | 57,5% → 82,5% | 67,9% → 89,3% |
| address | 18,0% → 100,0% | 17,5% → 95,0% | 60,7% → 85,7% |
| landmark | 67,0% → 100,0% | 56,2% → 95,0% | 96,4% → 100,0% |
| items | 39,0% → 100,0% | 27,5% → 80,0% | 42,9% → 96,4% |
| cod_amount | 42,0% → 99,0% | 38,8% → 92,5% | 39,3% → 92,9% |
| payment | 46,0% → 100,0% | 23,8% → 93,8% | 57,1% → 96,4% |
| missing | 0,0% → 97,0% | 0,0% → 86,2% | 0,0% → 92,9% |

## Requisitos de hardware

- El adaptador LoRA en si ocupa unos 0,1 GB; requiere cargar el modelo base Qwen3-1.7B.
- Entrenamiento realizado en una Tesla T4 (16 GB) gratuita de Kaggle, en 1266 segundos.
- Inferencia en CPU viable segun el autor, mediante el GGUF publicado en el repo daakiya-qwen3-1.7b-v2-GGUF.
- En GPU consumer: una RTX 3060, RTX 4060 o RTX 4090 puede alojar la base de 1.700 millones en 4 bits o en cuantizaciones GGUF de 8 o 4 bits con holgura.
- Opciones de despliegue: llama.cpp u Ollama con el GGUF; vLLM o TGI con la base en precision completa o cuantizada y el adaptador PEFT cargado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Daakiya Qwen3-1.7B v2 LoRA | 1.700 M (base) + adaptador | No disponible | Extraccion de pedidos COD en ingles/roman urdu | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen3-1.7B (base) | 1.700 M | No disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Modelos generalistas de 1-3 B para extraccion JSON | 1.000-3.000 M | Variable | Extraccion estructurada generica | Variable | Hugging Face |

La comparacion con alternativas genericas no puede cuantificarse porque no se han publicado resultados de benchmarks de terceros en la informacion disponible; el propio autor advierte que los conjuntos de test sinteticos no constituyen un benchmark de produccion.

## Limitaciones y advertencias

- Los conjuntos de evaluacion son sinteticos y no representan un benchmark de produccion, tal como advierte el autor.
- El rendimiento cae de forma notable fuera de distribucion: en ciudades y redacciones no vistas, el porcentaje de pedidos listos para reserva baja al 51,2% y la exactitud de ciudad al 68,8%.
- El modelo esta disenado para un unico esquema JSON y un unico prompt de sistema; desviarse de ese prompt puede degradar la salida.
- El ambito geografico es Pakistan; las reglas de areas, telefonos y ciudades no se generalizan a otros paises.
- Solo cubre ingles y roman urdu; no se documenta soporte de otros idiomas.
- Riesgo de alucinacion en campos como direccion o nombre si el mensaje es ambiguo, aunque el prompt exige no inventar valores y devolver null.
- No se han publicado datos sobre sesgos demograficos o linguisticos.
- La licencia Apache-2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base Qwen3-1.7B.
- No se documenta el contexto maximo efectivo ni el comportamiento con conversaciones muy largas.

## Enlaces

- Adaptador LoRA: https://huggingface.co/someone786/daakiya-qwen3-1.7b-v2-lora
- Version GGUF: https://huggingface.co/someone786/daakiya-qwen3-1.7b-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Codigo, datos y evaluacion: https://github.com/mufeezhanif/daakiya
