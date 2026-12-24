# Xylolabs/Phi-4-mini-instruct-MLX-8bit

## Resumen

Phi-4-mini-instruct-MLX-8bit es una cuantizacion en 8 bits del modelo microsoft/Phi-4-mini-instruct, realizada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo base es un transformer de la familia Phi-4 orientado a instrucciones, desarrollado por Microsoft, y esta cuantizacion concreta emplea cuantizacion afina de 8 bits con grupos de tamano 64 y normas, escalas y sesgos en BF16.

El problema que resuelve es el despliegue local de Phi-4-mini-instruct en equipos Mac con memoria unificada limitada: el repo ocupa 4,1 GB, lo que permite cargar el modelo en configuraciones de 16 GB de memoria unificada manteniendo una ventana de contexto de 32K segun la tabla de hardware del autor. Es relevante porque ofrece una alternativa de precision intermedia entre el modelo BF16 original y la cuantizacion de 4 bits del mismo autor, con metricas de fidelidad publicadas frente a la referencia BF16.

La ficha se centra en los datos disponibles en la informacion proporcionada; los parametros totales del modelo base no se detallan en el repositorio y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo phi3, segun tags del repo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 8-bit affine (grupo g=64, normas/escalas/sesgos en BF16); variante 4-bit OBS disponible del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base es microsoft/Phi-4-mini-instruct, un transformer de la familia Phi-4 etiquetado como phi3 en los tags del repositorio. Esta version concreta no ha sido entrenada de nuevo: es una cuantizacion post-entrenamiento del checkpoint `cfbefacb` del modelo base, realizada con cuantizacion afina de 8 bits con grupos de 64 elementos y parametros de normalizacion, escalas y sesgos mantenidos en BF16.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion destacable de esta publicacion es la propia cuantizacion MLX y la publicacion de metricas de fidelidad frente a la referencia BF16: divergencia KL media de 0,077579 y acuerdo top-1 del 86,05 % en WikiText-2, y KL de 0,112911 con acuerdo top-1 del 83,14 % en prosa reservada.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Instrucciones en formato de chat, heredadas del modelo base Phi-4-mini-instruct.
- Ejecucion local en Apple Silicon mediante MLX y mlx-lm.
- Ventana de contexto de 32K segun la tabla de hardware del autor.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.generate` en equipos con 16 GB o mas de memoria unificada, gestionando conversaciones multi-turno con hasta 32K de contexto sin depender de la nube.
- Prototipado de aplicaciones de IA en Apple Silicon: desarrolladores que quieran integrar un modelo de instrucciones en apps macOS o iOS mediante MLX pueden usar esta cuantizacion de 8 bits como opcion de mayor fidelidad que la de 4 bits.
- Evaluacion comparativa de cuantizaciones: el repo publica metricas KL y top-1 frente a BF16, lo que permite usarlo como referencia en estudios de degradacion por cuantizacion en pipelines de investigacion.
- Generacion de texto en entornos con memoria limitada: con 4,08 GB de pesos, cabe en MacBook Air o Mac mini de 16 GB, adecuado para tareas de redaccion, resumen o clasificacion en local.
- Procesamiento de documentos largos: la ventana de 32K permite resumir o extraer informacion de documentos extensos en una sola pasada en equipos de escritorio Mac.
- Desarrollo offline y privacidad: al ejecutarse integramente en local, es adecuado para flujos donde los datos no pueden salir del dispositivo, como analisis de texto interno o prototipos con datos sensibles.

## Benchmarks y rendimiento

Metricas de fidelidad publicadas por el autor frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,08 GB | 0,077579 | 86,05 % | 0,112911 | 83,14 % |
| Xylolabs MLX 4-bit (OBS) | 2,55 GB | 0,106258 | 83,59 % | 0,139254 | 81,32 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: la tabla del autor indica que la cuantizacion de 8 bits cabe con contexto de 32K en MacBook Air o Mac mini con 16 GB, y en configuraciones superiores de 24, 36, 48, 64, 128 y 256 GB (MacBook Pro, Mac Studio, Mac Studio Ultra).
- Tamano de pesos: 4,08 GB en disco; el repo completo ocupa 4,1 GB.
- GPU: disenado para Apple Silicon con MLX; no se proporcionan requisitos para GPU NVIDIA o AMD.
- Despliegue: libreria MLX y mlx-lm (`mlx_lm.generate --model Xylolabs/Phi-4-mini-instruct-MLX-8bit --prompt "Hello"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-instruct-MLX-8bit | no disponible | 32K | 4,08 GB | MIT | Cuantizacion 8-bit MLX, KL 0,0776 en WikiText-2 |
| Xylolabs/Phi-4-mini-instruct-MLX-4bit | no disponible | no disponible | 2,55 GB | MIT | Cuantizacion 4-bit OBS, KL 0,1063 en WikiText-2 |
| microsoft/Phi-4-mini-instruct | no disponible | no disponible | no disponible | MIT | Modelo base en BF16 de referencia |

## Limitaciones y advertencias

- Al ser una cuantizacion de 8 bits, existe degradacion respecto a BF16: acuerdo top-1 del 86,05 % en WikiText-2 y del 83,14 % en prosa reservada.
- El modelo esta empaquetado para MLX y Apple Silicon; no es directamente utilizable en otros runtimes sin conversion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni capacidades de tool calling del modelo base en la documentacion proporcionada.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base microsoft/Phi-4-mini-instruct.
- El recuento de parametros no esta verificado en el repositorio; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La fecha de creacion del repo (2026-12-03) es la indicada en los metadatos; conviene comprobar la vigencia del checkpoint base `cfbefacb`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Variante 4-bit del autor: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-mini-instruct-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
