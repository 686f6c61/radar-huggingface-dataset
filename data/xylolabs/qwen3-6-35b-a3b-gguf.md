# Xylolabs/Qwen3.6-35B-A3B-GGUF

## Resumen

Xylolabs/Qwen3.6-35B-A3B-GGUF es una coleccion de cuantizaciones GGUF del modelo base Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs para su uso con llama.cpp y otros runners compatibles. El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 34.660.610.688 parametros totales (aproximadamente 34,66 mil millones) y, segun el nombre del repositorio, unos 3 mil millones de parametros activos por token. El repositorio ofrece desde IQ2_M (11,5 GB) hasta Q8_0 (36,9 GB), lo que permite desplegar el modelo en hardware que va desde una RTX 4090 de 24 GB hasta aceleradores de centro de datos con 288 GB de memoria.

El problema que resuelve este repositorio es practico: el modelo original en BF16 ocupa decenas de gigabytes y no cabe en GPUs de consumo, mientras que estas cuantizaciones permiten ejecutarlo en local con perdidas de calidad medidas y documentadas. Xylolabs publica tablas de divergencia KL y de acuerdo top-1 frente a los pesos BF16 de referencia, ademas de matrices de importancia (imatrix) propias generadas con texto de chat, razonamiento, prosa, codigo y coreano. Es relevante ahora porque la familia Qwen3.6 combina una ventana de contexto de 128K a 256K con una arquitectura MoE eficiente en computo, y estas cuantizaciones hacen viable su uso en estaciones de trabajo y equipos de consumo.

La licencia es Apache 2.0, heredada del modelo base, lo que permite uso comercial sin restricciones adicionales. Los idiomas declarados en la model card son ingles y coreano, aunque el modelo base Qwen suele tener cobertura multilingue mas amplia que no se documenta en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el nombre del modelo y el modelo base Qwen3.6-35B-A3B |
| Parametros totales | 34.660.610.688 (34,66 mil millones) |
| Parametros activos | aproximadamente 3 mil millones (deducido del sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | 128K en configuraciones de hasta 48 GB; 256K en GPUs de 80 GB o mas (segun tabla del autor) |
| Tipos de cuantizacion | IQ2_M, Q2_K, IQ3_XXS, Q3_K_M, IQ4_XS-Q8_0, Q4_K-Q8_0, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, ko (declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe la arquitectura interna del modelo base; se limita a indicar que se trata de un modelo de texto de Qwen/Qwen3.6-35B-A3B convertido a GGUF. Por el nombre y el recuento de parametros, se trata de un transformer con mezcla de expertos de aproximadamente 34,66 mil millones de parametros totales y unos 3 mil millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica documentada en este repositorio esta en el proceso de cuantizacion. Xylolabs genera matrices de importancia (imatrix) propias a partir de chat, razonamiento, prosa sin formato, codigo y texto en coreano, y para varias cuantizaciones anade tambien Wikipedia en coreano y codigo. Los ficheros Q6_K, Q5_K_M, Q3_K_M, IQ3_XXS, Q2_K e IQ2_M reutilizan los tipos por tensor de los ficheros UD (Unsloth Dynamic) correspondientes, leidos de sus cabeceras. La cuantizacion Q4_K_M aplica Q4_K a las puertas y proyecciones up de los expertos, Q5_K a las proyecciones down (Q6_K en las capas 34, 38 y 39), Q8_0 al embedding de tokens y tensores no expertos, y Q6_K a la salida. La actualizacion del 6 de diciembre de 2026 mejora Q3_K_M mediante Full-Hessian Block-OBS e Intra-Block GPTQ. Ningun fichero incluye la capa MTP (multi-token prediction).

## Capacidades

- Generacion de texto conversacional y de prosa, con soporte de plantilla de chat via `--jinja` en llama.cpp.
- Razonamiento y cadenas de pensamiento, segun la inclusion de texto de razonamiento en las matrices de importancia.
- Generacion de codigo, con datos de codigo presentes en las imatrix y en los tipos por tensor heredados de Unsloth.
- Capacidades multilingues limitadas a ingles y coreano segun la model card.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue detras de APIs compatibles con OpenAI.
- Ejecucion local en CPU y GPU mediante llama.cpp; no se documentan tool calling ni modo agente en la informacion disponible.
- El repositorio excluye el codificador de vision y el proyector: es una version solo de texto del modelo base.

## Casos de uso

- Asistente conversacional local en una estacion de trabajo: con Q4_K_M (22,1 GB) cabe en una RTX 5090 de 32 GB y permite conversaciones multi-turno con hasta 128K de contexto, util para equipos que no quieren enviar datos a la nube.
- Generacion de codigo en un IDE o pipeline de CI: el modelo incluye datos de codigo en sus imatrix y puede ejecutarse con `llama-cli` o servidores compatibles con OpenAI para autocompletar y revisar parches en local.
- Procesamiento de documentos largos: con Q8_0 en una H100 de 80 GB se alcanza contexto de 256K, adecuado para resumir o extraer informacion de contratos, informes y expedientes extensos.
- Atencion al cliente en coreano e ingles: la imatrix incluye texto de Wikipedia en coreano y conversaciones, lo que mejora la fidelidad en esos idiomas respecto a una cuantizacion generica.
- Despliegue en hardware de consumo: IQ2_M (11,5 GB) o Q2_K (12,3 GB) permiten ejecutar el modelo en GPUs de 16 GB o en equipos con memoria unificada modesta, a costa de una perdida de calidad medible (KL de 0,134 y 0,108 respectivamente).
- Prototipado e investigacion de cuantizacion: las tablas de KL y top-1 por fichero permiten comparar el impacto de cada esquema de cuantizacion en tareas de chat, WikiText-2 y conjuntos held-out.
- Inferencia en Mac Studio o DGX Spark: con 128 GB de memoria unificada se puede cargar Q8_0 (36,9 GB) y operar con contexto de 256K sin GPU dedicada.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a los pesos BF16 de referencia, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuacion:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 36,903 GB | 0,005600 | 97,137% | 0,006362 | 97,668% | 0,009049 | 96,657% |
| Q6_K | 29,308 GB | 0,006321 | 96,799% | 0,007997 | 97,235% | 0,010514 | 96,706% |
| Q5_K_M | 26,456 GB | 0,007332 | 96,515% | 0,009120 | 97,583% | 0,012336 | 96,157% |
| Q4_K_M | 22,123 GB | 0,012551 | 95,176% | 0,015006 | 96,284% | 0,020796 | 95,157% |
| Q4_K-Q8_0 | 20,543 GB | 0,015488 | 94,775% | 0,020343 | 95,657% | 0,027959 | 94,529% |
| IQ4_XS-Q8_0 | 19,536 GB | 0,017360 | 94,485% | 0,025865 | 95,392% | 0,029922 | 93,892% |
| Q3_K_M | 16,839 GB | 0,030494 | 92,819% | 0,029200 | 94,690% | 0,054484 | 92,206% |
| IQ3_XXS | 13,211 GB | 0,083193 | 87,853% | 0,117544 | 89,608% | 0,136249 | 86,961% |
| Q2_K | 12,291 GB | 0,107824 | 86,270% | 0,113427 | 89,294% | 0,171652 | 85,373% |
| IQ2_M | 11,523 GB | 0,134445 | 84,667% | 0,135428 | 87,588% | 0,204478 | 83,853% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor enlaza a un fichero BENCHMARKS.md con comparaciones frente a cuantizaciones rivales, no incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: desde 11,5 GB (IQ2_M) hasta 36,9 GB (Q8_0) solo para los pesos; hay que anadir la cache KV, que crece con el contexto y puede ser considerable a 128K o 256K.
- GPU de consumo: una RTX 4090 o RTX 3090 de 24 GB carga Q3_K_M (16,8 GB) con contexto de 128K; una RTX 5090 de 32 GB carga Q4_K_M (22,1 GB) con 128K.
- GPU profesionales y de centro de datos: RTX 6000 Ada o dos GPUs de 24 GB (48 GB) cargan Q8_0 con 128K; una H100 de 80 GB, una RTX PRO 6000 Blackwell de 96 GB, una B200 de 192 GB o una B300 de 288 GB cargan Q8_0 con 256K.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), M5 Ultra (256 GB y 512 GB) cargan Q8_0 con 256K.
- Opciones de despliegue: llama.cpp (`llama-cli -m ... --jinja`), y por el tag `endpoints_compatible`, servidores compatibles con la API de OpenAI; no se documentan vLLM ni TGI para estos ficheros GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas del modelo base ni de las alternativas en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (Xylolabs GGUF) | 34,66 mil millones | aproximadamente 3 mil millones | 128K-256K | Apache 2.0 | GGUF |
| Qwen3.6-35B-A3B (base, BF16) | 34,66 mil millones | aproximadamente 3 mil millones | no disponible | Apache 2.0 | safetensors |
| Cuantizaciones UD de Unsloth del mismo base | 34,66 mil millones | aproximadamente 3 mil millones | no disponible | Apache 2.0 | GGUF |

El autor referencia implicitamente las cuantizaciones UD de Unsloth al heredar sus tipos por tensor, y enlaza a BENCHMARKS.md para la comparacion de calidad, pero los datos de esa comparacion no estan en la informacion disponible.

## Limitaciones y advertencias

- La model card solo declara ingles y coreano; el rendimiento en castellano no esta documentado y podria degradarse respecto al modelo base.
- Las cuantizaciones agresivas (IQ2_M, Q2_K, IQ3_XXS) muestran una divergencia KL alta (0,134, 0,108 y 0,083 en WikiText-2) y un acuerdo top-1 por debajo del 90%, con riesgo de degradacion notable en tareas de razonamiento y codigo.
- No se incluye la capa MTP en ningun fichero, por lo que no se puede aprovechar la decodificacion multi-token prediction del modelo base.
- El repositorio omite el codificador de vision y el proyector: no sirve para tareas multimodales.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion proporcionada; como todo modelo generativo, existe riesgo de alucinacion, especialmente en las cuantizaciones de menor tamano.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.6-35B-A3B por si anade restricciones adicionales.
- El contexto de 256K solo es alcanzable en hardware de 80 GB o mas; en GPUs de 24-32 GB el autor limita la recomendacion a 128K.
- La ficha se basa en la model card del cuantizador; no se han verificado de forma independiente las metricas de KL ni el recuento de parametros activos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-GGUF/blob/main/LICENSE
- Codigo de llama.cpp referenciado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Comparativa de cuantizaciones: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-GGUF/blob/main/BENCHMARKS.md
