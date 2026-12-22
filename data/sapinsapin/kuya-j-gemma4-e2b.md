# sapinsapin/kuya-j-gemma4-e2b

## Resumen

Kuya J (v3 y v4) es un ajuste fino mediante LoRA de `google/gemma-4-E2B-it`, desarrollado por el usuario sapinsapin para el proyecto Kuya J de BetterGov.ph. Se trata de un asistente offline para servicios publicos de Filipinas que responde en tagalo, cebuano, waray y otras lenguas filipinas a preguntas sobre tramites, tarifas y contactos oficiales, sin necesidad de conexion a internet.

El modelo no almacena hechos: su tarea es buscar en registros publicos con palabras clave en ingles y redactar la respuesta en el idioma del usuario utilizando unicamente lo recuperado, cerrando con la fuente. La aplicacion inyecta los registros en tiempo de respuesta y verifica importes, fechas y nombres antes de mostrar la contestacion. El ajuste se aplica solo al modelo de lenguaje; las torres de vision y audio del modelo base permanecen sin cambios.

La relevancia actual radica en su enfoque de despliegue en dispositivo (on-device) para lenguas de bajos recursos: se distribuye en formato LiteRT-LM int4 (3,0 GB) para Android y en GGUF Q4_K_M (3,4 GB) para llama.cpp, con un rendimiento medido de 28 tokens por segundo en la GPU de un Snapdragon 8 Elite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen) del modelo base Gemma 4 E2B, con adaptador LoRA (rango 16) sobre el modelo de lenguaje |
| Parametros totales | No disponible (el modelo base tiene aproximadamente 2B de parametros efectivos; el recuento del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 (LiteRT-LM), Q4_K_M (GGUF); el autor menciona tambien exportaciones per-channel 4-bit y 2-bit del base |
| Idiomas soportados | en, tl, ceb, ilo, hil, war, pam, bcl |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT), GGUF, LiteRT-LM (.litertlm) |
| Modelo base | google/gemma-4-E2B-it |
| Libreria | peft |
| Tamano del repositorio | 16,1 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un transformer multimodal de aproximadamente 2B de parametros efectivos que acepta texto e imagen. Sobre el se aplica un adaptador LoRA de rango 16 unicamente en el modelo de lenguaje; los componentes de vision y audio no se modifican. El adaptador resultante ocupa 97 MB y es el unico peso entrenado, a partir del cual se reconstruyen las exportaciones GGUF y LiteRT-LM.

El entrenamiento se realizo con datos sinteticos generados por un modelo profesor (`gemma-4-31b-it`) a partir de registros oficiales y posteriormente filtrados. La version v3 uso 1.187 ejemplos en 8 lenguas filipinas e ingles. La version v4 (18 de diciembre de 2026) se entreno con 5.330 ejemplos nuevos (3.208 en cebuano, 2.122 en tagalo, mas 832 conservados de v3), con preguntas verificadas contra el buscador de la propia aplicacion e incorporando 961 ejemplos de seguimiento en formato de herramienta (tool calling) y filas sin registro. Tambien se realizo el mismo entrenamiento sobre `aisingapore/Gemma-SEA-LION-v5-E2B`, con resultados equivalentes en hechos pero un desliz mas en tagalo, por lo que se mantuvo el base de Gemma.

La exportacion a LiteRT-LM se rehizo el 28 de noviembre de 2026 activando operaciones fusionadas para GPU (`--apply_gpu_composites=True`) y dos tamanos de prefijo (`--prefill_lengths=128,1024`), lo que mejoro el rendimiento en telefono de 21 a 28 tokens por segundo.

## Capacidades

- Generacion de texto conversacional en 8 lenguas filipinas e ingles.
- Busqueda en una base de conocimiento mediante llamada a herramienta (`search_kb`) con palabras clave en ingles.
- Redaccion de respuestas restringidas a la informacion recuperada, con cita de la fuente al final.
- Soporte de tool calling y de turnos de seguimiento en formato de herramienta (961 ejemplos en v4).
- Capacidad multimodal heredada del base (entrada de imagen), aunque el ajuste no modifica las torres de vision ni de audio.
- Razonamiento multi-turno en conversaciones largas (evaluado en conjuntos de 48 y 65 turnos).
- Ejecucion offline en dispositivo movil sin conexion a internet.

## Casos de uso

- Atencion ciudadana offline sobre tramites publicos: la aplicacion inyecta registros oficiales fechados y el modelo responde en el idioma del usuario con la fuente citada, lo que permite consultar tarifas o telefonos sin cobertura.
- Asistente en movil para zonas con conectividad limitada: al ejecutarse en LiteRT-LM int4 sobre GPU de telefono (28 tokens/s, primera palabra en 1,5 s), es viable en escenarios rurales o de emergencia.
- Busqueda multilingue en registros: el modelo traduce la intencion del usuario a palabras clave en ingles para consultar el indice y devuelve la respuesta en tagalo, cebuano, waray, ilocano, hiligaynon, pampango o bikol.
- Evaluacion y filtrado de respuestas verificables: al limitar la respuesta a lo recuperado y cerrar con la fuente, encaja en flujos donde la aplicacion valida importes, fechas y nombres antes de mostrar la salida.
- Integracion en pipelines de llama.cpp/Ollama: la version GGUF Q4_K_M (3,4 GB) permite servir el modelo en equipos de escritorio o servidores ligeros para pruebas y evaluaciones automaticas.
- Civic tech y ONG: permite desplegar asistentes de servicios publicos en lenguas de bajos recursos sin depender de APIs en la nube ni de costes por token.
- Investigacion en lenguas filipinas de bajos recursos: el adaptador LoRA (97 MB) y el dataset sintetico permiten reproducir y extender el ajuste a otras lenguas o dominios administrativos.

## Benchmarks y rendimiento

| Metrica | v3 | v4 |
|---|---|---|
| Conjunto cebuano de 48 turnos (codigo de la app) | 36/48 | 47/48 |
| Conjunto de 65 turnos (mismo procedimiento) | 56/65 | 58/65 |
| Rechazos con registro encontrado (Spark, 43 turnos) | 16% | 0% |
| Respuestas en cebuano con tagalo (Spark) | 6% | 0% |
| Ejemplos de seguimiento en formato de herramienta | 0 | 961 |
| Preguntas de prueba en las que busca cuando debe | 122/126 (base Gemma 4 E2B: 40) | No disponible |

Rendimiento en dispositivo (Snapdragon 8 Elite, GPU):

| Version | Tokens/s | Primera palabra | Respuesta completa |
|---|---|---|---|
| Primera exportacion LiteRT-LM | 21 | 2,3 s | 5,2 s |
| Exportacion actual | 28 | 1,5 s | 3,8 s |
| Gemma 4 E2B original de Google | 43 | 1,3 s | 3,2 s |

## Requisitos de hardware

- VRAM/RAM estimada: 3,0 GB para el paquete LiteRT-LM int4 y 3,4 GB para el GGUF Q4_K_M; el adaptador PEFT aislado ocupa 97 MB.
- GPU recomendadas: Snapdragon 8 Elite y Snapdragon 8 Gen 3 (GPU integrada) para el despliegue movil; en escritorio, cualquier GPU con al menos 4 GB de VRAM para el GGUF Q4_K_M.
- Cabe en GPU de consumo: si, con cuantizacion Q4_K_M o int4; no se han publicado mediciones para GPU de escritorio.
- Opciones de despliegue: LiteRT-LM 0.20.0 o superior (Android), llama.cpp, Ollama y LM Studio con el GGUF; PEFT para recargar el adaptador sobre el base.
- Latencia y throughput: 28 tokens/s, primera palabra en 1,5 s y respuesta completa en 3,8 s (medianas sobre 40 preguntas de historial, Snapdragon 8 Elite con GPU). En LiteRT-LM 0.18.1 la GPU no compila las operaciones fusionadas y cae a CPU, con unos 9 s hasta la primera palabra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuya J v4 (este modelo) | ~2B efectivos (base Gemma 4 E2B) | No disponible | 47/48 en cebuano, 58/65 en conjunto de 65 turnos | gemma | Hugging Face (adaptador, GGUF, LiteRT-LM) |
| google/gemma-4-E2B-it | ~2B efectivos | No disponible | 40/126 busquedas correctas frente a 122/126 del ajuste | gemma | Hugging Face |
| aisingapore/Gemma-SEA-LION-v5-E2B | ~2B efectivos | No disponible | Equivalente en hechos al ajuste, con un desliz mas en tagalo | No disponible | Hugging Face |

## Limitaciones y advertencias

- v4 llama a `search_kb` en todos los mensajes; el enrutado de saludos y charla trivial debe gestionarlo la aplicacion.
- Preguntas fuera del dominio entrenado ("Sino si Jose Rizal?", "CENOMAR") se respondieron con seguridad pero de forma incorrecta; no se entrenaron filas de historial.
- Sin limite de tokens de salida se registro una respuesta de 55 s sin producir salida.
- "Kinsa ang presidente karon?" fue rechazada en las pruebas de v4.
- La aplicacion todavia no descarga v4; los archivos estan publicados para pruebas.
- El archivo LiteRT-LM requiere LiteRT-LM 0.20.0 o superior; con versiones anteriores el rendimiento cae drasticamente.
- La brecha de rendimiento frente al archivo original de Google (28 frente a 43 tokens/s) se debe a que el exportador publico no reproduce la cuantizacion de 2 bits con checkpoint QAT ni la memoria de conversacion de 8 bits.
- Una exportacion per-channel 4-bit resulto mas rapida (32 tokens/s) pero rompio la capacidad de busqueda del modelo, por lo que se descarto.
- El modelo no almacena conocimiento factual: fuera del flujo de recuperacion con registros inyectados, las respuestas no son fiables.
- Licencia `gemma`: deben revisarse sus terminos de uso comercial antes de desplegar en produccion.
- La cuantizacion GGUF es solo de texto; la entrada de imagen no esta disponible en esa ruta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sapinsapin/kuya-j-gemma4-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de destilacion: https://huggingface.co/datasets/sapinsapin/kuya-j-distill
- Repositorio de la aplicacion Kuya J: https://github.com/mr-jones123/kuya-j
- Documentacion de la version v4: https://github.com/mr-jones123/kuya-j/blob/main/docs/model-v4.md
- BetterGov.ph: https://bettergov.ph
- Primera exportacion LiteRT-LM (commit 5bdb83c): https://huggingface.co/sapinsapin/kuya-j-gemma4-e2b/blob/5bdb83c76778846d013704b17f95cef3fe72f25e/kuyaj-v3.litertlm
- Modelo comparable SEA-LION: https://huggingface.co/aisingapore/Gemma-SEA-LION-v5-E2B
