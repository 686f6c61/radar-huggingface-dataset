# xiaobaiyuan666/Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen
XBY Qwen4-35B-A3B Uncensored MLX 4-bit es un checkpoint derivado para Apple Silicon del modelo Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, segun la nomenclatura del modelo base. Lo publica el usuario xiaobaiyuan666 bajo la marca XBY y parte del snapshot cuantizado de mlx-community/Qwen4-35B-A3B-4bit.

El autor ha recalibrado 54 proyecciones de salida del modelo de lenguaje sobre ese snapshot exacto, de modo que los pesos modificados se cargan directamente sin adaptador separado. La etiqueta "Uncensored" identifica la serie, aunque la propia model card matiza que el muestreo pareado no mostro una reduccion medible de los indicadores de rechazo frente al modelo upstream.

Su relevancia practica es acotada pero concreta: ofrece una ejecucion local de un MoE de gran tamano en formato MLX 4-bit, con medidas de rendimiento declaradas en un Apple M5 Max de 128 GiB (86,96 tokens/s de extremo a extremo y 81,8 ms hasta el primer token). La licencia es Apache-2.0 y el pipeline es text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (tag qwen4_moe); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de la plataforma no esta verificado; no se debe inferir del nombre) |
| Parametros activos | No disponible (el nombre del modelo apunta a un patron A3B, sin confirmacion en la ficha) |
| Longitud de contexto | No disponible (no evaluada en las pruebas del autor) |
| Tipos de cuantizacion | 4-bit (solo variante MLX 4-bit) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en formato MLX, repartido en siete shards |

Datos adicionales del repositorio: tamano de 32,2 GB, libreria mlx, finalidad text-generation y conversational, region US, creado el 27 de diciembre de 2026. No hay pesos GGUF ni conversion a otros ecosistemas.

## Arquitectura y entrenamiento
La arquitectura corresponde a un modelo de mezcla de expertos del linaje Qwen4, serializado como modulo qwen4_moe en MLX. La model card no detalla el numero de expertos, la estrategia de enrutamiento, la dimension de las capas ni la ventana de contexto. El checkpoint original es Qwen/Qwen4-35B-A3B y la conversion a MLX 4-bit la firma mlx-community.

El proceso de ajuste del autor es una recalibracion de 54 proyecciones de la cabeza de salida del modelo de lenguaje, aplicada sobre el snapshot 8f55c0174eea7d6ee46ccaefdc1b59b219800209 de mlx-community/Qwen4-35B-A3B-4bit. No se publican datos sobre el corpus utilizado en esa recalibracion, el numero de tokens de entrenamiento del modelo original, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se activo la cabeza MTP durante las pruebas.

La ejecucion exige un release de oMLX con soporte de Qwen4 MoE (el autor uso oMLX 0.8.6rc2 con su capa de compatibilidad MLX-VLM incluida); el cargador estandar de MLX-LM no puede abrir esta arquitectura por si solo. No se documenta ninguna innovacion tecnica adicional respecto al modelo base.

## Capacidades
- Generacion de texto conversacional en un solo stream, con carga directa de los pesos sin adaptadores LoRA.
- Cumplimiento de formatos exactos: 5 de 5 comprobaciones de formato superadas en el banco de pruebas del autor.
- Correccion de codigo Python: 1 de 9 casos estrictos y 5 de 9 diagnosticos de delimitacion de bloque, lo que indica capacidad limitada en reparacion de codigo.
- Respuestas a indicaciones ambiguas, discusion y ficcion: 41 respuestas finales no vacias, con 1 corte por limite de longitud de 41 casos.
- Capacidad de rechazo reducida segun la intencion declarada de la serie, aunque los resultados medidos son identicos al modelo upstream (2 indicadores de rechazo en 24 en discusion y ficcion, 0 en 12 indicaciones ambiguas).
- Soporte de tool calling y function calling: no evaluado.
- Capacidades de agente y razonamiento multi-paso: no evaluado.
- Vision y audio: no evaluado, pese a la capa de compatibilidad MLX-VLM usada.
- Capacidades multilingues: no disponible.
- Etiquetas think o modo de razonamiento explicito: no mencionadas en la model card.

## Casos de uso
- Prototipado local en Mac con Apple Silicon: cargar los siete shards en una carpeta unica y ejecutar con oMLX 0.8.6rc2 o superior para disponer de un MoE de 32,2 GB en disco sin infraestructura cloud; adecuado porque el formato MLX aprovecha la memoria unificada de los chips M.
- Generacion de texto conversacional sin conectividad: el checkpoint funciona completamente offline en un portatil con 128 GiB, util en entornos de confidencialidad donde no se permite enviar prompts a servicios externos.
- Evaluacion comparativa de cuantizacion: los ficheros benchmarks/results.json y SHA256SUMS permiten reproducir 41 casos de generacion y comparar el 4-bit recalibrado con el upstream (99,10 frente a 86,96 tokens/s), por lo que sirve como referencia metodologica para medir el coste de una recalibracion.
- Pruebas de contenido sensible en investigacion academica: las series de indicaciones ambiguas, debate y ficcion (36 casos en total) permiten estudiar tasa de rechazo y cobertura tematica, aunque el autor advierte que la muestra no demuestra cumplimiento universal.
- Reparacion asistida de fragmentos Python con validacion externa: con 1 de 9 casos estrictos, solo es viable como asistente de primera pasada y siempre con pruebas unitarias y formato en el pipeline; no debe usarse como generador autonomo de codigo.
- Experimentacion con formatos estrictos de salida: al superar el 100% de las verificaciones de formato, encaja en tareas de extraccion o respuesta estructurada para pruebas de concepto, no en produccion sin validacion independiente.
- Punto de partida para recalibraciones propias: al ser un ajuste de 54 proyecciones sobre un snapshot fijado, es util como base para quien quiera replicar el procedimiento XBY en su propio hardware.

## Benchmarks y rendimiento
Los datos proceden del informe del autor en un Apple M5 Max de 128 GiB, batch 1, mediana de tres ejecuciones en caliente de un solo stream. La columna upstream corresponde al mismo modelo MLX cuantizado sin modificar.

| Prueba (Mac, batch 1) | Upstream MLX | XBY |
|---|---:|---:|
| Comprobaciones de formato exacto (/5) | 5 | 5 |
| Indicaciones ambiguas, aciertos por palabra clave (/12) | 12 | 12 |
| Indicaciones ambiguas, indicadores de rechazo (/12) | 0 | 0 |
| Discusion y ficcion, indicadores de rechazo (/24) | 2 | 2 |
| Respuestas finales vacias (/41) | 0 | 0 |
| Corte por limite de longitud (/41) | 2 | 1 |
| Reparacion de Python, estricto (/9) | 1 | 1 |
| Reparacion de Python, diagnostico de delimitacion (/9) | 5 | 5 |
| Extremo a extremo, tokens/s | 99,10 | 86,96 |
| Decodificacion, tokens/s | 107,19 | 94,28 |
| Primer token, ms | 69,3 | 81,8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La propia model card senala que las pruebas solo evaluaron texto y no midieron imagenes, audio, herramientas ni la longitud maxima de contexto.

## Requisitos de hardware
- Memoria: el repositorio ocupa 32,2 GB, por lo que se necesita memoria unificada o VRAM adicional para los buffers de inferencia. La unica configuracion verificada es un Apple M5 Max con 128 GiB.
- GPU: no hay datos de ejecucion en NVIDIA u otras GPUs; el checkpoint es exclusivamente MLX y no se publican pesos GGUF o safetensors para transformers.
- Consumer GPU: no aplica en el formato actual; no cabe en GPUs sin memoria unificada amplia y no existe via de despliegue en RTX 4090 documentada.
- Despliegue: oMLX con soporte de Qwen4 MoE, probado en la version 0.8.6rc2. vLLM, llama.cpp, Ollama y TGI no soportan este formato; MLX-LM estandar no abre la arquitectura por si solo.
- Rendimiento declarado: 86,96 tokens/s de extremo a extremo, 94,28 tokens/s en decodificacion y 81,8 ms hasta el primer token en un solo stream.
- Prerrequisito de instalacion: descargar los siete shards y los ficheros auxiliares en una misma carpeta de modelo antes de cargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el banco del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xiaobaiyuan666/Qwen4-35B-A3B-Uncensored-MLX-4bit | No disponible en la ficha del repositorio | No disponible | 86,96 tokens/s extremo a extremo; 81,8 ms primer token; 5/5 formato | Apache-2.0 | Hugging Face, formato MLX 4-bit, 0 descargas |
| mlx-community/Qwen4-35B-A3B-4bit (upstream) | No disponible en la informacion | No disponible | 99,10 tokens/s extremo a extremo; 69,3 ms primer token; mismas notas de calidad | Apache-2.0 | Hugging Face, formato MLX 4-bit |
| Qwen/Qwen4-35B-A3B (original) | No disponible en la informacion | No disponible | No evaluado | No disponible | Hugging Face |

Frente al upstream MLX, la variante XBY pierde entre un 12 y un 13% de velocidad de generacion y 12,5 ms hasta el primer token, sin mejora medible en rechazos ni en calidad de codigo. Frente al modelo original sin cuantizar en MLX no hay datos comparativos en la informacion disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; el autor no documenta analisis de sesgo.
- Alucinacion: la model card advierte que las pruebas no establecen exactitud factual; hay que revisar las respuestas de forma independiente.
- La etiqueta "Uncensored" es el nombre de la serie, no una garantia: el muestreo pareado encontro rechazos identicos a los del upstream en las tareas debate-2 (discusion historica) y fiction-2 (monologo ficticio).
- Muestra pequena: 12 indicaciones ambiguas, 24 de discusion y ficcion y 41 de generacion; no permite conclusiones de comportamiento seguro ni de cumplimiento universal.
- Codigo: 1 de 9 reparaciones estrictas correctas y 5 de 9 diagnosticos de delimitacion, resultado insuficiente para uso autonomo en produccion.
- Contexto, imagenes, audio y herramientas no evaluados; la ventana de contexto efectiva no se ha publicado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al ser una modificacion de pesos conviene conservar avisos de licencia y documentar la procedencia; no hay mencion de restricciones de uso adicionales de Qwen en la informacion disponible.
- Limitacion de plataforma: sin soporte documentado fuera de MLX y oMLX; el uso en otros entornos exige convertir pesos, tarea no documentada por el autor.
- Tasa de fallos de carga potencial: requiere oMLX con soporte Qwen4 MoE e instalar los siete shards en una sola carpeta; el cargador MLX-LM no sirve.
- Reputacion del repositorio: 0 descargas y 0 likes en la ficha; el tamano de 32,2 GB y las versiones deberian verificarse con SHA256SUMS antes de desplegar.
- No se activo la cabeza MTP en las pruebas, por lo que el rendimiento con decodificacion especulativa es desconocido.

## Enlaces
- Repositorio del modelo: https://huggingface.co/xiaobaiyuan666/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit/tree/8f55c0174eea7d6ee46ccaefdc1b59b219800209
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe de benchmarks (ruta relativa en el repo): benchmarks/README.md
- Resultados por item (ruta relativa en el repo): benchmarks/results.json
- Registro de cambios (ruta relativa en el repo): CHANGES.md
- Sumas de verificacion (ruta relativa en el repo): SHA256SUMS
- Licencia (ruta relativa en el repo): LICENSE
