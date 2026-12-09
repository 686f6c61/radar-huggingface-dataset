# Xylolabs/Surogate3.7-35B-A3B-GGUF

## Resumen

Surogate3.7-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por surogate, del que Xylolabs publica una coleccion de cuantizaciones GGUF para su uso con llama.cpp en CUDA, Metal y CPU. El modelo cuenta con 35.505.251.456 parametros totales y, segun la nomenclatura A3B, aproximadamente 3.000 millones de parametros activos por token, lo que lo situa en la categoria de modelos MoE eficientes en inferencia. La ficha que nos ocupa documenta exclusivamente la version cuantizada, no los pesos originales en BF16.

La relevancia de esta publicacion reside en la calidad de las cuantizaciones: Xylolabs no se limita a convertir pesos, sino que documenta la divergencia KL y la tasa de coincidencia top-1 frente al modelo BF16 en tres conjuntos de evaluacion (WikiText-2, datos de chat y un conjunto held-out), ademas de publicar una matriz de importancia (imatrix) propia. Esto permite elegir un fichero con criterio medido, no estimado.

El modelo base es multimodal (pipeline image-text-to-text), esta orientado a agentes y uso de herramientas, y se distribuye bajo licencia Apache 2.0. El repositorio GGUF ocupa 168 GB e incluye siete cuantizaciones desde Q8_0 hasta IQ3_M, dos proyectores de vision (F16 y Q8_0) y la matriz de importancia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; detalles de capas y atencion no disponibles en la informacion proporcionada |
| Parametros totales | 35.505.251.456 (35,5 B) |
| Parametros activos | Aproximadamente 3 B por token (segun nomenclatura A3B; cifra exacta no disponible) |
| Longitud de contexto | Hasta 256K segun la tabla de hardware del autor; 32K en el ejemplo de ejecucion; 64K en GPUs de 24-32 GB |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_M; proyector de vision en F16 y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo base es una arquitectura de mezcla de expertos con 35,5 B de parametros totales y aproximadamente 3 B activos por token, disenada para uso agentico y con capacidad multimodal de entrada imagen-texto. No se dispone de datos sobre el numero de capas, la configuracion de expertos, la longitud de entrenamiento en tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponderia a la model card del modelo base, que no forma parte del material proporcionado.

La innovacion documentada en esta publicacion es el proceso de cuantizacion de Xylolabs: generacion de una matriz de importancia propia (`Surogate3.7-35B-A3B.imatrix.gguf`, 384,36 MB) para las cuantizaciones IQ, publicacion de metricas de divergencia KL y coincidencia top-1 frente a BF16 en tres dominios, y una actualizacion del 8 de diciembre de 2026 que reajusto Q8_0 y Q3_K_M para garantizar monotonicidad estricta en la escalera de tres divisiones y minimizar la KL a igual tamano. El modelo piensa por defecto (etiquetas think) y permite desactivar ese modo mediante `--chat-template-kwargs '{"enable_thinking":false}'`.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat incluida en cada fichero GGUF.
- Modo de razonamiento explicito activado por defecto (etiquetas think), desactivable por parametro.
- Entrada multimodal imagen-texto mediante el proyector de vision (`mmproj`), en versiones F16 y Q8_0.
- Uso de herramientas y function calling, segun los tags `tool-use` y `agent` del repositorio.
- Flujos agenticos y razonamiento multi-paso, orientacion declarada del modelo base.
- Capacidad multilingue limitada al ingles segun el campo `language` de la model card.
- Inferencia en CUDA, Metal y CPU a traves de llama.cpp.

## Casos de uso

- Agentes de codigo en local: con Q4_K_M (21,71 GB) el modelo cabe en una RTX 4090 o 3090 y permite ejecutar bucles agenticos con tool calling sin depender de APIs externas, manteniendo una coincidencia top-1 del 91,87 % en WikiText-2 frente a BF16.
- Asistente conversacional de contexto largo: con Q8_0 en una H100 (80 GB) se alcanzan 256K de contexto, adecuado para resumir o consultar documentacion extensa en una sola ventana.
- Procesamiento de documentos con imagenes: el proyector de vision F16 (899 MB) habilita la entrada image-text-to-text, util para extraer informacion de capturas, formularios o diagramas combinada con texto.
- Despliegue en estaciones de trabajo Apple: en un Mac Studio M5 Ultra con memoria unificada de 256 o 512 GB se puede servir Q8_0 con 256K de contexto usando Metal, sin GPU dedicada.
- Automatizacion de soporte tecnico: el modo de razonamiento por defecto mejora la trazabilidad de respuestas multi-paso; puede desactivarse para reducir latencia en respuestas directas.
- Evaluacion y experimentacion en investigacion: la publicacion de la imatrix y de las curvas KL/top-1 por cuantizacion permite estudiar el impacto del ruido de cuantizacion en un MoE de 35 B con solo 3 B activos, con datos reproducibles.
- Servicio de inferencia en un solo B200 o B300: con 192-288 GB de memoria se sirve Q8_0 a 256K de contexto con margen para lotes concurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica evaluacion publicada es la fidelidad de las cuantizaciones frente a BF16, medida como divergencia KL y coincidencia top-1:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 37,74 GB | 0,008751 | 96,27 % | 0,004981 | 98,01 % | 0,009760 | 96,43 % |
| Q6_K | 29,21 GB | 0,012814 | 95,147 % | 0,007485 | 97,519 % | 0,014325 | 95,627 % |
| Q5_K_M | 25,35 GB | 0,017372 | 94,181 % | 0,010720 | 97,009 % | 0,020506 | 94,775 % |
| Q4_K_M | 21,71 GB | 0,036291 | 91,868 % | 0,021849 | 95,066 % | 0,044122 | 91,941 % |
| IQ4_XS | 19,18 GB | 0,042241 | 91,049 % | 0,025082 | 94,966 % | 0,051119 | 91,667 % |
| Q3_K_M | 17,15 GB | 0,061865 | 89,37 % | 0,036577 | 93,92 % | 0,078382 | 89,64 % |
| IQ3_M | 15,81 GB | 0,101532 | 86,010 % | 0,058655 | 92,038 % | 0,123596 | 86,961 % |

Tras la actualizacion del 8 de diciembre de 2026, el autor reporta para Q8_0 una KL media de 0,00783 y 7/7 respuestas correctas, y para Q3_K_M una KL media de 0,05894 y 7/7 respuestas correctas. No se especifica la naturaleza del conjunto de 7 preguntas.

## Requisitos de hardware

- VRAM estimada: de 15,81 GB (IQ3_M) a 37,74 GB (Q8_0) solo para los pesos de texto; anadir 0,61-0,90 GB si se usa el proyector de vision y margen para la cache KV segun el contexto.
- GPU consumer: RTX 4090 o 3090 (24 GB) con Q3_K_M y 64K de contexto; RTX 5090 (32 GB) con Q5_K_M y 64K.
- GPU profesional: RTX 6000 Ada o dos GPUs de 24 GB (48 GB) con Q8_0 y 128K; H100 (80 GB), RTX PRO 6000 Blackwell (96 GB) o B200 (192 GB) con Q8_0 y 256K.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), M5 Ultra (256 o 512 GB) con Q8_0 y 256K.
- Despliegue: llama.cpp (`llama-server`) en la revision `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior, con `-ngl 99` para descarga completa en GPU; compatible con endpoints.
- Parametros de muestreo recomendados por el autor: `--temp 1.0 --top-p 0.95 --top-k 20`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en tareas del modelo base ni de sus competidores en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| Surogate3.7-35B-A3B (esta ficha) | 35,5 B / ~3 B | hasta 256K | Apache 2.0 | GGUF (7 cuantizaciones) |
| Modelo base surogate/Surogate3.7-35B-A3B | 35,5 B / ~3 B | no disponible | Apache 2.0 | safetensors |
| Alternativas MoE de ~30-40 B | no disponible | no disponible | no disponible | no disponible |

No se han identificado en el material proporcionado modelos comparables concretos con los que contrastar rendimiento, contexto o disponibilidad.

## Limitaciones y advertencias

- El unico idioma declarado es el ingles; el rendimiento en castellano no esta documentado y no deberia asumirse.
- El modelo piensa por defecto, lo que incrementa la latencia y el consumo de tokens; es necesario desactivar el modo de razonamiento para respuestas directas.
- Las cuantizaciones bajas (IQ3_M, Q3_K_M) pierden entre un 3 y un 10 % de coincidencia top-1 frente a BF16 en WikiText-2, con degradacion mas acusada en IQ3_M (KL 0,101532); para produccion con requisitos de fidelidad se recomienda Q5_K_M o superior.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de factualidad ni de sesgo en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el aviso de licencia del repositorio debe conservarse; los pesos originales pertenecen a surogate y la cuantizacion a Xylolabs.
- El repositorio tiene 168 GB; descargar solo el fichero necesario, ya que cada cuantizacion es un unico archivo autocontenido.
- La fecha de creacion y actualizacion del repositorio (noviembre-diciembre de 2026) y la existencia de multiples actualizaciones sugieren que las metricas pueden cambiar entre revisiones; conviene fijar una revision concreta en produccion.
- No hay datos publicados de rendimiento en tareas (razonamiento, codigo, matematicas), por lo que la idoneidad para un caso concreto debe validarse empiricamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-GGUF
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Licencia: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-GGUF/blob/main/LICENSE
- llama.cpp (revision recomendada): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
