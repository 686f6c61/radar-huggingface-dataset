# tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ4_XS-2.27GB

## Resumen

Qwen3-4B-Instruct-2507-JEH-IQ4_XS-2.27GB es una cuantizacion GGUF del modelo Qwen3-4B-Instruct-2507, publicado por Qwen (Alibaba) y cuantizado por JE Horizon LLC (autor tjarvis91). El modelo base es un transformer denso de 4.022.468.096 parametros (aproximadamente 4B) orientado a generacion de texto conversacional e instrucciones, con licencia Apache 2.0. Esta version concreta aplica cuantizacion por matriz de importancia (imatrix) en formato IQ4_XS para reducir el fichero de pesos de 8.05 GB (FP16) a 2.27 GB, un factor de compresion de 3.55x.

El interes practico de esta ficha reside en que permite ejecutar un modelo de 4B con una ventana de contexto de 16.384 tokens en una GPU consumer de 8 GB de VRAM (probado en una RTX 5050) con un consumo de placa que alcanza 4.604 MiB en el pico. La model card reporta una perplexity de 11.3620 frente a 11.2169 del original FP16 (un incremento del 1.29%) y una velocidad mediana de generacion de 88.7 tokens/s en diez prompts cortos.

Es relevante para desarrolladores que necesitan desplegar un asistente conversacional local en hardware modesto sin renunciar a una perdida de calidad medible y pequena. No obstante, conviene senalar que se trata de un artefacto de cuantizacion de un tercero, no de un modelo original, y que la model card declara unicamente el idioma ingles en sus metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (configuracion documentada de ejecucion) |
| Tipos de cuantizacion | IQ4_XS con matriz de importancia (imatrix) |
| Idiomas soportados | en (segun metadatos del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico de 2.27 GB decimales) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de aproximadamente 4B parametros. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO en el modelo original; esa informacion corresponderia a la model card oficial de Qwen, que no forma parte de la informacion proporcionada. Por tanto, esos datos se consideran no disponibles en esta ficha.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: conversion de los pesos originales a GGUF en FP16 y posterior cuantizacion a IQ4_XS con llama-quantize, usando una calibracion imatrix guardada de 24 ventanas de 512 tokens cada una. El benchmark se realizo con llama.cpp build 12974 (commit 72a780e6a). No se documentan innovaciones arquitectonicas propias (atencion lineal, decodificacion especulativa, SSM) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el pipeline declarado text-generation y la etiqueta conversational.
- Seguimiento de instrucciones (modelo Instruct), con soporte de modo conversacional mediante la opcion -cnv de llama-cli.
- Razonamiento basico y matematicas: la model card reporta 10/10 respuestas correctas en prompts de matematicas, codigo y hechos en pruebas de humo.
- Generacion de codigo a nivel basico, incluida en las pruebas de humo del autor.
- Procesamiento de contexto largo: prefill de 15.872 tokens verificado, con ventana configurada de 16.384 tokens.
- Modo de razonamiento desactivable: la model card menciona la opcion --reasoning off en la linea de ejecucion (etiquetas think del modelo base).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: los metadatos declaran solo ingles; no hay evidencia de otros idiomas en la informacion disponible.
- Vision, audio: no soportado (modelo de texto).

## Casos de uso

- Asistente conversacional local en GPU de 8 GB: el modelo ocupa 2.27 GB de pesos y, con KV cache en F16 y flash attention, el pico de VRAM medido es de 4.604 MiB a 16.384 tokens, lo que deja margen en tarjetas de 8 GB para el resto del sistema.
- Chatbot de atencion al cliente con contexto largo: la ventana de 16.384 tokens permite mantener conversaciones multi-turno extensas o incluir documentacion de referencia en el prompt; el prefill de 15.872 tokens se proceso a 52.5 tokens/s en la prueba del autor.
- Generacion de codigo en entornos de desarrollo con GPU modesta: integrable en asistentes de IDE o scripts que se ejecuten en una RTX 5050 o similar, con velocidad mediana de 88.7 tokens/s en prompts cortos.
- Procesamiento por lotes de resumenes y clasificacion de texto: al caber en VRAM consumer, permite desplegar pipelines de inferencia local sin coste de API, aceptando el incremento de perplexity del 1.29% respecto al FP16.
- Prototipado e investigacion de cuantizacion: util como referencia reproducible del metodo imatrix IQ4_XS, con calibracion documentada (24 ventanas de 512 tokens) y comparativa de perplexity frente al original.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse con llama.cpp de forma local, los datos no salen del equipo, adecuado para datos sensibles que no pueden enviarse a APIs externas.
- Evaluacion de calidad de cuantizaciones: las pruebas de humo (10/10 correctas, sin bucles) sirven como punto de partida para validar si IQ4_XS es suficiente frente a Q4_K_M u otros formatos en una tarea concreta.

## Benchmarks y rendimiento

| Metrica | Original (FP16) | Este modelo (IQ4_XS) | Variacion |
|---|---:|---:|---:|
| Tamano de pesos (GB decimales) | 8.05 | 2.27 | 3.55x menor |
| Perplexity (WikiText-2, 8 ventanas de 512 tokens) | 11.2169 | 11.3620 | +1.29% |
| Prompts de humo correctos | no disponible | 10/10 | no disponible |
| Velocidad mediana de generacion (RTX 5050) | no disponible | 88.7 tokens/s | no disponible |
| Prefill (15.872 tokens) + generacion (16 tokens) | no disponible | 52.5 tokens/s | no disponible |
| Pico de VRAM de placa (16.384 tokens, RTX 5050) | no disponible | 4.604 MiB de 8.151 MiB | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son mediciones del autor de la cuantizacion, no evaluaciones independientes.

## Requisitos de hardware

- VRAM estimada: 2.27 GB solo para pesos; con KV cache F16 y flash attention a 16.384 tokens, el pico medido es de 4.604 MiB (KV buffer de 2.304 MiB). A contextos menores el consumo baja proporcionalmente.
- GPU recomendadas: RTX 5050 (verificada por el autor); cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070, etc.) deberia poder alojar el modelo con contexto completo. GPUs de datacenter (A100, H100) no son necesarias para este tamano.
- Cabe en GPU consumer: si, en tarjetas de 8 GB con margen (3.547 MiB libres en el pico segun el autor).
- Opciones de despliegue: llama.cpp (verificado, build 12974), llama-cli, y por compatibilidad de formato GGUF, servidores basados en llama.cpp como llama-server u Ollama (no verificado explicitamente en la model card).
- Latencia y throughput: 88.7 tokens/s medianos en generacion corta y 52.5 tokens/s en un prefill de 15.872 tokens mas 16 tokens generados, medidos en RTX 5050.
- Parametros de ejecucion documentados: -ngl 999 (todas las capas en GPU), -c 16384, -fa on, -ctk f16, -ctv f16, --reasoning off, -cnv.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Notas |
|---|---|---:|---|---|---|
| Este modelo (Qwen3-4B-Instruct-2507 IQ4_XS) | 4.02B | 16.384 | IQ4_XS imatrix, 2.27 GB | Apache 2.0 | Perplexity 11.3620; 88.7 tok/s en RTX 5050 |
| Qwen/Qwen3-4B-Instruct-2507 (original) | 4.02B | no disponible en esta ficha | FP16, 8.05 GB | Apache 2.0 | Perplexity 11.2169; referencia de calidad |
| Otras cuantizaciones GGUF del mismo base (Q4_K_M, Q5_K_M, etc.) | 4.02B | depende de la configuracion | GGUF, tamanos variables | Apache 2.0 | No se dispone de mediciones comparativas en la informacion proporcionada |

No se dispone de datos de benchmarks ni de mediciones de otras cuantizaciones del mismo modelo base en la informacion proporcionada, por lo que la comparativa cuantitativa con alternativas equivalentes se considera no disponible.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: el incremento de perplexity es del 1.29% frente al FP16; en tareas sensibles a precision (matematicas complejas, codigo largo) la degradacion puede ser mayor que la reflejada por la perplexity.
- Evaluacion limitada: las pruebas de humo son 10 prompts cortos; no hay evaluaciones estandar ni independientes que validen el rendimiento en produccion.
- Sesgos: no se documentan analisis de sesgo en la informacion proporcionada; al derivar del modelo base Qwen3, hereda los sesgos de sus datos de entrenamiento, no disponibles en esta ficha.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de 4B; no hay mediciones de factualidad en la informacion disponible.
- Idioma: los metadatos declaran solo ingles; el rendimiento en castellano no esta verificado y podria ser inferior al del modelo base en otros idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia incluido en el fichero LICENSE y atribuirse tanto a Qwen como a JE Horizon LLC.
- Artefacto de terceros: la cuantizacion la realiza JE Horizon LLC, no Qwen; la calidad y el soporte dependen del autor, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.
- Fecha de publicacion futura: el repositorio figura creado el 2026-12-12, lo que conviene verificar antes de adoptarlo en produccion.
- Contexto: 16.384 tokens es la configuracion documentada de ejecucion, no necesariamente el maximo del modelo base; no se especifica en la informacion disponible si el base soporta ventanas mayores.

## Enlaces

- Hugging Face: https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ4_XS-2.27GB
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Investigacion del autor: https://jehorizon.com/research/jeh-scope/
- Sitio del autor: https://jehorizon.com
- Codigo de investigacion: no disponible (la model card contiene un marcador sin resolver: {{GITHUB_RESEARCH_URL}})
