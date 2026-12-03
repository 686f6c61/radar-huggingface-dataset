# opsgenix-ai/kormojibi-basic-assistant-270m

## Resumen

Kormojibi basic assistant 270m es un modelo de lenguaje de pequeno tamano desarrollado por opsgenix-ai, obtenido mediante fine-tuning con LoRA de google/gemma-3-270m-it. Su proposito es muy concreto: convertir peticiones en lenguaje natural (en ingles, bengali o "banglish") sobre el perfil profesional de una persona en llamadas a herramientas (tool calls) estructuradas en JSON, como cambiar un telefono, anadir un servicio o construir un perfil a partir de un CV o una introduccion personal.

El modelo no genera paginas web ni texto libre; su tarea es la traduccion de intencion a llamadas de funcion sobre un conjunto cerrado de herramientas (`set_field`, `add_item`, `add_entry`, `ask`, `needs_full_assistant`, entre otras). Esta disenado para ejecutarse en el navegador mediante transformers.js y ONNX en formato de 8 bits, con un peso aproximado de 566 MB incluyendo el adaptador, lo que lo hace adecuado para despliegues en el cliente sin backend de inferencia.

Su relevancia actual radica en el nicho: modelos ultra pequenos especializados en function calling para dominios acotados, con soporte multilingue ingles-bengali y capacidad de ejecucion en WebGPU o WASM. Es un ejemplo de destilacion de tarea sobre una base Gemma 3 de 270M parametros, con metricas de exactitud reportadas por el autor sobre conjuntos de validacion propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text), fine-tuning LoRA sobre capas lineales |
| Parametros totales | 270M (modelo base); adaptador LoRA de 7,6 MB en 16 bits |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con fragmentos de aproximadamente 600 caracteres) |
| Tipos de cuantizacion | 8 bits (ONNX quantized); se reporta que una build de 4 bits rompia el JSON |
| Idiomas soportados | Ingles (en), bengali (bn), banglish (transliteracion) |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx_data` y `_data_1` para el adaptador), transformers.js |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-270m-it, un transformer decoder-only de la familia Gemma 3 en su variante de texto mas pequena. Sobre esa base se aplico un fine-tuning LoRA de rango 16 en todas las capas lineales, durante 3 epocas, con la funcion de perdida calculada unicamente sobre la respuesta (loss on the answer only). El adaptador resultante se empaqueta como un segundo fichero ONNX de 16 bits que el grafo suma a cada capa lineal en tiempo de inferencia.

El conjunto de entrenamiento consta de 9.723 ejemplos sinteticos en ingles, bengali y banglish sobre perfiles de profesionales bangladesies: cambios de campos, introducciones personales, fragmentos de CV reales y fragmentos de paginas de directorios profesionales. Las etiquetas fueron generadas por codigo, no por un modelo: el codigo dibujaba la persona y el cambio, y un modelo profesor solo redactaba la peticion alrededor. La separacion de pesos en dos ficheros (`model_quantized.onnx_data` con los pesos base en 8 bits y `model_quantized.onnx_data_1` con el adaptador) permite actualizar solo el adaptador cuando cambia la version, y `files.json` incluye los SHA-256 para cache por contenido.

## Capacidades

- Generacion de llamadas a herramientas (function calling) en JSON estructurado sobre un conjunto cerrado de funciones de perfil profesional.
- Construccion de perfil a partir de texto libre: nombre, titular, ubicacion, contacto, experiencia, formacion, servicios, habilidades, idiomas.
- Modificacion incremental de campos existentes (`set_field`, `update_entry`, `remove_entry`).
- Gestion de listas (`add_item`, `remove_item`) para habilidades, servicios y idiomas.
- Deteccion de peticiones fuera de alcance y derivacion mediante `needs_full_assistant` (diseno, redaccion, traduccion, contenido inseguro).
- Solicitud de informacion faltante mediante la herramienta `ask`.
- Comprension multilingue: ingles, bengali y banglish (bengali transliterado en caracteres latinos).
- Ejecucion en navegador mediante transformers.js con WebGPU o WASM.

## Casos de uso

- Asistente de perfil profesional en el navegador: el modelo recibe el perfil actual en JSON y la peticion del usuario, y devuelve las llamadas necesarias para actualizar telefono, correo, ubicacion o titular. Es adecuado porque el modelo solo propone cambios y el servidor los valida antes de aplicarlos.
- Construccion automatica de CV a partir de texto pegado: el usuario pega fragmentos de su CV o de su pagina web y el modelo genera las llamadas `add_entry` para experiencia y formacion, con soporte de troceado en bloques de unos 600 caracteres.
- Incorporacion de servicios y habilidades: un profesional anade "Child vaccination" a sus servicios o nuevas habilidades a su perfil mediante lenguaje natural en bengali o ingles.
- Edicion de contacto con validacion en servidor: el modelo extrae numeros de telefono en formato local bangladesi y los normaliza; la aplicacion debe rechazar valores que no aparezcan literalmente en la peticion o en el perfil.
- Asistente de directorio profesional para medicos y abogados: procesamiento de fragmentos de paginas de directorios para extraer datos estructurados de perfil con alta exactitud reportada (96,8% en el conjunto de validacion del autor).
- Enrutado de peticiones fuera de alcance: cuando el usuario pide diseno, redaccion o traduccion, el modelo emite `needs_full_assistant` para derivar a un asistente completo, evitando respuestas de baja calidad.
- Despliegue edge sin backend de inferencia: ejecucion en WebGPU o WASM en el navegador del usuario, con descarga unica del modelo (aproximadamente 566 MB) y cache por contenido.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 1.127 peticiones de validacion no vistas en entrenamiento. "Exactamente correcto" exige que todas las llamadas sean correctas; "hechos correctos" cuenta cada llamada individualmente.

| Conjunto | Exactamente correcto (8 bits, navegador) | Exactamente correcto (precision completa) | Hechos correctos (8 bits) |
|---|---|---|---|
| Cambios de perfil (576) | 96,2% | 95,8% | 98,4% |
| Introducciones (314) | 92,0% | 93,3% | 98,5% |
| Fragmentos de CV reales (142) | 89,4% | 91,5% | 96,9% |
| Paginas de medicos y abogados (95) | 96,8% | 96,8% | 98,9% |

Desglose por idioma (cambios / introducciones, precision completa): ingles 97,5 / 99,1; bengali 92,9 / 89,4; banglish 96,9 / 90,7. El modelo base Gemma 3 270M sin fine-tuning obtiene 0% en esta tarea.

## Requisitos de hardware

- VRAM estimada: aproximadamente 566 MB en 8 bits con adaptador; suficiente para ejecucion en navegador.
- GPU: cualquier GPU integrada o dedicada con soporte WebGPU; en su defecto, ejecucion en CPU mediante WASM.
- Cabe en GPU de consumo: si, incluidas integradas y moviles, dado el tamano reducido.
- Opciones de despliegue: transformers.js (WebGPU o WASM), ONNX Runtime; tambien puede servirse desde backend con cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kormojibi-basic-assistant-270m | 270M + LoRA | no disponible | Function calling de perfil profesional, en/bn | Gemma | Hugging Face, ONNX |
| google/gemma-3-270m-it | 270M | no disponible | Modelo generalista instruct | Gemma | Hugging Face |
| Qwen2.5-0.5B-Instruct | 500M | no disponible | Modelo generalista instruct | Apache 2.0 | Hugging Face |

La comparativa con alternativas especializadas en function calling de dominio acotado no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo propone llamadas; la aplicacion debe validar cada valor y exigir confirmacion del usuario antes de aplicar cambios.
- Riesgo de confusion en paginas web completas: un numero de pie de pagina puede tomarse como telefono del profesional, las referencias de un CV como la persona, y herramientas mencionadas en logros como habilidades.
- Cuando falta un valor junto a cambios claros, a menudo responde sin emitir la llamada `ask`.
- La build de 4 bits rompia la salida JSON en este tamano; solo se distribuye la version de 8 bits.
- Entrenado con fragmentos de aproximadamente 600 caracteres; textos largos deben trocearse en limites de linea u oracion.
- Cobertura limitada a ingles, bengali y banglish; otros idiomas no estan soportados.
- Dominio restringido a perfiles profesionales bangladesies; el rendimiento fuera de ese dominio no esta caracterizado.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de licencia de Google Gemma, que deben revisarse antes de produccion.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opsgenix-ai/kormojibi-basic-assistant-270m
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Producto Kormojibi: https://professionals.bd
- Fichero de instrucciones del sistema: https://huggingface.co/opsgenix-ai/kormojibi-basic-assistant-270m/resolve/main/system.txt
- Libreria transformers.js: https://github.com/huggingface/transformers.js
