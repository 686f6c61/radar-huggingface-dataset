# vcruz305/DSV4.1-Flash-1214-SAGE-REXL3-2.84bpw

## Resumen

DSV4.1-Flash-1214-SAGE-REXL3-2.84bpw es un pack cuantizado en formato EXL3/REXL3 del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario vcruz305. La cuantizacion se ha realizado con SAGE, un metodo de precision mixta propio del autor para EXL3 en el que cada tensor trellis declara su propio valor de K, que los kernels leen al cargar. El resultado es un peso medio de 2,8402 bits por peso (bpw) sobre una arquitectura MoE de 302.149.810.642 parametros totales.

El pack esta dimensionado para dos dispositivos con memoria unificada de 128 GB (2x DGX Spark, 243,36 GiB combinados, TP=2): 194,21 GiB de pesos residentes en dispositivo, repartidos a 97,11 GiB por dispositivo, mas un sidecar Engram de n-gramas en BF16 de 188,83 GiB que se lee de almacenamiento bajo demanda sin ocupar VRAM. Segun las mediciones del autor, mantiene un 96,62 % de acuerdo Top-1 y un KLD medio de 0,0131 frente a la release oficial mixta FP8/FP4 de DeepSeek.

Es relevante porque demuestra que un modelo MoE de mas de 300.000 millones de parametros con contexto de 1.048.576 tokens puede ejecutarse en hardware de memoria unificada de gama alta para desarrolladores, a costa de un sidecar en disco y de una perdida de calidad medible pero acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-V4.1 MoE: 40 capas, 384 expertos enrutados + 1 compartido, top-6 |
| Parametros totales | 302.149.810.642 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (maximo entrenado) |
| Tipos de cuantizacion | EXL3/REXL3 trellis con precision mixta SAGE (2,8402 bpw medidos); KV cache en q4, q8 o bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3/REXL3), 27 shards + index.json |
| Tamano del repo | 411,3 GB |
| Pesos residentes en dispositivo | 208.528.942.188 B (194,21 GiB) |
| Sidecar Engram (host-streamed) | 202.758.032.400 B (188,83 GiB), 0 B de VRAM |
| Libreria | exllamav3 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer MoE de 40 capas con 384 expertos enrutados mas un experto compartido y enrutamiento top-6. Incluye tablas Engram de n-gramas en las capas 1 y 14, que en este pack se distribuyen sin cuantizar en FP8 nativo en los dos ultimos shards y se leen de almacenamiento bajo demanda. La cache KV usa atencion MLA con latente de 512, entradas comprimidas agrupadas (ratio 2) e indexer keys; el coste es de 22.688 B por token en q4, 44.624 B en q8 y 74.752 B en bf16, incluyendo 3 capas draft. La presencia de capas draft indica decodificacion especulativa en el motor.

El pack aplica cuantizacion SAGE, un metodo de precision mixta no publicado del autor que asigna distintos valores de K por tensor trellis. La evaluacion de calidad se hizo con KL por token en float64 sobre vocabulario completo, con secuencias retenidas de una suite de 11 dominios y tokens de turno de asistente, frente a la release oficial mixta FP8/FP4. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden a DeepSeek y no aparecen en la informacion proporcionada.

## Capacidades

- Generacion de texto, razonamiento y conversacion multi-turno.
- Capacidad multimodal de imagen a texto: el pipeline declarado es image-text-to-text.
- Contexto de hasta 1.048.576 tokens, adecuado para documentos muy largos y repositorios completos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Decodificacion especulativa mediante 3 capas draft incluidas en el calculo de KV cache.
- Memoria Engram de n-gramas para recuperacion de patrones locales en las capas 1 y 14.

## Casos de uso

- Analisis de repositorios completos: con 1.048.576 tokens de contexto, el modelo puede ingerir un monorepo entero o una base de codigo extensa en una sola pasada, sin trocear el contexto ni perder referencias cruzadas entre archivos.
- Revision de documentacion tecnica y normativa: permite cargar manuales, contratos o expedientes de cientos de miles de tokens y hacer preguntas con trazabilidad sobre el texto fuente, aprovechando el contexto largo y la capacidad multimodal para figuras y tablas escaneadas.
- Asistente de investigacion sobre literatura cientifica: el modelo puede procesar lotes de articulos completos y responder preguntas comparativas entre ellos, con el coste de KV cache controlado seleccionando q4 para contextos de 1M.
- Procesamiento de imagenes con texto asociado: al ser image-text-to-text, sirve para extraer informacion de capturas, diagramas o paginas escaneadas junto con su contexto textual en un mismo prompt.
- Despliegue en infraestructura de memoria unificada: en un par de DGX Spark con TP=2 y ExLlamaV3, el pack permite servir el modelo en local sin depender de GPUs con HBM de 80 GB, con el sidecar Engram en almacenamiento local rapido.
- Evaluacion comparativa de cuantizaciones: el pack documenta KLD y acuerdo Top-1 frente a la release oficial FP8/FP4, por lo que sirve como referencia reproducible para estudiar el impacto de la cuantizacion a 2,84 bpw en modelos MoE grandes.
- Generacion aumentada por recuperacion con contexto masivo: al soportar ventanas de 1M con 22,16 GiB de KV en q4, se pueden inyectar muchos documentos recuperados en un solo prompt sin reordenar ni resumir.

## Benchmarks y rendimiento

Los unicos datos de calidad publicados en la informacion disponible son los del autor frente a la release oficial mixta FP8/FP4 de DeepSeek:

| Pack | Huella residente | KL medio vs release oficial FP8/FP4 | Acuerdo Top-1 |
|---|---|---|---|
| Este pack, 2,84 bpw (1214) | 194,21 GiB dispositivo / 188,83 GiB host-streamed | 0,0131 | 96,62 % |
| Release oficial mixta FP8/FP4 | nativa | 0 | 100 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor remite al card upstream de DeepSeek para las filas de benchmarks del modelo base.

## Requisitos de hardware

- VRAM o memoria unificada: 194,21 GiB de pesos residentes en dispositivo, mas 5 GiB de reserva de activaciones y la cache KV. El sidecar Engram de 188,83 GiB se lee de almacenamiento y no ocupa VRAM.
- Configuracion minima: 2x DGX Spark (243,36 GiB de RAM unificada combinada, TP=2), con 97,11 GiB de pesos por dispositivo. Un solo DGX Spark (121,68 GiB) no permite cargar los pesos.
- Configuracion recomendada para contexto maximo en bf16: 4x DGX Spark (486,72 GiB, TP=4), con 48,55 GiB de pesos por dispositivo.
- Cache KV por token: 22.688 B en q4, 44.624 B en q8, 74.752 B en bf16 (incluye tronco y 3 capas draft).
- Limites de contexto alcanzables con 2x DGX Spark: 1.048.576 tokens en q4 (22,16 GiB de KV, 21,99 GiB de margen); 1.048.576 en q8 es marginal (dentro de 0,57 GiB de la reserva de activaciones), por lo que el techo realista en q8 es 524.288 tokens; en bf16 el maximo es 524.288.
- Con 4x DGX Spark se alcanzan 1.048.576 tokens en q4, q8 y bf16.
- GPU consumer: no disponible; el pack no esta dimensionado para GPUs consumer con VRAM dedicada.
- Opciones de despliegue: ExLlamaV3 (libreria declarada), con carga mediante Config.from_directory y Model.from_config; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (DSV4.1-Flash-1214-SAGE-REXL3-2.84bpw) | 302.149.810.642 totales, MoE top-6 | 1.048.576 | EXL3/REXL3, 2,8402 bpw | MIT | Hugging Face, ExLlamaV3 |
| DeepSeek-V4.1-Flash-1214 (oficial) | 302.149.810.642 totales, MoE top-6 | 1.048.576 | Mixto FP8/FP4 nativo | MIT | Hugging Face |
| Modelos comparables de otro proveedor | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos es frente a la release oficial del mismo modelo base: el pack reduce la huella residente a 194,21 GiB con un 96,62 % de acuerdo Top-1 y 0,0131 de KLD medio. No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El metodo de cuantizacion SAGE no esta publicado, por lo que la reproducibilidad de la cuantizacion no es posible con la informacion disponible.
- Perdida de calidad medible frente a la release oficial: 0,0131 de KLD medio y 96,62 % de acuerdo Top-1; un 3,38 % de desacuerdo Top-1 puede ser relevante en tareas sensibles a tokens exactos.
- El sidecar Engram de 188,83 GiB debe estar en almacenamiento accesible y con ancho de banda suficiente; su lectura bajo demanda puede afectar la latencia.
- No cabe en una sola DGX Spark ni en GPUs consumer; requiere al menos dos dispositivos de 128 GB con TP=2.
- En q8, el contexto maximo realista con 2x DGX Spark es 524.288 tokens, no 1.048.576.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifica del modelo base en la informacion proporcionada.
- Licencia MIT, igual que el modelo base; se debe citar a DeepSeek para el modelo base y tener en cuenta que este repositorio es solo el pack EXL3.
- El pipeline declarado es image-text-to-text, pero no se detallan las capacidades multimodales concretas ni su calidad tras la cuantizacion.
- El modelo tiene 9 descargas y 0 likes en el momento de la consulta; es un pack reciente y poco validado por la comunidad.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/vcruz305/DSV4.1-Flash-1214-SAGE-REXL3-2.84bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Autor: https://huggingface.co/vcruz305
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
