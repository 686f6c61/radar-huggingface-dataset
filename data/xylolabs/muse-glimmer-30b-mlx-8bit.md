# Xylolabs/Muse-Glimmer-30B-MLX-8bit

## Resumen

Muse-Glimmer-30B-MLX-8bit es una cuantizacion a 8 bits en formato MLX del modelo base meta-models/Muse-Glimmer-30B, publicada por Xylolabs el 4 de diciembre de 2026 y actualizada el 26 de diciembre del mismo ano. Su proposito es permitir la inferencia del modelo original de 30.000 millones de parametros en hardware Apple Silicon mediante la libreria ml-explore/mlx-lm, reduciendo el peso del repositorio a 29,6 GB frente al checkpoint en BF16 de referencia.

La relevancia de esta publicacion radica en que la cuantizacion emplea cuantizacion afin de 8 bits con grupo de 64 y mantiene las normas, escalas y sesgos en BF16, lo que segun la model card reduce la divergencia KL media frente a la referencia BF16 a 0,001147 en WikiText-2, con una tasa de acuerdo top-1 del 98,63 %. Es una alternativa practica para desarrolladores que quieren ejecutar un modelo conversacional de 30B en Mac con 48 GB o mas de memoria unificada sin salir del ecosistema MLX.

Xylolabs publica ademas una variante de 4 bits con cuantizacion OBS de 16,07 GB, de modo que la ficha del modelo forma parte de una familia de cuantizaciones con distintos compromisos de tamano y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada |
| Parametros totales | No disponible (el modelo base se denomina Muse-Glimmer-30B, pero la model card no detalla el recuento verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 32K segun la tabla de hardware de la model card |
| Tipos de cuantizacion | 8 bits afin, grupo de 64, con normas, escalas y sesgos en BF16; existe una variante complementaria de 4 bits con cuantizacion OBS publicada por el mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria mlx, repo de 29,6 GB) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base meta-models/Muse-Glimmer-30B, mas alla de que es un modelo de generacion de texto y conversacional segun las etiquetas de Hugging Face (pipeline text-generation, tags conversational y muse_glimmer). Tampoco hay datos sobre la composicion del dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

En lo relativo a la cuantizacion, la model card indica que la conversion a 8 bits emplea cuantizacion afin con tamano de grupo 64, manteniendo las normas, las escalas y los sesgos en precision BF16 para limitar la degradacion. Se evalua la fidelidad frente al checkpoint BF16 del modelo base (revision `1297fd7d`) usando divergencia KL media y acuerdo top-1 en WikiText-2 y en prosa reservada, con los resultados que se muestran mas abajo. La model card apunta a la existencia de un fichero BENCHMARKS.md con datos completos y a una variante de 4 bits con cuantizacion OBS (16,07 GB) para comparar los compromisos de tamano.

## Capacidades

- Generacion de texto y uso conversacional, segun las etiquetas del repositorio (`text-generation`, `conversational`).
- Cuantizacion optimizada para el framework MLX de Apple, orientada a inferencia local en Mac con memoria unificada.
- Integracion con mlx-lm mediante una linea de comando documentada en la model card (`mlx_lm.generate --model Xylolabs/Muse-Glimmer-30B-MLX-8bit --prompt "Hello"`).
- Flujo de trabajo asistido por agentes: la model card propone un prompt para que un agente de programacion ejecute el modelo siguiendo las instrucciones de inicio rapido ("Slowstart for humans").
- No disponible: soporte de tool calling, capacidades de agente multi-paso, capacidades multimodales o modo de razonamiento, que no se detallan en la informacion proporcionada.
- No disponible: capacidades multilingues especificas, ya que el campo de idiomas del repositorio figura como no disponible.

## Casos de uso

- Inferencia local de un modelo de 30B en Mac: con 48 GB o mas de memoria unificada el modelo cabe en un MacBook Pro, Mac mini o Mac Studio con contexto de 32K, lo que permite ejecutar generacion de texto completamente local sin depender de GPU dedicada.
- Desarrollo y depuracion de aplicaciones conversacionales en Apple Silicon: al estar integrado en mlx-lm, se puede arrancar con una sola linea de comandos y probar prompts antes de mover la aplicacion a produccion.
- Agentes de programacion sobre el modelo: la model card incluye un prompt pensado para que un agente de codigo ejecute y verifique la puesta en marcha del modelo, util en entornos de desarrollo asistidos por agentes.
- Evaluacion de calidad de cuantizaciones: los datos de KL y acuerdo top-1 frente a BF16 permiten a investigadores comparar la variante de 8 bits contra la de 4 bits OBS y decidir el compromiso entre 29,60 GB y 16,07 GB segun la memoria disponible.
- Prototipado de asistentes de texto sin conexion: con contexto de 32K, el modelo puede gestionar conversaciones de varios turnos y documentos de longitud media en escenarios donde no se desea enviar datos a la nube.
- Comparacion de despliegue Apple frente a GPU: para equipos que barajan despliegues locales en Mac frente a estaciones con aceleradores, las cifras de la tabla de hardware permiten planificar que configuraciones (48, 64, 128 o 256 GB) cubren el modelo con 32K de contexto.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a la referencia BF16 del modelo base, no benchmarks de tareas (no hay MMLU, HumanEval ni GSM8K en la informacion proporcionada).

| Version | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (8 bits afines, g=64, normas/escalas/sesgos BF16) | 29,60 GB | 0,001147 | 98,63 % | 0,001155 | 98,68 % |
| Xylolabs MLX 4-bit (OBS) | 16,07 GB | 0,019384 | 94,56 % | 0,019767 | 94,45 % |

No se han publicado resultados de benchmarks de calidad de tareas en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio en 8 bits: 29,60 GB de pesos.
- Memoria unificada necesaria segun la model card: MacBook Pro / Mac mini con 48 GB, MacBook Pro / Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB; en todas las configuraciones indicada una ventana de contexto de 32K.
- Hardware Apple Silicon exclusivamente: el formato es MLX y la libreria asociada es mlx-lm, por lo que no se documenta despliegue en GPU NVIDIA o AMD en la informacion proporcionada.
- Alternativa de menor huella: la variante de 4 bits OBS del mismo autor ocupa 16,07 GB, lo que permite ejecutar el modelo en Mac con menos memoria a costa de menor fidelidad frente a BF16.
- Opciones de despliegue documentadas: ml-explore/mlx-lm; la model card enlaza tambien una guia de ejecucion en modelzoo.xylolabs.com. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay en la informacion proporcionada modelos alternativos con datos verificables de parametros, contexto, rendimiento y licencia. La unica comparacion posible es entre las cuantizaciones del mismo modelo base:

| Modelo | Tamano | Fidelidad frente a BF16 (WikiText-2 top-1) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Xylolabs/Muse-Glimmer-30B-MLX-8bit | 29,60 GB | 98,63 % | Apache 2.0 | Hugging Face, 660 descargas |
| Xylolabs/Muse-Glimmer-30B-MLX-4bit (OBS) | 16,07 GB | 94,56 % | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-30B (BF16, referencia) | No disponible | Referencia | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce una divergencia medida de 0,001147 (KLWikiText-2) y 0,001155 (KL en prosa reservada) frente a BF16; aunque es pequena, no es una replica exacta del modelo original.
- La model card no documenta sesgos conocidos, riesgos de alucinacion, idiomas soportados ni restricciones de uso, por lo que el modelo debe probarse en el dominio objetivo antes de llevarlo a produccion.
- Requiere exclusivamente hardware Apple Silicon y la libreria MLX; no hay soporte documentado para vLLM, llama.cpp, Ollama u otros servidores de inferencia.
- La licencia Apache 2.0 del repositorio permite uso comercial y modificaciones, pero la model card no detalla las condiciones aplicables al modelo base meta-models/Muse-Glimmer-30B, que conviene verificar.
- El recuento de parametros figura como no verificado en los metadatos de Hugging Face; el nombre "30B" no debe usarse para derivar el tamano exacto de pesos ni la VRAM.
- La lista de hardware de la model card solo cubre configuraciones de 48 GB o mas para la version de 8 bits; en equipos con menos memoria hay que recurrir a la variante de 4 bits.
- El idioma de la interfaz y la documentacion no esta indicado; la calidad en castellano es una incognita no medida.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Variante de 4 bits: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-4bit
- Guia de ejecucion en modelzoo: https://modelzoo.xylolabs.com/m/muse-glimmer-30b-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks del repository: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-8bit/blob/main/BENCHMARKS.md
