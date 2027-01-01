# Xylolabs/Qwen3.8-27B-GGUF

## Resumen

Xylolabs/Qwen3.8-27B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Qwen/Qwen3.8-27B, publicada por Xylolabs para su uso con llama.cpp (build b12343 o posterior) sobre CUDA, Metal o CPU. El modelo base es un modelo multimodal de 26.895.998.464 parametros con soporte de entrada de imagen y texto (pipeline `image-text-to-text`), orientado a conversacion con capacidad de razonamiento opcional.

La relevancia de esta publicacion reside en la matriz de cuantizaciones con calidad medida: el autor publica valores de divergencia KL frente a WikiText-2, a un conjunto de validacion held-out y a un conjunto de chat para cada variante, desde Q8_0 (29,047 GB) hasta IQ1_S (6,192 GB). Esto permite elegir el archivo en funcion de la memoria disponible sin perder capacidad de contexto, con recomendaciones explicitas por nivel de VRAM (12 GB hasta 48 GB o mas).

Ademas, los archivos de Q2_K a Q8_0 incluyen la cabeza MTP (multi-token prediction) del modelo base, desactivada por defecto, que habilita decodificacion especulativa en llama.cpp b13589 o posterior. El autor reporta 90 tok/s en decodificacion plana y una mejora de 1,66x con MTP sobre una NVIDIA H200 con Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de entrada imagen-texto; se infiere transformer, no confirmado en la informacion) |
| Parametros totales | 26.895.998.464 (26,9 mil millones) |
| Parametros activos | no aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | Las recomendaciones de hardware indican 32K para 12-24 GB, 64K para 32 GB y 256K para 48 GB o mas; el quickstart usa `-c 8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS (imatrix), Q3_K_M, IQ3_M, IQ3_S, Q2_K, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | en, ko (ingles y coreano, segun metadatos del Hub y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b12343 o posterior) |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base Qwen/Qwen3.8-27B mas alla de su naturaleza multimodal: acepta texto e imagenes como entrada (`image-text-to-text`) y dispone de un proyector de imagen (`mmproj`, referenciado en los comandos de llama.cpp con `--no-mmproj` y en el calculo de memoria junto a la cache KV). Tambien se menciona una cabeza MTP (multi-token prediction) que forma parte del modelo base y que, segun el autor, "esta integrada" en los archivos de Q2_K a Q8_0 y desactivada por defecto.

Sobre el entrenamiento no hay datos en la informacion disponible: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otro tipo de alineamiento. Tampoco se documenta ninguna innovacion de arquitectura concreta (attention lineal, SSM, etc.). Lo unico verificable tecnicamente en esta ficha es el proceso de cuantizacion: conversion de los pesos a GGUF y cuantizacion por parte de Xylolabs, con variantes de imatrix (marcadas como `imatrix` en los tags del Hub) y medicion de divergencia KL frente al modelo original para cada nivel de compresion. La model card advierte de que, para los archivos marcados con daga (Q4_K_M, Q4_K_S, Q3_K_M, IQ3_M, IQ3_S, Q2_K), los datos de calibracion solapan con el texto de prueba de chat, por lo que esas cifras de "Chat KL" no son comparables de forma limpia con las demas.

## Capacidades

- Acepta entradas de imagen y texto (`image-text-to-text`), con proyector de imagen separado gestionado por llama.cpp.
- Generacion de texto conversacional multi-turno (tag `conversational`).
- Modo de razonamiento activable o desactivable: la model card indica que se puede responder sin razonamiento con `--chat-template-kwargs '{"enable_thinking":false}'`, lo que implica que el modelo base soporta etiquetas think internas.
- Decodificacion especulativa mediante la cabeza MTP incluida (en Q2_K a Q8_0), con tipo `draft-mtp` y hasta 3 tokens borrador (`--spec-draft-n-max 3`).
- Soporte de plantilla de chat con modo `--jinja` en llama.cpp, necesario para el correcto funcionamiento del formato conversacional.
- Idiomas: ingles y coreano.
- No se documenta en la informacion disponible si el modelo soporta tool calling, function calling, agentes o matematicas de forma explicita.

## Casos de uso

- Inferencia en equipos de consumo con 12 GB de VRAM: usar `IQ2_XS` (7,6 GB) con contexto de 32K para despliegues de chat en portatiles con GPU de 12 GB, donde la alternativa seria no poder ejecutar el modelo.
- Despliegue en estaciones de trabajo con 24 GB: `Q5_K_M` (19,9 GB) con contexto de 32K es la recomendacion del autor para GPUs de 24 GB, util para asistentes conversacionales con soporte de imagen.
- Servidor con 48 GB o mas: `Q8_0` (29,0 GB) con contexto de 256K habilitado por la recomendacion de la model card, apropiado para procesar documentos largos o conversaciones extensas con imagenes.
- Inferencia acelerada con MTP en H200: con `Q4_K_M` y decodificacion especulativa se reportan 90 tok/s en decodificacion plana y 1,66x con MTP, escenario pensado para cargas de generacion de alta concurrencia.
- Ejecucion en CPU o Metal sin GPU dedicada: llama.cpp cubre CUDA, Metal y CPU, por lo que las cuantizaciones de menor bit (IQ2_XXS, IQ1_M) permiten ejecutar el modelo en maquinas sin GPU dedicada cuando la memoria es el limitante.
- Integracion en pipelines con `llama-server` y plantilla Jinja: cada variante se sirve como servidor HTTP compatible con clientes de chat, lo que facilita integrarlo en herramientas de desarrollo locales.
- Evaluacion de compromiso calidad/memoria: los datos de KL publicados permiten elegir cuantizacion segun el presupuesto de memoria, util en entornos donde no se puede asumir Q8_0.

## Benchmarks y rendimiento

El autor publica una tabla de divergencia KL frente al modelo original por cuantizacion (no son benchmarks de tarea como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | Held-out KL | Chat KL |
|---|---:|---:|---:|---:|
| Q8_0 | 29,047 GB | 0,000867 | 0,001067 | 0,002304 |
| Q6_K | 24,168 GB | 0,001277 | 0,002040 | 0,002421 |
| Q5_K_M | 19,869 GB | 0,003144 | 0,006067 | 0,006818 |
| Q4_K_M | 16,564 GB | 0,007451 | 0,018714 | 0,014151 † |
| Q4_K_S | 15,342 GB | 0,011513 | 0,027577 | 0,017392 † |
| IQ4_XS-imat | 15,309 GB | 0,017617 | 0,032699 | 0,032862 |
| Q3_K_M | 13,142 GB | 0,024496 | 0,061258 | 0,035113 † |
| IQ3_M | 12,595 GB | 0,027598 | 0,066934 | 0,039330 † |
| IQ3_S | 12,041 GB | 0,034623 | 0,080145 | 0,049603 † |
| Q2_K | 9,949 GB | 0,083321 | 0,182746 | 0,106677 † |
| IQ2_S | 8,423 GB | 0,122477 | 0,224351 | 0,143479 |
| IQ2_XS | 7,626 GB | 0,162444 | 0,286288 | 0,178428 |
| IQ2_XXS | 7,206 GB | 0,183322 | 0,312119 | 0,203407 |
| IQ1_M | 6,729 GB | 0,347792 | 0,524734 | 0,459252 |
| IQ1_S | 6,192 GB | 0,507723 | 0,706863 | 0,752243 |

† Los textos de calibracion solapan con el conjunto de prueba de chat; el autor indica que esas cifras deben compararse por WikiText-2 y held-out. Los archivos por debajo de 4,5 bpw se declaran destinados a entornos con memoria limitada.

Rendimiento de inferencia reportado: 90 tok/s en decodificacion plana sobre NVIDIA H200 con Q4_K_M, y 1,66x mas rapido activando MTP. La model card tambien enlaza datos de velocidad y consumo de una DGX Spark en el archivo BENCHMARKS.md, sin cifras en el texto de la card.

## Requisitos de hardware

- Recomendaciones de memoria y contexto publicadas por el autor (archivo de menor KL medio que cabe junto a cache KV, proyector de imagen y 1 GB de buffers):
  - 12 GB: IQ2_XS (7,6 GB), contexto 32K.
  - 16 GB: IQ3_S (12,0 GB), contexto 32K.
  - 24 GB: Q5_K_M (19,9 GB), contexto 32K.
  - 32 GB: Q6_K (24,2 GB), contexto 64K.
  - 48 GB o mas: Q8_0 (29,0 GB), contexto 256K.
- GPU mencionadas en la informacion: NVIDIA H200 para los datos de velocidad con MTP; DGX Spark para datos de velocidad y consumo referenciados en BENCHMARKS.md. No se listan resultados para RTX 4090, A100 ni otras GPU concretas.
- Cabe en GPU de consumo: si, con cuantizaciones de 15-24 GB para tarjetas de 16/24 GB (IQ3_S, Q5_K_M) y variantes IQ2/IQ3 de 6-13 GB para tarjetas de 8-12 GB.
- Opciones de despliegue: llama.cpp (b12343 o posterior, con CUDA, Metal o CPU); `llama-server` con `--jinja`; `llama-server -hf Xylolabs/Qwen3.8-27B-GGUF:Q5_K_M --jinja -c 8192 -ngl 99`. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- MTP requiere llama.cpp b13589 o posterior; el proyector de imagen (`mmproj`) se desactiva con `--no-mmproj` cuando se usa solo texto con MTP.
- Latencia y throughput: 90 tok/s y 1,66x con MTP en H200 con Q4_K_M. El autor advierte de que la salida en decodificacion greedy puede diferir de la decodificacion plana porque los logits del modelo objetivo cambian con el tamano de lote.

## Comparativa con modelos similares

No se dispone de datos sobre modelos comparables en la informacion proporcionada. Las referencias internas del propio autor son las distintas cuantizaciones del mismo modelo base (Qwen/Qwen3.8-27B), y no hay resultados de benchmarks de tarea ni de otros modelos de terceros en las fuentes disponibles.

## Limitaciones y advertencias

- El modelo base solo declara soporte de ingles y coreano (en, ko); no hay soporte documentado de castellano ni de otros idiomas.
- La model card no documenta sesgos conocidos del modelo base ni tasas de alucinacion.
- La decodificacion con MTP puede producir salidas greedy distintas de la decodificacion plana, segun advierte el autor; hay que validar en produccion antes de asumir equivalencia.
- Las cifras de "Chat KL" marcadas con daga corresponden a archivos cuyo texto de calibracion solapa con el conjunto de prueba de chat, por lo que sobreestiman la calidad en chat.
- Los archivos por debajo de 4,5 bpw (Q3, IQ3, Q2, IQ2, IQ1) presentan divergencias KL altas (hasta 0,507723 en WikiText-2 para IQ1_S) y solo se recomiendan para entornos con memoria limitada.
- Las cuantizaciones IQ1_M e IQ1_S, y en menor medida IQ2_XXS e IQ2_XS, implican degradacion severa de calidad medible; no son adecuadas para tareas que exijan fidelidad alta.
- Licencia: Apache 2.0, segun la model card ("We converted the weights to GGUF and quantized them"). No hay avisos adicionales de uso comercial en la informacion disponible.
- El contexto nominal de 256K solo se ha validado en configuraciones de 48 GB o mas; en 12-24 GB el contexto recomendado es de 32K.
- No se documentan capacidades de tool calling ni de agentes; no deben asumirse sin probarlas en la plantilla de chat.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.8-27b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del autor (referenciado en la card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos (ruta relativa de la card): BENCHMARKS.md
- Licencia en el repositorio (ruta relativa de la card): LICENSE
