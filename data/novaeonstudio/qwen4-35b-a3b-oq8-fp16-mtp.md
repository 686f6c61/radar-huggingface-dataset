# NovaeonStudio/Qwen4-35B-A3B-oQ8-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ8-fp16-mtp es una cuantizacion comunitaria en 8 bits (formato oQ8) del modelo Qwen/Qwen4-35B-A3B, publicada por NovaeonStudio y optimizada para Apple Silicon mediante la libreria MLX y el servidor oMLX. Se trata de un modelo MoE multimodal de 35.000 millones de parametros totales con 3.000 millones activos, mas una tabla de embeddings n-gram de 20.000 millones y una cabeza MTP de 2.000 millones, disenado para entrada de texto e imagen y salida de texto.

La relevancia de esta build reside en que conserva la cabeza MTP nativa y el codificador de vision tras la cuantizacion, y viene acompanada de ajustes de servicio medidos sobre los propios pesos: evaluacion interna de agente de 40/43, test de tool calling con 247/255 episodios y configuracion recomendada de muestreo y razonamiento. Es una opcion practica para desplegar en local un modelo de contexto largo (1.048.576 tokens nativos; el autor sirve 262.144) con function calling y vision en equipos Apple de gran memoria.

No es un lanzamiento oficial de Qwen ni ha sido revisado por el equipo de Alibaba; se distribuye bajo licencia Apache 2.0 con un tamanio en disco de 62,95 GB repartido en 13 shards safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaNet y atencion dispersa (segun model card base), 40 capas |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones, MoE A3B) |
| Longitud de contexto | 1.048.576 nativo (modelo base); el autor sirve 262.144 y no ha probado longitudes cercanas |
| Tipos de cuantizacion | oQ8 afine 8 bits, group size 64 por defecto (32/128 por capa), float16, MTP conservada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (13 shards MLX), cuantizacion oQ8 |

Componentes adicionales: tabla de embeddings n-gram de 20B y cabeza MTP de 2B (20B n-gram, 2B MTP), tamano en disco 62,95 GB; carga en oMLX 37,55 GB con la tabla n-gram mapeada desde SSD.

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE (mixture of experts) que combina Gated DeltaNet con atencion dispersa en 40 capas. Para el calculo por token solo se activan 3B de los 35B parametros, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamano total. Ademas integra dos modulos especiales: una tabla de embeddings n-gram de 20B parametros (preservada tras la cuantizacion) y una cabeza MTP (multi-token prediction) de 2B, que permite generar varios tokens a la vez y acelerar la decodificacion.

La cuantizacion comunitaria oQ8 se ha aplicado en 8 bits afine con group size 64 por defecto (y grupos de 32/128 segun la capa) manteniendo la cabeza MTP nativa y el codificador de vision. Segun el autor, con MTP activo la generacion de codigo es aproximadamente un 23 % mas rapida (124 vs 101 tokens/s en un run limpio con MTP desactivado). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (thinking mode) controlable via `reasoning_effort` (low, high, off/none según la mapeado de oMLX 0.8.5).
- Entrada de imagen (vision) y salida de texto; pipeline image-text-to-text.
- Tool calling / function calling: el autor reporta 247/255 episodios (96,9 %) en un test de 51 casos x 5 runs con 26 herramientas.
- Llamadas a herramientas en paralelo y anidadas: 120/120 en ejecuciones de caso limite con thinking en nivel low.
- Soporte de agentes y razonamiento multi-turno (modo agente de oMLX).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Aceleracion de decodificacion mediante MTP (probabilidad de acierto no especificada).
- Ajuste de muestreo recomendado: temperature 1.0, top_p 0.95, top_k 20, sin penalizaciones.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo (ventana nativa de 1.048.576 tokens, servida a 262.144) que permiten mantener historial extenso sin resumir. El servidor soporta `max_concurrent_requests` 8 con `chunked_prefill`.
- Agentes con herramientas y flujos multi-paso: el modelo alcanza 120/120 en llamadas paralelas con thinking low y 40/43 en el gate interno de agente, adecuado para automatizar ordenacion, clasificacion y pequeñas decisiones repetitivas.
- Generacion de codigo en local sobre Apple Silicon: con MTP activo produce unos 124 tok/s en una peticion limpia, lo que permite asistencia de programacion interactiva sin conexion a la nube.
- Analisis de imagenes con texto: al conservar el codificador de vision, puede usarse para extraer informacion de capturas, documentos o fotografias en pipelines documentales con salida de texto estructurada.
- Automatizacion de tareas de ofimatica y CRM: el test de tool calling incluye herramientas de archivos, shell, web, memoria, mensajes, calendario y CRM, convalidacion de esquema de argumentos.
- Prototipado de pipelines de agentes en equipos M5 Max 128 GB antes de migrar a servidores: permite validar prompts, muestreo y configuracion de tool calling con los mismos pesos y cuantizacion.
- Procesamiento de documentos de larga extension (hasta 262.144 tokens servidos) para extraccion y resumen, aunque el autor advierte que no ha probado longitudes cercanas a ese limite.

## Benchmarks y rendimiento

Resultados internos del autor (no son benchmarks publicos estandar). Tabla de tool calling (51 casos x 5 runs = 255 episodios, 26 herramientas):

| Build y ajuste | Total | Por run (min-max) | Paralelo | Anidado | Loops | Sin herramienta necesaria |
|---|---|---|---|---|---|---|
| Este build, thinking low | 96,9 % (247/255) | 96,1-98,0 % | 69/70 | 60/60 | 40/40 | 28/30 |
| Este build, thinking high | 96,9 % (247/255) | 96,1-98,0 % | 70/70 | 58/60 | 39/40 | 30/30 |
| Este build, thinking off | 95,3 % (243/255) | 94,1-96,1 % | 66/70 | 58/60 | 40/40 | 29/30 |
| mlx-community oQ8e, thinking low | 96,1 % (245/255) | 92,2-98,0 % | 68/70 | 60/60 | 38/40 | 29/30 |
| mlx-community oQ8e, thinking off | 94,5 % (241/255) | 90,2-96,1 % | 64/70 | 59/60 | 39/40 | 29/30 |

Otros datos reportados:

| Metrica | Valor |
|---|---|
| Gate interno de agente | 40/43 (tool calling 11/11) |
| Llamadas paralelas con thinking low | 120/120 |
| Llamadas paralelas con thinking off | 98-102/120 |
| Llamadas paralelas con system prompt de "parallel tools" | 82/120 |
| Velocidad de codigo con MTP (una peticion) | 124 tok/s (MTP on) vs 101 tok/s (MTP off) |
| Total con 8 peticiones en paralelo | 251 tok/s (MTP off) vs 215 tok/s (MTP on, run limpio) |
| Velocidad 8 peticiones sin MTP vs con MTP | 251 vs 215 tok/s totales |
| Prefill con tabla n-gram en RAM | 9-12 % mas rapido, coste de 22,5 GB extra |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon; el autor solo ha probado con oMLX 0.8.5 en Apple M5 Max de 128 GB.
- Tamanio en disco: 62,95 GB en 13 shards safetensors.
- Memoria cargada: 37,55 GB en oMLX con la tabla n-gram mapeada desde SSD; si la tabla n-gram se carga en RAM, anade 22,5 GB.
- Cabe en equipos Apple con >= 64 GB (no verificado por el autor mas alla de su M5 Max 128 GB); no cabe en GPU de consumo tipo RTX 4090 de 24 GB por el volumen total.
- Opciones de despliegue: libreria MLX y servidor oMLX (unico probado por el autor, con `trust_remote_code` true); no se proporcionan instrucciones para vLLM, llama.cpp, Ollama ni TGI en esta build.
- Latencia/throughput estimados (M5 Max 128 GB): ~124 tok/s por peticion de codigo con MTP on, ~101 tok/s con MTP off; ~251 tok/s totales con 8 peticiones en paralelo (MTP off) frente a ~215 tok/s (MTP on).
- Configuracion de servidor recomendada: `max_concurrent_requests` 8, `concurrent_priority` balanced, `chunked_prefill` on.
- Profundidad de MTP: adaptativa (por defecto); profundidad fija 1 equivalente, profundidad fija 2 peor con 8 peticiones.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8-fp16-mtp (este build) | 35B / 3B (mas 20B n-gram, 2B MTP) | 1.048.576 nativo (servido 262.144) | 96,9 % thinking low, 95,3 % off | Apache 2.0 | Hugging Face (NovaeonStudio), oMLX |
| mlx-community oQ8e (mismo base) | 35B / 3B | igual que base | 96,1 % low, 94,5 % off | Apache 2.0 (derivada) | Hugging Face (mlx-community) |
| Qwen/Qwen4-35B-A3B (original) | 35B / 3B | 1.048.576 | no disponible en la informacion | Apache 2.0 | Hugging Face (Qwen) |
| Otras alternativas (modelos MoE de ~35B) | no disponible | no disponible | no disponible | no disponible | no disponible |

Diferencias clave entre este build y el oQ8e de mlx-community: el autor senala que el suyo conserva la cabeza MTP de forma explicita y reporta ventaja en velocidad de codigo, mientras que el oQ8e fue mas rapido en la prueba de velocidad general del autor y mejor en paralelo con thinking off (112/120 frente a 98-102/120). En tool calling con thinking low ambos estan dentro de la variacion entre runs.

## Limitaciones y advertencias

- No es una publicacion oficial de Qwen: es una cuantizacion comunitaria de NovaeonStudio, sin revision por parte de Qwen.
- Solo probado con oMLX 0.8.5 en Apple M5 Max 128 GB; no hay validacion en otro hardware ni con otras librerias (vLLM, llama.cpp, TGI).
- Requiere `trust_remote_code=true`, con la implicacion de seguridad que conlleva ejecutar codigo remoto.
- El autor sirve 262.144 tokens pero no ha probado longitudes cercanas a ese limite; no hay datos de estabilidad de contexto largo.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; al ser un modelo base con cuantizacion 8 bits, el comportamiento en dominios fuera del entrenamiento no esta caracterizado.
- El system prompt extra de "call tools in parallel" empeora el resultado (82/120 frente a 120/120 sin el); hay que evitar anadir hints.
- Thinking off degrada las llamadas paralelas (98-102/120) frente a thinking low/high (120/120).
- La configuracion de MTP fija a profundidad 2 empeora con 8 peticiones paralelas.
- Idiomas soportados no disponibles; sin datos de sesgos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y cumplimiento de avisos de licencia; no hay clausulas adicionales conocidas mas alla de la licencia del base model.
- Tamanio en disco elevado (62,95 GB) y necesidad de mapear la tabla n-gram desde SSD para no superar la memoria disponible.

## Enlaces

- Hugging Face: https://huggingface.co/NovaeonStudio/Qwen4-35B-A3B-oQ8-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base model: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- oMLX: https://github.com/jundot/omlx
- Blog del autor sobre el gate de liberacion: https://novaeon.studio/blog/qwen4-release-gate/
- Comparativa mlx-community oQ8e: no disponible en la informacion proporcionada
- Paper del modelo base: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
