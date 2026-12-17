# Xylolabs/ERNIE-5.5-Flash-Preview-GGUF

## Resumen

ERNIE-5.5-Flash-Preview-GGUF es la version cuantizada en formato GGUF del modelo ERNIE-5.5-Flash-Preview de Baidu, publicada por Xylolabs para su uso con llama.cpp. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 279.591.615.959 parametros totales segun los metadatos del Hub, orientado a generacion de texto y conversacion en ingles y chino. La conversion elimina la cabeza de borrador DSpark del modelo original y requiere una compilacion especifica de llama.cpp (pull request #31925, commit 7d9d5c35).

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de casi 280.000 millones de parametros en hardware local o de un solo nodo mediante cuantizacion agresiva: los ficheros van desde 72,97 GB (IQ1_M) hasta 138,51 GB (Q3_K_M), divididos en cinco partes cada uno. El repositorio incluye una matriz de importancia (imatrix) de 1,10 GB y datos de divergencia KL frente a los pesos originales para cada nivel de cuantizacion, lo que facilita elegir el compromiso entre precision y memoria.

Con 55.921 descargas y licencia Apache 2.0 heredada de la publicacion de Baidu, el modelo se posiciona como una alternativa abierta para despliegues de inferencia de gran escala en entornos con 96-256 GB de memoria, incluyendo GPUs de centro de datos (H200, B200, B300, RTX PRO 6000 Blackwell) y equipos con memoria unificada (DGX Spark, Mac Studio M5 Max/Ultra).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (detalles internos no disponibles) |
| Parametros totales | 279.591.615.959 |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M tokens segun la tabla de hardware del autor (con KV cache f16 y cuantizacion Q3_K_M en 256 GB+) |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, Q2_K, IQ3_XXS, Q3_K_M (y MXFP4-BF16 eliminado el 2026-12-17) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (5 partes por cuantizacion), mas chat_template.jinja e imatrix |

## Arquitectura y entrenamiento

El modelo base es ERNIE-5.5-Flash-Preview de Baidu, una arquitectura Mixture of Experts con 279.591.615.959 parametros totales. La model card de esta conversion no detalla el numero de expertos, los parametros activos por token, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la publicacion original de Baidu y no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: Xylolabs genera una matriz de importancia (imatrix, 1,10 GB) usada para los niveles IQ1_M a Q3_K_M, y publica metricas de divergencia KL y precision top-1 frente a los pesos originales en tres conjuntos (WikiText-2, Chat y Held-out). Ademas, la conversion elimina la cabeza de borrador DSpark del modelo original, por lo que no se dispone de decodificacion especulativa nativa en estos GGUF. El modelo requiere llama.cpp compilado desde el pull request #31925 (commit 7d9d5c35) para funcionar.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento y respuesta a instrucciones (pipeline text-generation, conversational).
- Soporte de plantilla de chat mediante chat_template.jinja con la opcion --jinja de llama.cpp.
- Ejecucion con llama-server y compatible con endpoints (tag endpoints_compatible).
- Capacidad MoE con 279.591.615.959 parametros totales, lo que sugiere un modelo de gran capacidad de conocimiento, aunque los parametros activos no estan documentados.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, function calling ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Despliegue de inferencia en un solo nodo de centro de datos: con una NVIDIA H200 (141 GB) y el fichero Q2_K (108,2 GB) se puede servir el modelo con hasta 1M tokens de contexto en KV cache f16, adecuado para analisis de documentos extensos o conversaciones de largo alcance.
- Procesamiento de documentos largos en chino e ingles: la ventana de contexto de hasta 1M tokens (en configuraciones de 256 GB+) permite resumir, extraer informacion y responder preguntas sobre contratos, informes tecnicos o bases de conocimiento completas sin fragmentacion.
- Asistentes conversacionales bilingues: el modelo soporta en y zh con plantilla de chat, por lo que puede integrarse en servicios de atencion al cliente o soporte tecnico que atiendan a usuarios en ambos idiomas.
- Inferencia local en estaciones de trabajo con memoria unificada: en un DGX Spark o Mac Studio M5 Max (128 GB) se puede ejecutar Q2_K con 256K de contexto, util para desarrollo y pruebas de aplicaciones de IA generativa sin depender de la nube.
- Evaluacion y benchmarking de cuantizaciones: los datos de divergencia KL y top-1 publicados permiten a investigadores medir el impacto de la cuantizacion en tareas reales y elegir el nivel adecuado para su presupuesto de memoria.
- Generacion de texto en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita el uso comercial y la redistribucion en productos derivados, siempre que se cumplan las condiciones de atribucion.
- Servicio de chat mediante llama-server: la integracion con llama.cpp y la opcion --jinja permiten exponer el modelo como API compatible con endpoints, util para prototipos de aplicaciones conversacionales.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a los pesos originales (divergencia KL y precision top-1 en WikiText-2, Chat y Held-out):

| Quant | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q3_K_M | 138,51 GB | 0,159302 | 88,93% | 0,034455 | 93,82% | 0,064832 | 91,10% |
| Xylolabs IQ3_XXS | 127,23 GB | 0,225180 | 86,94% | 0,050677 | 92,61% | 0,101372 | 87,88% |
| Xylolabs Q2_K | 108,21 GB | 0,451899 | 80,26% | 0,099800 | 88,94% | 0,197415 | 83,57% |
| Xylolabs IQ2_XXS | 82,84 GB | 0,781156 | 72,97% | 0,251677 | 84,04% | 0,370447 | 78,00% |
| Xylolabs IQ1_M | 72,97 GB | 1,119074 | 66,62% | 0,404082 | 79,51% | 0,622966 | 70,45% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada segun el autor (tamano de fichero mas KV cache):
  - RTX PRO 6000 Blackwell (GDDR7, 96 GB): IQ2_XXS (82,8 GB) con 32K de contexto.
  - DGX Spark o Mac Studio M5 Max (128 GB unificada): Q2_K (108,2 GB) con 256K de contexto.
  - Una NVIDIA H200 (HBM3e, 141 GB): Q2_K (108,2 GB) con 1M de contexto.
  - Una B200 (192 GB): Q3_K_M (138,5 GB) con 256K de contexto.
  - Mac Studio M5 Ultra o una B300 (HBM3e, 256 GB+): Q3_K_M (138,5 GB) con 1M de contexto.
- No cabe en GPUs de consumo (RTX 4090, 24 GB): el fichero mas pequeno (IQ1_M, 72,97 GB) supera ampliamente la memoria de cualquier GPU consumer.
- Opciones de despliegue: llama.cpp (requiere compilacion desde el pull request #31925, commit 7d9d5c35), llama-server con --jinja y chat-template-file; compatible con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio autor compara las cuantizaciones entre si (ver tabla de benchmarks), y el modelo base es baidu/ERNIE-5.5-Flash-Preview, pero no se han incluido alternativas de otros fabricantes para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Solo soporta ingles y chino (en, zh); no se documenta soporte para castellano ni otros idiomas.
- La cuantizacion introduce perdida de precision medible: IQ1_M pierde mas de 22 puntos de top-1 en WikiText-2 respecto a Q3_K_M (66,62% frente a 88,93%), por lo que los niveles mas agresivos pueden degradar tareas sensibles.
- Requiere una version especifica de llama.cpp (pull request #31925, commit 7d9d5c35); no funciona con builds estandar sin ese parche.
- La cabeza de borrador DSpark del modelo original ha sido eliminada, por lo que no hay decodificacion especulativa nativa.
- No se documentan parametros activos, datos de entrenamiento ni resultados de benchmarks estandar, lo que limita la evaluacion rigurosa frente a alternativas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo generativo de gran escala, debe validarse en produccion.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus condiciones; no hay restricciones adicionales documentadas.
- Los ficheros estan divididos en cinco partes por cuantizacion; es necesario descargar todas las partes de un mismo nivel y apuntar llama.cpp a la primera.
- El repositorio ocupa 525,6 GB en total, lo que exige planificacion de almacenamiento si se quieren probar varios niveles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ERNIE-5.5-Flash-Preview-GGUF
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Pull request de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/31925
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/ERNIE-5.5-Flash-Preview-GGUF/blob/main/BENCHMARKS.md
- Grafica de divergencia KL: https://huggingface.co/Xylolabs/ERNIE-5.5-Flash-Preview-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Matriz de importancia: https://huggingface.co/Xylolabs/ERNIE-5.5-Flash-Preview-GGUF/blob/main/ERNIE-5.5-Flash-Preview.imatrix
