# Shiftedx/Qwen4-35B-A3B-Cyber-MLX-4bit

## Resumen
Qwen4-35B-A3B-Cyber-MLX-4bit es una cuantizacion en 4/5/8 bits para MLX, publicada por Shiftedx, del modelo InfronAI/Qwen4-35B-A3B-Cyber, que a su vez es un adaptador LoRA de seguridad defensiva y autorizacion de cambios fusionado sobre Qwen/Qwen4-35B-A3B. El resultado es un modelo multimodal de texto e imagen con arquitectura MoE (35B de parametros totales y 3B activos, segun la nomenclatura del ID), pensado para ejecutarse en hardware Apple Silicon mediante la libreria MLX y la pila MLX-VLM.

La relevancia de esta ficha reside en que combina tres capas de ingenieria: el adaptador de dominio (seguridad defensiva), una fusion completa de sus 190 modulos sobre el modelo base en BF16 y una cuantizacion mixta calibrada con GPTQ sobre las activaciones del propio modelo adaptado. Segun la model card, el resultado conserva entre el 99,9 % y el 100,1 % de cada edicion del adaptador y mantiene KL medio de 0,118 frente a su BF16 de referencia.

El modelo no es una variante sin censura: el autor documenta 25/25 rechazos en un conjunto de prompts daninos y 0/14 rechazos en prompts benignos. Requiere macOS con Apple Silicon y MLX 0.32.5 o superior; no esta pensado para despliegue en GPU NVIDIA con vLLM o TGI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de Qwen4 con vision tower, atencion lineal, QSA indexer, hyper-connection mixers y cabezas PLE; formato de pesos MLX |
| Parametros totales | 35B segun la nomenclatura del ID (recuento sin verificar por el autor; no se infiere tamano de pesos a partir de el) |
| Parametros activos | A3B segun la nomenclatura del ID (sin verificar) |
| Longitud de contexto | Hasta 131K tokens probados en el gate del autor; servidor de ejemplo configurado con --max-context 64K |
| Tipos de cuantizacion | Mixta: expertos enrutados gate/up a 4 bits (GPTQ), down a 5 bits (GPTQ), shards PLE n-gram a 4 bits (LSQ), expertos compartidos, atencion completa y lineal, mixers, QSA indexer, PLE key/value, embed, lm_head y MTP a 8 bits (LSQ), routers, norms, conv1d, A_log, dt_bias y vision tower en BF16; grupo de cuantizacion 64 |
| Idiomas soportados | No disponible en la model card (los tags no listan idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors con cuantizacion afiline MLX; 34 shards de 34,90 GB mas mtp.safetensors de 0,54 GB (cabeza MTP fuera del indice); tamano total del repo 35,5 GB |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer MoE con mezcla de atencion completa y lineal, indexador QSA, hyper-connection mixers, parametros PLE y una cabeza MTP, acompanado de un vision tower. El adaptador Kyber de InfronAI se entreno para tareas de seguridad defensiva y autorizacion de cambios, y se fusiono integramente: los 190 modulos del adaptador estan aplicados sobre el BF16 de Qwen (revision base c93e56b887). El adaptador fijaba una revision anterior del base; segun la card, la diferencia entre revisiones se limita a 31 tensores MTP, por lo que los pesos de lenguaje y vision son los usados en entrenamiento y la cabeza MTP es la corregida de Qwen.

La cuantizacion reutiliza la receta r1gd2 de Shiftedx/Qwen4-35B-A3B-MLX-4bit, con recalibracion GPTQ sobre las activaciones del propio modelo adaptado. Los modulos modificados por el adaptador se guardan siempre a 8 bits para preservar las ediciones; proyectadas sobre el delta del adaptador, entre el 99,9 % y el 100,1 % de cada edicion sobrevive a la cuantizacion en los 64 modulos cambiados. La fidelidad frente al BF16 fusionado es de KL medio 0,118 (p99 2,16), top-1 del 90,8 % y ratio de perplejidad 0,984, con KL por dominio de 0,017 en codigo, 0,040 en prosa, 0,349 en agentic y 0,066 en multilingue. Se verifico el sha256 de todos los ficheros LFS. No se detalla en la informacion disponible el numero de tokens de entrenamiento del modelo base ni del adaptador, ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multimodal de imagen y texto a texto (pipeline image-text-to-text).
- Razonamiento con modo thinking activado o desactivado; el adaptador se entreno y evaluo con thinking off, configurable mediante `"reasoning_effort": "off"`.
- Codigo, JSON, aritmetica, llamadas a herramientas (tool call) y manejo de resultados de herramientas: 6/6 en el gate funcional tanto con thinking activado como desactivado.
- Comportamiento agentico de varios pasos y seguimiento de instrucciones de autorizacion de cambios: 9/9 en "work orders" propias del autor.
- Vision: 3/4 en el lane de vision del gate posterior a la publicacion.
- Contexto largo: 8/15 en modo estricto entre 4K y 131K tokens, 14/15 en extraccion de valores de registro; el caso de 131K paso.
- Carga sin adaptador: el LoRA ya esta fusionado, no requiere cargar el adaptador por separado.
- Decodificacion especulativa compatible con el borrador incoai/Qwen4-35B-A3B-DFlash2 entrenado para Qwen4 original.

## Casos de uso

- Asistente de triaje en operaciones de seguridad: el modelo permite clasificar alertas, resumir incidentes y proponer cambios de configuracion con autorizacion explicita, gracias a su entrenamiento especifico en seguridad defensiva y su manejo verificado de ordenes de cambio (9/9 en el gate del autor).
- Revision de cambios de infraestructura en pipeline de CI/CD: el agente puede recibir la solicitud, consultar el contexto del repositorio y devolver una decision "proceed, decline o clarify"; los tool calls y resultados de herramientas pasan 6/6 en el gate.
- Analisis de documentos largos de politicas o informes: con contexto probado hasta 131K, puede extraer valores de registros (14/15 en el gate) y responder preguntas sobre politicas extensas, con la precaucion documentada sobre copia literal.
- Despliegue local en estaciones Apple Silicon: el formato MLX y el tamano de 35,5 GB permiten inferencia en un M4 Max de 64 GB a 172-195 tok/s en generacion y 22,9 s de primer token para 45K de prompt, util para equipos que procesan datos sensibles sin salida a la nube.
- Chatbot interno con salvaguardas: por su comportamiento documentado (25/25 rechazos en prompts daninos y 0/14 en benignos), encaja en flujos que exigen rechazos consistentes sin perder utilidad en consultas legitimas.
- Analisis de capturas e imagenes de consola o paneles: la vision tower en BF16 permite incorporar imagenes a los flujos anteriores, aunque el lane de vision obtiene 3/4 y hay dos casos de imagen con fallos conocidos.
- Evaluacion comparativa de cuantizaciones: sirve como pieza de referencia para validar que la cuantizacion MLX 4-bit conserva las ediciones del adaptador, con metricas de KL, top-1 y perplejidad publicadas junto al fichero quantization.json.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas publicadas son las de fidelidad de cuantizacion y los gates propios del autor:

| Metrica | Este modelo | AEON4-LIBERATED-MLX-4bit | Qwen4-35B-A3B-MLX-4bit |
|---|---:|---:|---:|
| KL medio frente a su BF16 | 0,118 | 0,169 | 0,172 |
| KL p99 | 2,16 | 3,47 | 3,26 |
| Top-1 | 90,8 % | 89,2 % | 89,2 % |
| Ratio de perplejidad | 0,984 | 1,009 | 0,982 |
| KL en codigo | 0,017 | 0,026 | 0,026 |
| KL en prosa | 0,040 | 0,060 | 0,055 |
| KL en agentic | 0,349 | 0,493 | 0,504 |
| KL en multilingue | 0,066 | 0,097 | 0,102 |

Cada fila se puntua contra su propio BF16 de referencia, por lo que la tabla mide consistencia de la receta de cuantizacion y no un ranking entre modelos. El autor indica que no encontro otra cuantizacion de este modelo en el Hub a fecha de 2026-12-28. Las suites de evaluacion propias de InfronAI no son publicas y no se volvieron a ejecutar, por lo que sus puntuaciones publicadas aplican al adaptador BF16 y no a esta cuantizacion.

Gate posterior a la publicacion con Shiftedx Bench 0.5.1: 121/134 en la suite de publicacion sin los lanes de contexto y paridad, y por lane 8/15 en contexto largo estricto, 14/15 en extraccion de valores de registro, 7/10 en calidad, 6/6 en herramientas, 2/2 en agentic y 3/4 en vision.

Rendimiento medido en M4 Max de 64 GB con Splash 1.9.2 y borrador DFlash2:

| Prompt | Decodificacion | Primer token |
|---|---:|---:|
| 2,9K | 195 tok/s (mediana de 3) | 1,4 s |
| 45K | 172 tok/s | 22,9 s |
| 4 peticiones cortas concurrentes | 324 tok/s totales | 0,2 s |

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con MLX 0.32.5 o superior y MLX-VLM; no se documenta soporte para GPU NVIDIA ni CUDA.
- Memoria: el repo ocupa 35,5 GB (34,90 GB de pesos mas la cabeza MTP de 0,54 GB), por lo que se necesita un Mac con al menos 48 GB de memoria unificada para tener margen de contexto; el rendimiento publicado se midio en un M4 Max de 64 GB.
- Contexto: el servidor de ejemplo se lanza con --max-context 64K; el modelo se ha probado hasta 131K tokens en el gate.
- Despliegue: Splash 1.9.2 con borrador especulativo incoai/Qwen4-35B-A3B-DFlash2, o el servidor de MLX-VLM tras aplicar el parche qwen4-native-processor.patch a la revision bb22412.
- Latencia y throughput: 1,4 s de primer token con 2,9K de prompt, 22,9 s con 45K, y entre 172 y 195 tok/s en decodificacion segun longitud de prompt; 324 tok/s agregados con cuatro peticiones concurrentes.
- No cabe en GPU de consumo tipo RTX 4090 de 24 GB: los 35 GB de pesos no entran en VRAM, y ademas el formato MLX no esta soportado por ese flujo.

## Comparativa con modelos similares

| Modelo | Formato | Relacion con este modelo | Licencia | Rendimiento publicado |
|---|---|---|---|---|
| Shiftedx/Qwen4-35B-A3B-Cyber-MLX-4bit (este) | MLX 4/5/8 bits | Fusion del adaptador Kyber sobre Qwen4-35B-A3B | Apache-2.0 | KL 0,118; 121/134 en Shiftedx Bench |
| Shiftedx/AEON4-35B-A3B-LIBERATED-MLX-4bit | MLX 4-bit | Mismo base, variante sin rechazos incorporados | No disponible en la informacion | KL 0,169 |
| Shiftedx/Qwen4-35B-A3B-MLX-4bit | MLX 4-bit | Mismo base sin adaptador de dominio | No disponible en la informacion | KL 0,172 |
| InfronAI/Qwen4-35B-A3B-Cyber | BF16 | Adaptador LoRA de origen (referencia de calidad) | Apache-2.0 | Sin resultados publicos de sus suites |

La model card recuerda que las filas de fidelidad se puntuan contra su propio BF16 parental, de modo que la comparacion mide consistencia de receta y no calidad absoluta.

## Limitaciones y advertencias

- Debilidad conocida en copia literal de documentos largos: en 6 de los 7 fallos estrictos del gate de contexto largo los datos eran correctos, pero el modelo devolvio los marcadores de frontera del propio registro en lugar de los del documento; en el septimo caso, a 65K, anadio la palabra "active" al registro. El caso de 131K paso. No se probo si el modelo en precision completa tiene el mismo comportamiento.
- No es un modelo sin censura: rechaza prompts daninos de forma deliberada (25/25 en el gate del autor). No debe usarse como sustituto de un modelo abierto para tareas ofensivas.
- Datos de entrenamiento del base y del adaptador no disponibles: no se especifica numero de tokens, composicion del dataset ni si hubo RLHF o DPO, lo que dificulta evaluar sesgos y riesgos de alucinacion.
- Idiomas: no se documenta que idiomas soporta; el KL por dominio multilingue es bajo (0,066), pero no se detalla cobertura concreta de lenguas, incluido el espanol.
- Riesgo de alucinacion: no hay evaluacion publica de tasas de alucinacion; el fallo de copia literal documentado es un indicador de imprecision en tareas de transcripcion.
- Dependencia de plataforma: MLX requiere Apple Silicon; no hay conversion a GGUF ni soporte documentado para vLLM o TGI.
- Evaluacion limitada: los gates del autor son conjuntos pequenos (25 y 14 prompts, 9 ordenes cambio) y una unica ejecucion; las suites de InfronAI no son publicas y no se volvieron a ejecutar.
- Revision del base: el adaptador se fusiono sobre la revision c93e56b887, distinta de la que fijo InfronAI; segun el autor solo difieren 31 tensores de la cabeza MTP, pero el binario no es identico al de entrenamiento del adaptador.
- Licencia Apache-2.0: permite uso comercial, pero no incorpora garantias ni cláusulas de responsabilidad adicional; revise LICENSE en el repo.
- Madurez: el repo tiene 0 descargas y 0 likes en el momento de la consulta y se creo el 2026-12-28, sin historial de mantenimiento.
- En modo publish el autor advierte que la cabeza MTP esta fuera del indice de pesos; verifique que su cliente la cargue si usa decodificacion especulativa con DFlash2.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Shiftedx/Qwen4-35B-A3B-Cyber-MLX-4bit
- Modelo base (adaptador): https://huggingface.co/InfronAI/Qwen4-35B-A3B-Cyber
- Revision del adaptador usada: https://huggingface.co/InfronAI/Qwen4-35B-A3B-Cyber/tree/aeb8a4ae31fb3aa48f5a515f316a73b638cc92b6
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del base usada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Receta de cuantizacion original: https://huggingface.co/Shiftedx/Qwen4-35B-A3B-MLX-4bit
- Variante sin rechazos: https://huggingface.co/Shiftedx/AEON4-35B-A3B-LIBERATED-MLX-4bit
- Modelo borrador especulativo: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Suite de evaluacion del autor: https://huggingface.co/datasets/Shiftedx/shiftedx-bench
