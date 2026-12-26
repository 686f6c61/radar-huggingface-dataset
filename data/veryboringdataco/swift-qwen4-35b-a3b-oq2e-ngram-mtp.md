# VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2e-ngram-mtp

## Resumen
Swift-Qwen4-35B-A3B-oQ2e-ngram-mtp es una cuantizacion en formato MLX del modelo ukisai/Swift-Qwen4-35B-A3B, a su vez un fine-tune de Qwen/Qwen4-35B-A3B. Lo publica VeryBoringDataCo mediante el cuantizador de precision mixta oQ de oMLX, en su nivel oQ2e (nivel 2 con variante enhanced basada en matriz de importancia), y conserva tanto la cabeza de prediccion multi-token (MTP) como la tabla de busqueda n-gram sin cuantizar. El checkpoint esta orientado a Apple silicon y a inferencia con el runtime oMLX.

El modelo es multimodal de tipo image-text-to-text y emplea la arquitectura qwen4_moe del modelo original. El nombre indica 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, aunque el recuento de parametros del repositorio esta sin verificar. El repositorio ocupa 55,4 GB, de los cuales unos 26 GB corresponden a la tabla n-gram almacenada a precision original, que puede mapearse en memoria desde disco en lugar de residir en RAM.

Es relevante para desarrolladores que quieran ejecutar un modelo MoE multimodal de gran tamano en hardware Apple con memoria unificada, aceptando la perdida de calidad asociada a una cuantizacion de 2 bits y la dependencia de oMLX como runtime. La licencia Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (tag qwen4_moe), multimodal image-text-to-text; peso cuantizado oQ2e |
| Parametros totales | 35B segun nomenclatura del modelo; recuento del repositorio sin verificar |
| Parametros activos | 3B segun nomenclatura del modelo (A3B); recuento sin verificar |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2e (precision mixta, nivel 2 enhanced con matriz de importancia, group size 64); checkpoint de 2 bits |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (libreria mlx); tabla n-gram sin cuantizar en el dtype del checkpoint; cabeza MTP conservada |

## Arquitectura y entrenamiento
Este checkpoint es una cuantizacion pura de pesos: no introduce fine-tuning ni cambios de arquitectura respecto a ukisai/Swift-Qwen4-35B-A3B, que a su vez parte de Qwen/Qwen4-35B-A3B. El archivado de pesos se realizo con oMLX v0.8.6rc2, tomando los archivos del repositorio base en la revision 1b5a2e9eaf9d sin modificaciones. La asignacion de bits por tensor queda registrada en config.json.

El proceso de cuantizacion utiliza el nivel oQ2 en modo enhanced, con una matriz de importancia comun a todos los niveles del mismo modelo base para decidir que pesos mantienen mayor precision. La calibracion emplea el conjunto oqe_code_multilingual de oMLX con muestras de 512 tokens y semilla 4002, ampliando el numero de muestras en pasos de 128 (desde 128 hasta un maximo de 1.024) hasta cubrir todos los expertos. La cabeza MTP y la tabla n-gram se preservan fuera del proceso de cuantizacion. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset o etapas de RLHF/DPO del modelo original en la informacion proporcionada.

## Capacidades
- Generacion de texto y razonamiento en modo thinking (la evaluacion del autor indica "thinking on").
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text, torre de vision incluida).
- Prediccion multi-token (MTP) conservada, lo que habilita decodificacion especulativa en el runtime oMLX.
- Uso de tabla n-gram de apoyo almacenada a precision original, con opcion de offload a SSD.
- Generacion de codigo, evaluada de forma parcial en LiveCodeBench v6.
- Respuestas factuales de conocimiento general evaluadas en SimpleQA, sin herramientas ni busqueda.
- Capacidades de agente y tool calling: no disponibles en la documentacion proporcionada.
- Idiomas soportados: no disponibles; el conjunto de calibracion es multilingue, pero no se enumeran idiomas del modelo.

## Casos de uso
- Asistente multimodal local en Mac: cargar el checkpoint en oMLX con la torre de vision y servir consultas image-text-to-text manteniendo los pesos en memoria unificada de un Mac con 64 GB o mas.
- Razonamiento tecnico de forma offline: con thinking activado, resolver problemas de matematicas o ciencia de forma local; el autor documento 84,3% en GPQA Diamond en el nivel oQ4e, lo que orienta sobre el techo del modelo base.
- Generacion asistida de codigo en entorno local: usar el chip como apoyo para completar funciones o scripts, validando los resultados contra suites de tests propios, dado el 57,1% documentado en LiveCodeBench v6 en oQ4e.
- Despliegue en estaciones de trabajo Apple con API local: exponer el modelo via la API de oMLX para integrarlo en herramientas de desarrollo o scripts internos con multiples peticiones en paralelo (hasta 8 documentadas).
- Prototipado y comparacion de niveles de cuantizacion: disponer del par oQ2e/oQ4e construidos con la misma semilla y configuracion permite medir el impacto de la cuantizacion en una tarea concreta antes de decidir el nivel de produccion.
- Procesamiento de documentos con imagenes en lote: emplear prompts de hasta 64K tokens con throughput documentado (99 tok/s de salida con 4-8 peticiones en paralelo a 64K de prompt) para clasificacion o extraccion sobre paginas escaneadas.

## Benchmarks y rendimiento
El autor solo evaluo el nivel oQ4e-ngram-mtp, no este oQ2e. Los datos proceden de un harness local, no de un leaderboard oficial, con thinking activado, temperatura 0, 250.000 tokens de salida maxima, 4 peticiones en paralelo y tabla n-gram mapeada desde disco. Las respuestas que alcanzan el limite de tokens cuentan como fallo y solo hubo una pasada; el autor advierte que las diferencias pequenas deben tratarse como ruido.

| Benchmark | Resultado (oQ4e) | Corte por limite | Minutos | Memoria pico | Tokens de salida |
|---|---|---|---|---|---|
| GPQA Diamond | 84,3% | 8 de 198 | 121 | 81,7 GB | 3.130.783 |
| LiveCodeBench v6 | 57,1% | 24 de 175 | 265 | 77,5 GB | 7.295.033 |
| SimpleQA (muestra de 300 preguntas) | 9,0% | 15 de 300 | 156 | 80,0 GB | 4.231.457 |

SimpleQA se respondio sin herramientas ni busqueda y fue corregido por Claude Sonnet 5.5 con el prompt estandar. No hay cifras publicadas para el nivel oQ2e de este repositorio.

Rendimiento medido en Mac Studio (M5 Ultra, 256 GB) con oMLX v0.8.6rc2, tabla n-gram mapeada desde disco, prompt de longitud indicada y 1.024 tokens generados por peticion; la velocidad de salida incluye el procesamiento del prompt.

| Prompt | Peticiones en paralelo | Prefill tok/s | Salida tok/s | Tiempo total | Memoria pico |
|---|---|---|---|---|---|
| 8K | 1 | 9.133 | 199 | 5,2 s | 18,8 GB |
| 8K | 4 | 7.968 | 331 | 12,4 s | 19,9 GB |
| 8K | 8 | 7.064 | 358 | 22,7 s | 24,5 GB |
| 16K | 4 | 8.403 | 255 | 16,1 s | 21,9 GB |
| 32K | 4 | 8.153 | 161 | 24,9 s | 25,6 GB |
| 64K | 1 | 9.596 | 91 | 11,2 s | 22,9 GB |
| 64K | 8 | 7.759 | 99 | 82,8 s | 40,8 GB |

## Requisitos de hardware
- Entorno objetivo: Apple silicon con MLX y oMLX v0.8.6rc2; otros runtimes MLX no han sido probados con este checkpoint.
- Tamano en disco: 55,4 GB (55,5 GB en la model card), de los cuales unos 26 GB son la tabla n-gram sin cuantizar.
- Memoria: las pruebas de velocidad muestran un pico de 18,8 GB con prompt de 8K y 1 peticion, hasta 40,8 GB con 8 peticiones y prompt de 64K, con la tabla n-gram en SSD. Sin offload de la tabla, la huella aumenta en aproximadamente 26 GB.
- Equipos adecuados: Mac Studio M5 Ultra con 256 GB segun las mediciones del autor; en la practica se requiere memoria unificada de al menos 64 GB con offload de la tabla n-gram, mas margen para contexto y lotes.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles; el formato MLX no esta orientado a CUDA y no hay datos para ese entorno.
- Opciones de despliegue: oMLX (dashboard y API), con descarga integrada de Hugging Face, trust_remote_code activado y ajuste de offload de n-gram a SSD.
- Latencia y throughput: entre 91 y 358 tokens/s de salida segun longitud de prompt y paralelismo, y entre 7.064 y 9.607 tokens/s de prefill en el hardware citado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-oQ2e-ngram-mtp (este) | 35B totales, ~3B activos (sin verificar) | no disponible | no evaluado; el nivel oQ4e da 84,3% GPQA-D y 57,1% LCB v6 | Apache 2.0 | Hugging Face, formato MLX |
| Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp | 35B totales, ~3B activos (sin verificar) | no disponible | 84,3% GPQA-D, 57,1% LCB v6, 9,0% SimpleQA (evaluacion local) | Apache 2.0 | Hugging Face, 63,4 GB |
| ukisai/Swift-Qwen4-35B-A3B (base sin cuantizar) | 35B totales, 3B activos segun nomenclatura | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo original) | 35B totales, 3B activos segun nomenclatura | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hugging Face |

## Limitaciones y advertencias
- Cuantizacion de 2 bits: oQ2e introduce perdida de calidad respecto al modelo base y al nivel oQ4e; no hay evaluacion publicada de este nivel concreto, por lo que el impacto real debe medirse en la tarea de destino.
- Recuento de parametros sin verificar en el repositorio; los valores 35B y A3B provienen de la nomenclatura y no de un conteo comprobado.
- SimpleQA con 9,0% evidencia un conocimiento factual debil incluso en el nivel oQ4e; no es fiable como fuente de datos sin herramientas de busqueda.
- Desviaciones por corte: 8 de 198 respuestas en GPQA, 24 de 175 en LiveCodeBench y 15 de 300 en SimpleQA alcanzaron el limite de tokens, lo que indica riesgo de razonamientos excesivamente largos.
- Evaluacion con una sola pasada y variaciones de varios puntos entre ejecuciones comparables segun el autor; los resultados no son comparables directamente con leaderboards oficiales.
- Dependencia de oMLX: requiere trust_remote_code por el tokenizador y el procesador personalizados del modelo base, y otros runtimes MLX no han sido probados.
- Proteccion de memoria: sin el offload de la tabla n-gram a SSD, el consumo de memoria crece en unos 26 GB adicionales, lo que descarta equipos con poca memoria unificada.
- Idiomas soportados no documentados: no hay garantia de calidad en castellano ni en otros idiomas mas alla de la naturaleza multilingue del conjunto de calibracion.
- Licencia Apache 2.0: uso comercial permitido, pero debe conservarse el aviso de licencia y la atribucion al modelo base y al original.
- Sesgos y alucinaciones: no hay informacion especifica del autor; aplican los riesgos habituales de un modelo de lenguaje, especialmente relevantes con cuantizacion agresiva y sin herramientas de verificacion.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2e-ngram-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Nivel oQ4e de la misma serie: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp
- Runtime oMLX: https://github.com/jundot/omlx
- Licencia: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2e-ngram-mtp/blob/main/LICENSE
