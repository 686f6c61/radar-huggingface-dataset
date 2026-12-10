# Xylolabs/gemma-4-26B-A4B-it-GGUF

## Resumen

Gemma 4 26B-A4B-it es la variante de instrucciones de la familia Gemma 4, desarrollada por Google DeepMind. Se trata de un modelo multimodal (texto e imagen) con arquitectura de mezcla de expertos (MoE), 25.233 millones de parametros totales y unos 4.000 millones de parametros activos por token, lo que explica el sufijo A4B. La ficha que nos ocupa es la cuantizacion GGUF publicada por Xylolabs, pensada para su uso con llama.cpp y con la torre de vision separada en archivos mmproj opcionales.

El modelo resuelve el problema de desplegar un modelo de razonamiento multilingue de calidad en hardware de consumo y estaciones de trabajo, manteniendo buena parte de la capacidad del modelo original de Google a un coste de memoria muy inferior. La cuantizacion se apoya en una importance matrix propia y ofrece ocho niveles de compresion entre Q2_K (11,9 GB) y Q8_0 (26,9 GB), con metricas de divergencia KL y acuerdo top-1 frente al modelo BF16 de referencia.

Es relevante ahora porque combina tres factores poco habituales en el ecosistema abierto: licencia Apache 2.0 en el modelo base y en la cuantizacion, soporte multimodal con llama.cpp y un tamaño que cabe en una unica RTX 4090 a 32K de contexto. La ficha incluye ademas una guia de asignacion de archivo por hardware y un informe tecnico publico en arXiv.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal texto-imagen |
| Parametros totales | 25.233.142.046 (25,2 B) |
| Parametros activos | Aproximadamente 4 B por token (denominacion A4B) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en la model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K, mas BF16 y Q8_0 para el proyector multimodal |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de 25,2 B de parametros totales y enrutamiento que activa en torno a 4 B por token, lo que reduce el coste computacional por paso manteniendo la capacidad de representacion de un modelo mucho mayor. Es multimodal: procesa texto e imagen; segun la model card original, las variantes E2B, E4B y 12B de la familia anaden tambien audio, capacidad que no se documenta para esta variante de 26B. La cuantizacion de Xylolabs omite la torre de vision del archivo principal y la distribuye en archivos mmproj independientes (BF16 de 1,195 GB y Q8_0 de 0,806 GB) para usarla con `llama-mtmd-cli`.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF o DPO) no estan disponibles en la informacion proporcionada; la model card remite al informe tecnico en arXiv. La innovacion destacable de esta publicacion es la cuantizacion con importance matrix propia (archivo `.imatrix` de 113,89 MB) y la publicacion de metricas de fidelidad frente a BF16, con KL de 0,6 a 1,0 en texto crudo y valores mucho mas bajos (0,0077 en Q8_0) sobre plantilla de chat.

## Capacidades

- Generacion de texto conversacional con plantilla de chat compatible con `--jinja` en llama.cpp.
- Razonamiento y respuesta a instrucciones en el modo de instrucciones del modelo base.
- Procesamiento de imagenes mediante el proyector multimodal opcional.
- Generacion de codigo y matematicas, heredada del modelo base de Google DeepMind.
- Soporte multilingue segun el modelo base, aunque la lista concreta de idiomas no esta disponible.
- Integracion con endpoints compatibles con la API de OpenAI (etiqueta `endpoints_compatible`).
- Capacidades de tool calling y agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: con Q4_K_M (17,7 GB) cabe en una RTX 4090 o 3090 de 24 GB y permite desplegar un chatbot privado con 32K de contexto sin depender de la nube.
- Analisis de documentos e imagenes en estacion de trabajo: usando el archivo mmproj Q8_0 junto al modelo cuantizado se pueden procesar capturas, diagramas o paginas escaneadas con `llama-mtmd-cli` en una unica maquina.
- Generacion de codigo en pipelines de desarrollo: el modelo puede servir como backend local de autocompletado y explicacion de codigo en entornos con requisitos de confidencialidad, al no requerir salida de datos.
- Prototipado de agentes y automatizaciones: el formato GGUF y la compatibilidad con endpoints permiten integrarlo en orquestadores que hablan la API de OpenAI sin reescribir el cliente.
- Investigacion en eficiencia de cuantizacion: las tablas de KL y top-1 por archivo permiten elegir el nivel de compresion segun el presupuesto de memoria y medir el impacto real en la calidad.
- Despliegue en hardware unificado: en Mac Studio con memoria unificada de 128 GB o superior, o en DGX Spark, se puede ejecutar Q8_0 a 32K de contexto con un solo equipo.
- Servicio de inferencia en servidor: en una H100, H200 o B200 se puede servir Q8_0 con llama.cpp o vLLM para cargas concurrentes moderadas.

## Benchmarks y rendimiento

La model card de Xylolabs publica metricas de fidelidad de la cuantizacion frente al modelo BF16, no benchmarks de capacidad (MMLU, HumanEval, GSM8K). Se reproducen a continuacion los datos disponibles.

| Archivo | Tamano | KL plantilla de chat | Top-1 plantilla | KL WikiText-2 | Top-1 WikiText-2 | KL chat crudo | Top-1 chat crudo | KL held-out | Top-1 held-out | Verificacion |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 26,860 GB | 0,007752 | 96,991% | 0,734945 | 74,824% | 0,656015 | 77,490% | 0,959860 | 72,059% | 7/7 |
| Q6_K | 23,172 GB | 0,008201 | 97,065% | 0,761321 | 74,304% | 0,657585 | 76,882% | 1,044788 | 70,902% | 7/7 |
| Q5_K_M | 19,882 GB | 0,012776 | 96,673% | 0,894163 | 72,637% | 0,704299 | 76,275% | 1,189361 | 68,922% | 7/7 |
| Q4_K_M | 17,725 GB | 0,020625 | 95,572% | 0,995949 | 70,216% | 0,893623 | 73,863% | 1,197674 | 67,745% | 7/7 |
| Q4_K_S | 16,440 GB | 0,021641 | 95,377% | 1,025057 | 70,010% | 0,919036 | 72,667% | 1,276607 | 67,078% | 7/7 |
| IQ4_XS | 14,965 GB | 0,030095 | 94,154% | 1,213326 | 67,284% | 1,059041 | 71,686% | 1,475098 | 63,824% | 7/7 |
| Q3_K_M | 14,386 GB | 0,061478 | 92,490% | 1,425497 | 63,765% | 1,345543 | 67,843% | 1,786277 | 60,373% | 7/7 |
| Q2_K | 11,872 GB | 0,169775 | 86,840% | 2,265193 | 53,529% | 2,124483 | 58,647% | 2,955757 | 48,333% | 7/7 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde 11,9 GB (Q2_K) hasta 26,9 GB (Q8_0) solo para los pesos; hay que anadir la cache KV para la ventana de contexto, por lo que a 32K conviene reservar varios GB adicionales.
- GPU de consumo: una RTX 4090 o RTX 3090 de 24 GB ejecuta Q4_K_M (17,7 GB) a 32K de contexto; una RTX 5090 de 32 GB permite subir a Q6_K (23,2 GB).
- GPU de estacion de trabajo: RTX 6000 Ada o dos GPU de 24 GB en paralelo admiten Q8_0 (26,9 GB).
- GPU de centro de datos: una H100 de 80 GB, H200 de 141 GB, B200 de 192 GB o B300 de 288 GB ejecutan Q8_0 a 32K sin problemas.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y M5 Ultra (256 o 512 GB) pueden ejecutar Q8_0 a 32K.
- Opciones de despliegue: llama.cpp (version `caea914e9d05153aa32b96a846dca543e7cb16be` o superior), `llama-server` con `--jinja -ngl 99 -c 32768`, y `llama-mtmd-cli` para entrada multimodal con `--mmproj`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B-it (esta cuantizacion) | 25,2 B totales, ~4 B activos | 32K | Apache 2.0 | GGUF | Multimodal texto-imagen, 8 niveles de cuantizacion, imatrix propia |
| Modelo base google/gemma-4-26B-A4B-it | 25,2 B totales, ~4 B activos | No disponible | Apache 2.0 | Safetensors | Referencia BF16, incluye torre de vision integrada |
| Otras cuantizaciones GGUF del mismo modelo base | 25,2 B totales, ~4 B activos | 32K | Apache 2.0 | GGUF | Sin datos de fidelidad publicados en la informacion disponible |

No se dispone de datos de rendimiento de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La torre de vision no esta incluida en el archivo principal; sin pasar `--mmproj` el modelo solo procesa texto.
- El nivel Q2_K degrada notablemente la fidelidad: KL de 0,17 en plantilla de chat y top-1 del 86,8%, frente al 97,0% de Q6_K; no es recomendable para produccion.
- La ventana de contexto recomendada es de 32K; no se documenta soporte para contextos mayores en esta cuantizacion.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- La lista de idiomas soportados no esta disponible.
- Aunque la licencia es Apache 2.0, conviene revisar el archivo NOTICE del repositorio para conocer las atribuciones exigidas.
- Requiere una version reciente de llama.cpp (commit indicado o posterior); versiones anteriores pueden no cargar correctamente el modelo.
- El rendimiento real en produccion depende del backend y del hardware; no se publican cifras de latencia ni throughput.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub de Google Gemma: https://github.com/google-gemma
- Licencia del modelo: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
