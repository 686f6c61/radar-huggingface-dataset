# Xylolabs/Qwen4-35B-A3B-MLX-8bit

## Resumen

Qwen4-35B-A3B-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen/Qwen4-35B-A3B, realizada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX. Se trata de una conversion de pesos a formato MLX con cuantizacion de 8 bits, manteniendo unicamente los pesos de texto: el codificador de vision y el modulo MTP del modelo original se han omitido, por lo que esta variante es exclusivamente de texto.

El modelo base, Qwen4-35B-A3B, pertenece a la serie Qwen4 de Alibaba y emplea una arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token. La familia Qwen4 se caracteriza por combinar atencion lineal con atencion dispersa, n-gram embeddings y una ventana de contexto nativa de 1.000.000 de tokens, orientada a cargas de trabajo agenticas de largo horizonte.

La relevancia de esta ficha radica en que ofrece una via de despliegue local en equipos Apple Silicon con memoria unificada, algo que el modelo original en BF16 no permite en configuraciones de 64 GB. El repositorio ocupa 59,4 GB y la model card documenta requisitos de memoria y perdida de precision frente a la referencia BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con atencion lineal y atencion dispersa (qwen4_moe) |
| Parametros totales | 35.000 millones (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3.000 millones (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | 1.000.000 de tokens en el modelo base; la model card indica 128K con 128 GB de memoria unificada y 256K con 256 GB |
| Tipos de cuantizacion | 8 bits (variante publicada); la misma serie incluye 6, 4 y 3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (59,35 GB en el repo) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un modelo de lenguaje causal con arquitectura MoE que combina atencion lineal y atencion dispersa. Segun la model card del modelo original, esta hibridacion reduce el coste de cache y acelera la inferencia en secuencias largas, lo que permite una ventana de contexto nativa de 1.000.000 de tokens. Ademas, incorpora n-gram embeddings para mejorar la calidad sin incrementar el computo ni la memoria del acelerador. El modelo original incluye un codificador de vision y un modulo MTP (multi-token prediction), ambos ausentes en esta cuantizacion.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del modelo original menciona que Qwen4 se ha entrenado con tecnicas orientadas a capacidades agenticas de largo horizonte y a la eficiencia de tokens, reduciendo el numero de rondas de interaccion y la longitud del razonamiento, pero no se aportan cifras concretas.

En cuanto al proceso de cuantizacion, Xylolabs convirtio los pesos de texto a MLX y los cuantizo a 8 bits. La model card publica metricas de divergencia KL frente a la referencia BF16 medidas en mlx-lm sobre WikiText-2, un conjunto de chat y un conjunto held-out con contenido en coreano, codigo y prosa. Para la variante de 8 bits se reportan valores de KL de 0,026875 en WikiText-2, 0,012320 en chat y 0,027814 en held-out, con una tasa de coincidencia top-1 del 93,37 %, 94,05 % y 94,05 % respectivamente, y una verificacion "7-Q" de 7/7.

## Capacidades

- Generacion de texto conversacional y continuacion de secuencias, segun el pipeline declarado (text-generation).
- Razonamiento y resolucion de tareas de conocimiento general, heredados del modelo base Qwen4-35B-A3B.
- Capacidades agenticas de largo horizonte, segun la documentacion del modelo base, orientadas a flujos de trabajo sostenidos.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales, segun la model card del modelo original.
- Soporte de tool calling y function calling a traves de la API oficial de Qwen Cloud para el modelo base; no se documenta en esta cuantizacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada; el conjunto held-out de evaluacion incluye coreano, pero no se especifica la lista de idiomas soportados.
- Sin vision: el codificador de vision se ha omitido en esta cuantizacion, por lo que no procesa imagenes.
- Sin modulo MTP: la prediccion multi-token del modelo original no esta incluida.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el modelo esta pensado para ejecutarse en Mac Studio con 128 GB o 256 GB de memoria unificada mediante mlx-lm, lo que permite disponer de un MoE de 35.000 millones de parametros en local sin GPU dedicada.
- Asistente de programacion en el puesto de trabajo: con 128K de contexto en un Mac Studio de 128 GB, el modelo puede mantener el contexto de un repositorio mediano y generar codigo en un flujo interactivo con mlx_lm.generate.
- Procesamiento de documentos largos: la ventana de contexto extendida del modelo base (hasta 256K en configuraciones de 256 GB) permite resumir o consultar documentos extensos, aunque la cuantizacion de 8 bits introduce una divergencia KL de 0,027814 en el conjunto held-out.
- Prototipado de agentes en local: las capacidades agenticas del modelo base y su eficiencia de tokens lo hacen adecuado para probar flujos multi-paso en un entorno de desarrollo antes de migrar a la API de Qwen Cloud.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas de KL y top-1 para 8, 6, 4 y 3 bits, lo que permite a un equipo decidir el equilibrio entre memoria y fidelidad para su hardware concreto.
- Generacion de codigo en pipelines offline: al no requerir conectividad ni servicio externo, puede integrarse en scripts de generacion de codigo o documentacion ejecutados en una estacion de trabajo Apple Silicon.
- Chat conversacional de uso personal: el modelo esta etiquetado como conversacional y puede servir como asistente local en un Mac con 128 GB o mas de memoria unificada.

## Benchmarks y rendimiento

La model card de la cuantizacion publica metricas de fidelidad frente a la referencia BF16 en mlx-lm, no benchmarks de tareas estandar como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 | 7-Q check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 59,35 GB | 0,026875 | 93,37 % | 0,012320 | 0,027814 | 94,05 % | 7/7 |
| Xylolabs MLX-6bit | 46,17 GB | 0,029675 | 93,21 % | 0,015203 | 0,033112 | 93,65 % | 7/7 |
| Xylolabs MLX-4bit | 34,81 GB | 0,053613 | 90,36 % | 0,031849 | 0,063852 | 91,72 % | 6/7 |
| Xylolabs MLX-3bit | 27,76 GB | 0,116015 | 86,54 % | 0,066542 | 0,156930 | 86,83 % | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: el archivo de 8 bits ocupa 59,3 GB. La model card indica que no cabe en MacBook Pro o Mac mini con 48 GB ni en MacBook Pro o Mac Studio con 64 GB de memoria unificada.
- Mac Studio M5 Max con 128 GB de memoria unificada: cabe con 128K de contexto.
- Mac Studio M5 Ultra con 256 GB de memoria unificada: cabe con 256K de contexto.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles; el formato MLX esta orientado a Apple Silicon.
- Despliegue: requiere mlx >= 0.32.5 y mlx-lm con soporte para Qwen4 (PR #2140). El comando de ejemplo de la model card es `mlx_lm.generate --model Xylolabs/Qwen4-35B-A3B-MLX-8bit --prompt "Hello"`.
- Alternativas de cuantizacion para hardware mas limitado: las variantes de 6 bits (46,17 GB), 4 bits (34,81 GB) y 3 bits (27,76 GB) de la misma serie, con la perdida de precision documentada en la tabla anterior.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-MLX-8bit | 35B totales / 3B activos (segun nombre) | 128K con 128 GB; 256K con 256 GB | Apache 2.0 | Hugging Face, formato MLX | Solo texto; sin vision ni MTP |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (segun nombre) | 1.000.000 nativo | Apache 2.0 | Hugging Face, Transformers, vLLM, SGLang, TokenSpeed | Modelo base en BF16; incluye vision y MTP |
| Xylolabs/Qwen4-35B-A3B-MLX-6bit | 35B totales / 3B activos (segun nombre) | no disponible | Apache 2.0 | Hugging Face, formato MLX | 46,17 GB; KL de 0,029675 en WikiText-2 |
| Xylolabs/Qwen4-35B-A3B-MLX-4bit | 35B totales / 3B activos (segun nombre) | no disponible | Apache 2.0 | Hugging Face, formato MLX | 34,81 GB; KL de 0,053613 en WikiText-2 |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sin vision: el codificador de vision del modelo base se ha omitido, por lo que esta cuantizacion no puede procesar imagenes.
- Sin modulo MTP: no incluye la prediccion multi-token del modelo original.
- Ventana de contexto reducida frente al modelo base: la model card indica 128K con 128 GB y 256K con 256 GB, frente a los 1.000.000 de tokens nativos del modelo base.
- Perdida de precision: la cuantizacion de 8 bits introduce una divergencia KL de 0,026875 en WikiText-2 y de 0,027814 en el conjunto held-out frente a BF16, con una coincidencia top-1 del 93,37 % y 94,05 %.
- Requisito de hardware elevado: 59,3 GB de pesos exigen al menos 128 GB de memoria unificada en Apple Silicon; no cabe en configuraciones de 48 GB ni 64 GB.
- Dependencia de software: requiere mlx >= 0.32.5 y una version de mlx-lm con el PR #2140, lo que puede implicar instalacion desde una rama de desarrollo.
- Idiomas soportados: no disponibles; el conjunto held-out incluye coreano, pero no se documenta la cobertura linguistica.
- Riesgo de alucinacion: no se documenta en la informacion disponible; al tratarse de un modelo de lenguaje generativo, el riesgo existe y debe mitigarse con verificacion en produccion.
- Sesgos conocidos: no disponibles.
- Licencia: Apache 2.0, permisiva para uso comercial, con los avisos de licencia incluidos en el repositorio.
- Alcance del recuento de parametros: el tamano de 35B totales y 3B activos procede del nombre del modelo y no esta verificado; no debe inferirse el uso de VRAM a partir de el.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de Xylolabs con los scripts de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- PR de mlx-lm con soporte para Qwen4: https://github.com/ml-explore/mlx-lm/pull/2140
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Servicio Qwen Cloud: https://www.qwencloud.com
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-8bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-8bit/blob/main/accuracy-by-size.csv
