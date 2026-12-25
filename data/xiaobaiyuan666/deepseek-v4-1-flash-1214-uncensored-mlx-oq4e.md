# xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e

## Resumen

DeepSeek V4.1 Flash 1214 Uncensored MLX oQ4e es un checkpoint cuantizado y multimodal derivado de DeepSeek V4.1 Flash 1214, empaquetado en formato MLX para Apple silicon. El original pertenece a DeepSeek; esta variante la publica el usuario xiaobaiyuan666 como version "uncensored" con 54 proyecciones editadas respecto al modelo base y cuantizacion oQ4e (MXFP8 con grupos de 32 valores) heredada del repositorio mlx-community.

El paquete ocupa 432,03 GB en disco e incluye pesos de vision, Engram, el tokenizador y los pesos MTP (multi-token prediction), por lo que se desierta como checkpoint completo listo para oMLX sin adaptador separado. Declara 129.060.546.354 parametros totales en los metadatos del Hub, arquitectura Mixture-of-Experts (MoE) y pipeline image-text-to-text, y solo soporta chino e ingles.

Su relevancia es acotada: es un experimento de la comunidad orientado a ejecucion local en hardware Apple de 128 GiB de memoria unificada, con metricas medidas de tan solo 4,84 tokens/s en decodificacion Metal y 9,9 s de tiempo hasta el primer token. No es un modelo para produccion en GPU, y el propio autor advierte que la etiqueta "uncensored" es solo el nombre del release, no una garantia de ausencia de rechazos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, segun etiquetas del modelo (metadatos de detalle no disponibles) |
| Parametros totales | 129.060.546.354 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e: MXFP8 con grupos de 32 valores en 54 proyecciones editadas; el resto de tensores conserva la cuantizacion y el redondeo de expertos del checkpoint mlx-community oQ4e |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`, pipeline `image-text-to-text`) |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada de DeepSeek V4.1 Flash 1214, un Mixture-of-Experts multimodal con modulo de vision, componente Engram y pesos MTP (multi-token prediction). El constructor (xiaobaiyuan666) no ha publicado detalles de la arquitectura interna ni de la fase de entrenamiento: no consta numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

El procedimiento de creacion si esta documentado: se parten de 54 proyecciones editadas del modelo XBY Uncensored y se empaquetan como MXFP8 con grupos de 32 valores; el resto de tensores, el tokenizador, la configuracion, la asignacion de cuantizacion y el redondeo de expertos se preservan del checkpoint mlx-community oQ4e-mtp. Los 27 shards editados se verificaron byte a byte contra el origen. La ejecucion recomendada en oMLX usa offload de expertos MoE a SSD con solo un 6,25 % de expertos residentes (24 de 384 por capa), lo que indica una arquitectura de 384 expertos por capa y confirma que el modelo no cabe integramente en memoria.

## Capacidades

- Generacion de texto y razonamiento en chino e ingles.
- Generacion de codigo en Python, segun las pruebas declaradas por el autor.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text, pesos de vision incluidos).
- Aritmetica y calculo basico.
- Recuperacion (retrieval) de informacion en contexto.
- Tool calling y parseo de llamadas a herramientas, validado en las pruebas de funcionalidad del autor.
- Decodificacion especulativa mediante pesos MTP disponibles, aunque desactivada en las mediciones publicadas (DSpark desactivado durante el benchmark).
- Modo Engram del runtime oMLX, activable junto con el offload de expertos a SSD.

## Casos de uso

- Prototipado de asistentes multilingues chino-ingles en local: el paquete completo permite lanzar un servidor oMLX en un Mac con 128 GiB de memoria unificada y servir conversaciones en ambos idiomas sin conexion a servicios externos.
- Documentacion tecnica con imagenes: al incluir pesos de vision y declarar pipeline image-text-to-text, puede describir diagramas, capturas de pantalla o tablas escaneadas junto con preguntas en texto, en flujos de consulta local sobre documentacion propia.
- Generacion de codigo Python en estaciones de trabajo Apple: con 3,96 tokens/s medidos en generacion de Python, resulta util para completar funciones, escribir scripts auxiliares y revisar fragmentos de codigo en entornos de desarrollo sin salida a la nube.
- Extraccion estructurada y parseo de herramientas: la validacion de tool parsing en las pruebas del autor lo hace apto para convertir texto en llamadas a funciones de un pequeño conjunto de herramientas locales en agentes sencillos.
- Investigacion sobre cuantizacion y offload de expertos: el checkpoint es un caso de estudio reproducible de oQ4e con 24 de 384 expertos residentes, util para medir el impacto del offload SSD en latencia y calidad de un MoE grande.
- Experimentacion con alineacion y refusal rates: siendo una variante editada para eliminar rechazos, sirve como sujeto de estudio en evaluaciones de sesgo y comportamiento de rechazo, siempre con las cautelas de contenido descritas abajo.
- Banco de pruebas de decodificacion especulativa: al incluir pesos MTP, permite comparar throughput con y sin decodificacion especulativa en oMLX sobre el mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica mediciones de sistema realizadas en un M5 Max de 128 GiB con oMLX 0.8.6rc2, Metal, offload SSD de Engram y 24 de 384 expertos residentes por capa, sin decodificacion especulativa y con una sola secuencia:

| Metrica (M5 Max, 128 GiB) | Resultado |
|---|---:|
| Decodificacion Metal, mediana de 3 | 4,84 tokens/s |
| Explicacion en chino, una ejecucion | 4,45 tokens/s |
| Generacion de Python, una ejecucion | 3,96 tokens/s |
| Tiempo hasta el primer token en Metal, mediana | 9930,91 ms |
| oMLX HTTP extremo a extremo, mediana de 3 | 4,15 tokens/s |
| oMLX HTTP primer evento no vacio, mediana | 6828,21 ms |
| Tiempo de carga | 5,18 s |
| Asignacion maxima de MLX | 31,26 GiB |
| Pruebas funcionales (aritmetica, chino, retrieval, tool parsing, vision) | 5/5 |

Las medianas de tres ejecuciones usan prompts cortos de conteo y 64 tokens generados por peticion; las pruebas de chino y Python usan decodificacion Metal directa con limite de 128 tokens.

## Requisitos de hardware

- Memoria: el repositorio en disco ocupa 432,03 GB; con offload de expertos a SSD y 24 de 384 expertos residentes por capa, la asignacion maxima medida de MLX es de 31,26 GiB, lo que exige dejar espacio libre en SSD para el propio checkpoint, cache y sistema. El autor lo ha probado en un M5 Max de 128 GiB.
- GPU: requiere Apple silicon con MLX y el runtime oMLX; no se indica compatibilidad con GPU NVIDIA, A100 ni H100 (no disponible).
- Consumer GPU: no cabe integramente en GPUs de consumo convencionales por el tamano total de pesos; solo es viable en Mac con memoria unificada alta y offload a SSD.
- Despliegue: oMLX (probado en 0.8.6rc2 con Metal, Engram SSD offload y DSpark desactivado); el paquete es completo, sin adaptador ni checkpoint base separado. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4,84 tokens/s en decodificacion Metal, 4,15 tokens/s por HTTP, primer token en torno a 7-10 s, carga de 5,18 s (segun las mediciones del autor en una sola secuencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e | 129.060.546.354 | no disponible | 4,84 tokens/s Metal; 5/5 en pruebas funcionales | MIT | Hugging Face, 0 descargas, 0 likes |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-mtp | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face (base de cuantizacion) |
| xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face (origen de las 54 proyecciones) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face (modelo original) |

No se dispone de datos de benchmarks ni de comparativas con modelos de otras familias dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Alcance de la validacion: las pruebas publicadas (5/5) cubren aritmetica, chino, retrieval, tool parsing y vision; el propio autor indica que no establecen una precision amplia ni tasas de rechazo.
- Etiqueta "uncensored": es el nombre del release; las respuestas pueden seguir incluyendo rechazos, errores o contenido inseguro. No hay evaluacion de sesgos ni de seguridad publicada.
- Idiomas: solo chino e ingles; el rendimiento en castellano o en otros idiomas no esta documentado.
- Rendimiento muy bajo: 4,84 tokens/s de decodificacion y casi 10 s hasta el primer token en M5 Max; no es adecuado para servicios interactivos de produccion.
- Dependencia de hardware y software: requiere MLX y oMLX en Apple silicon; no hay soporte documentado para CUDA, vLLM ni llama.cpp.
- Espacio en disco: 432,03 GB de checkpoint mas cache y offload SSD; se debe planificar espacio libre en SSD local.
- Contexto: longitud de ventana y numero de parametros activos no publicados, lo que dificulta dimensionar cargas reales.
- Trazabilidad: las 27 shards editadas se verificaron byte a byte, pero la edicion de 54 proyecciones para eliminar censura puede alterar el comportamiento del modelo respecto al original; no se cuantifica ese impacto.
- Adopcion inexistente: 0 descargas y 0 likes en el Hub al momento de la consulta; recomendable tratar el checkpoint como experimental.
- Licencia MIT: permite uso comercial, pero la titularidad y el origen de los pesos derivados de DeepSeek conviene revisarla contra la licencia del modelo original, no disponible en esta informacion.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e
- Modelo completo XBY: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored
- Commit del modelo XBY Uncensored usado: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/tree/235ae66309a0371858760a95bf97a6f946a053df
- Base de cuantizacion mlx-community oQ4e-mtp: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-mtp/tree/5e2a5e838c9ab26be3567667428da2a04256b116
- Modelo original DeepSeek V4.1 Flash 1214: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Informe de rendimiento en Mac: benchmarks/M5-Max.md (en el repositorio del modelo)
- Resultados Metal: benchmarks/results.json (en el repositorio del modelo)
- Resultados HTTP: benchmarks/http-results.json (en el repositorio del modelo)
- Checksums: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e/blob/main/LICENSE
- oMLX: https://github.com/jundot/omlx
