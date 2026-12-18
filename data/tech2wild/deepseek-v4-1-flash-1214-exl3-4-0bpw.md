# Tech2wild/DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw es una cuantizacion EXL3 de 4.0 bits por peso (bpw) del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario Tech2wild bajo licencia MIT. Se trata de un pack de pesos en formato ExLlamaV3 con codebook `mul1`, compuesto por 41 shards y unos 289 GB en total, pensado para servir el modelo original en hardware con memoria unificada limitada, como un DGX Spark (GB10, 128 GB).

El modelo base es multimodal (pipeline `image-text-to-text`) y emplea una arquitectura DeepSeek V4.1 con expertos enrutados (MoE), tablas Engram de n-gramas en FP8 en las capas 1 y 14, y un modulo MTP (multi-token prediction). Los pesos cuantizados conservan el reparto de bits del pack de referencia de bertholomus (4 bpw en expertos enrutados, 6 bpw en cabeza y vision, 4 bpw en MTP), con calibracion de 128 filas por 2048 tokens.

Su relevancia practica radica en que reduce el peso del modelo a aproximadamente la mitad frente a los pesos nativos (510 GB), permitiendo ejecutarlo en 4 DGX Sparks con TensorFold TP4 y obteniendo un throughput agregado superior al de los pesos nativos en cargas de 4 a 6 usuarios concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepSeek V4.1) con tablas Engram y modulo MTP |
| Parametros totales | 144.188.066.642 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el pool de posiciones usado en las pruebas es de 16.777.216) |
| Tipos de cuantizacion | EXL3 (ExLlamaV3 1.6.3), codebook `mul1`; 4.02 bpw globales |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors EXL3 (41 shards, ~289 GB) |

Detalle del reparto de bits: expertos enrutados a 4 bpw, cabeza a 6 bpw, MTP a 4 bpw, vision a 6 bpw. Calibracion: 128 filas x 2048 tokens. Tensores: 47.008, con el mismo layout que el pack 1017 4.0 bpw.

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer con mezcla de expertos (MoE) que incorpora dos tablas Engram de n-gramas en FP8 en las capas 1 y 14, con un peso conjunto de aproximadamente 203 GB. Incluye tambien un modulo MTP (multi-token prediction) y una torre de vision para la entrada de imagenes. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo: los pesos son los originales de DeepSeek sin abliterar ni ajustar. La cuantizacion se realizo en un DGX Spark (GB10, 128 GB de memoria unificada) en unas 19,5 horas, a unos 28 minutos por capa, usando ExLlamaV3 con el soporte de DeepSeek V4.1 del PR #449 de anoane. El error por capa (rfn) oscila entre 0,006 y 0,021; la capa 0 presenta rfn 0,013 y SQNR 44,6.

Un detalle tecnico importante: las tablas Engram no estan incluidas en el repo. Para servir el modelo es necesario descargar tambien `model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors` del repositorio original de DeepSeek. Ademas, para cargar el pack en TensorFold se aplicaron parches en un fichero de serving adicional: reencodificacion a EXL3 de 6 modulos que ExLlamaV3 dejo en F16 (Engram `wkv` en capas 1 y 14, indexer `wk` en capas 2, 8, 14 y 20), lectura de la torre de vision (266 tensores) desde los shards originales, renombrado de la markov head y ensanchado a F32 de los tensores q/k de Engram.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `conversational`).
- Entrada multimodal imagen-texto: la torre de vision se conserva cuantizada a 6 bpw.
- Razonamiento con modo thinking (desactivable; las pruebas de velocidad se hicieron con thinking off).
- Prediccion multi-token (MTP) para decodificacion acelerada.
- Capacidades de codigo, matematicas y agentes: no disponibles de forma explicita en la informacion proporcionada, aunque son funciones esperables del modelo base DeepSeek V4.1.
- Soporte multilingue: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia multimodal en cluster de DGX Sparks: el pack permite desplegar el modelo en 4 DGX Sparks con TensorFold TP4, con un throughput agregado de hasta 197,1 tok/s con 6 usuarios concurrentes, frente a 163,6 tok/s de los pesos nativos.
- Atencion al cliente con contexto largo: el motor de serving usa un pool de 16.777.216 posiciones y el modelo procesa prompts de 46.810 tokens a 2.845 tok/s, adecuado para conversaciones con historial extenso y documentos adjuntos.
- Procesamiento de documentos e imagenes: al conservar la torre de vision a 6 bpw, el modelo puede recibir imagenes junto con texto en tareas de extraccion de informacion o resumen.
- Evaluacion y prototipado en memoria unificada: la cuantizacion libera unos 4,2 GiB por Spark respecto a los pesos nativos, lo que facilita ejecutar el modelo junto con otros servicios en el mismo nodo.
- Investigacion sobre cuantizacion EXL3: el pack documenta el error por capa (rfn 0,006-0,021) y el procedimiento de calibracion, sirviendo como referencia reproducible para estudiar el impacto de 4 bpw en modelos MoE grandes.
- Despliegue con vLLM/TensorFold en produccion interna: los scripts de lanzamiento y benchmarks estan publicados en el repositorio del autor, lo que reduce el coste de integracion.
- Razonamiento por lotes con thinking desactivado: el modo sin thinking permite maximizar throughput en tareas de clasificacion o generacion corta donde no se requiere cadena de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son de velocidad de inferencia en 4 DGX Sparks con TensorFold TP4 (temperatura 0, thinking off, pool de 16.777.216 posiciones, 8 categorias de prompt):

| Usuarios | Este pack EXL3 (tok/s agregado) | Pesos nativos 1214 (tok/s agregado) |
|---|---|---|
| 1 | 95,3 (108,9 por stream) | 85,1 (97,4) |
| 2 | 134,3 (79,9) | 105,8 (63,7) |
| 3 | 116,7 (45,7) * | 128,5 (52,0) |
| 4 | 162,7 (49,7) | 149,9 (46,1) |
| 5 | 190,5 (47,9) | 150,6 (37,6) |
| 6 | 197,1 (41,9) | 163,6 (34,4) |

\* La fila de 3 usuarios se ejecuto junto a otro trafico en el endpoint, por lo que la cifra es baja.

Lectura de prompt en frio (prefill):

| Tokens de prompt | Este pack EXL3 | Pesos nativos 1214 |
|---|---|---|
| 2.950 | 1.939 tok/s | 2.431 tok/s |
| 11.592 | 2.679 tok/s | 3.113 tok/s |
| 46.810 | 2.845 tok/s | 3.150 tok/s |

## Requisitos de hardware

- VRAM/memoria: el pack ocupa unos 289 GB en disco; con las tablas Engram (unos 203 GB en FP8) el total en memoria se acerca a los 500 GB, distribuidos en 4 DGX Sparks (128 GB de memoria unificada cada uno) con TensorFold TP4.
- GPU recomendadas: 4 x DGX Spark (GB10) para el despliegue de referencia; no hay datos de despliegue en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en una GPU consumer individual por el tamano del modelo.
- Opciones de despliegue: ExLlamaV3 (libreria del pack), TensorFold TP4 en 4 DGX Sparks (con los parches descritos), y scripts de vLLM/TensorFold en el repositorio del autor.
- Latencia y throughput: 95,3 tok/s agregados con 1 usuario y 197,1 tok/s con 6 usuarios en la configuracion de 4 DGX Sparks; prefill de 1.939 a 2.845 tok/s segun longitud del prompt.
- Memoria libre: cada Spark dispone de unos 4,2 GiB mas de memoria libre que con los pesos nativos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este pack (EXL3 4.0 bpw) | 144.188.066.642 | no disponible | EXL3 safetensors, ~289 GB | MIT | Requiere tablas Engram externas |
| DeepSeek-V4.1-Flash-1214 (nativo) | no disponible | no disponible | safetensors FP8, ~510 GB | MIT | Referencia de calidad; mas lento en concurrencia |
| bertholomus/DeepSeek-V4.1-Flash-1017-EXL3-4.0bpw | no disponible | no disponible | EXL3 safetensors | no disponible | Misma receta de cuantizacion sobre la revision 1017 |

## Limitaciones y advertencias

- Las tablas Engram (unos 203 GB, capas 1 y 14) no estan en el repo; sin los shards 47 y 48 del modelo original el pack no se puede servir.
- El pack no carga tal cual en TensorFold: requiere un fichero de serving adicional con los parches descritos (reencodificacion de 6 modulos, torre de vision desde shards originales, renombrado de markov head, ensanchado a F32 de q/k de Engram).
- El prefill en frio es entre un 10% y un 20% mas lento que con los pesos nativos (por ejemplo, 1.939 frente a 2.431 tok/s con 2.950 tokens de prompt).
- La cuantizacion a 4 bpw introduce error por capa (rfn hasta 0,021); no hay evaluaciones de calidad publicadas que cuantifiquen la perdida en tareas concretas.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni restricciones de uso comercial mas alla de la licencia MIT.
- El modelo base es de diciembre de 2026 segun la fecha de creacion del repo; los datos de rendimiento se midieron el 2026-12-15 en un entorno con trafico concurrente en algunas celdas.
- El numero de descargas (120) y likes (1) indica un uso muy limitado; no hay validacion comunitaria extensa.

## Enlaces

- Pack cuantizado: https://huggingface.co/Tech2wild/DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack de referencia 1017: https://huggingface.co/bertholomus/DeepSeek-V4.1-Flash-1017-EXL3-4.0bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- PR de soporte DeepSeek V4.1: https://github.com/turboderp-org/exllamav3/pull/449
- Fork de anoane: https://github.com/anoane/exllamav3-anemone
- Scripts de serving y benchmarks: https://github.com/tonyd2wild/DeepSeek-V4.1-Flash-vLLM-DGX-Spark
- Organizacion DeepSeek: https://huggingface.co/deepseek-ai
