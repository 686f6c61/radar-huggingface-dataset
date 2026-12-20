# Xylolabs/Qwen3.5-2B-MLX-8bit

## Resumen

Qwen3.5-2B-MLX-8bit es una cuantizacion en 8 bits del modelo base Qwen/Qwen3.5-2B, publicada por Xylolabs en formato MLX y orientada a la ejecucion local en Apple silicon mediante las librerias `mlx-lm` y `oMLX`. El repositorio contiene unicamente los pesos de texto en MLX (2,1 GB en total) mas un drafter MTP de 8 bits (73 MB) para decodificacion especulativa. El pipeline declarado en la model card es `image-text-to-text`, pero el propio autor indica explicitamente que se trata de "text-only MLX weights", por lo que la parte multimodal del modelo base no esta incluida en esta cuantizacion.

El modelo resuelve un problema concreto: disponer de una variante de Qwen3.5-2B con perdida de calidad muy baja respecto a la referencia BF16 (KL de 0,000400 en WikiText-2 y top-1 del 98,76%) ocupando apenas 2,07 GB, lo que permite ejecutarlo con contexto de 32K en cualquier Mac con memoria unificada. Frente a las otras cuantizaciones publicadas por el mismo autor (3, 4 y 6 bits), la version de 8 bits es la unica que mantiene una concordancia top-1 por encima del 98% en los tres conjuntos evaluados.

Es relevante ahora porque el ecosistema MLX de Apple ha madurado hasta soportar decodificacion especulativa MTP y porque Qwen3.5-2B es un modelo pequeno con ventana de 32K, lo que lo convierte en una opcion practica para inferencia local en portatiles y equipos de sobremesa Apple sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-2B; cuantizacion MLX) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit (MLX); el autor publica tambien variantes de 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas `model-mtp.safetensors` de 73 MB para el drafter MTP |
| Tamano del repo | 2,1 GB |
| Libreria | mlx (`mlx-lm==0.32.2`, `oMLX >= 0.8.6rc1`) |
| Modelo base | Qwen/Qwen3.5-2B |
| Pipeline declarado | image-text-to-text (aunque los pesos son solo de texto) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base Qwen3.5-2B dentro de la informacion proporcionada. La model card de esta cuantizacion no describe el entrenamiento del modelo original.

Lo que si documenta el autor es el proceso de cuantizacion: pesos de texto convertidos a MLX en 8 bits, acompanados de un drafter MTP (multi-token prediction) tambien en 8 bits con 29 tensores `language_model.mtp.*`, que habilita decodificacion especulativa en `oMLX >= 0.8.6rc1` activando `mtp_enabled = true`. La evaluacion de la cuantizacion se realiza contra una referencia BF16 midiendo divergencia KL y concordancia top-1 sobre tres conjuntos: WikiText-2, un conjunto de chat y un conjunto held-out.

## Capacidades

- Generacion de texto conversacional en formato chat (etiqueta `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.5-2B (no se detallan capacidades especificas en la model card).
- Decodificacion especulativa mediante drafter MTP incluido en el repositorio.
- Ventana de contexto de 32K tokens.
- Ejecucion local en Apple silicon mediante `mlx-lm` y `oMLX`.
- Capacidades multimodales: no disponibles en esta cuantizacion, pese a que el pipeline declarado sea `image-text-to-text`; el autor especifica que son pesos solo de texto.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede atender conversaciones multi-turno con hasta 32K tokens de contexto ejecutandose integramente en memoria unificada, sin depender de la nube ni de una GPU dedicada.
- Generacion de codigo en el editor: con 2,1 GB de pesos y decodificacion especulativa MTP, es viable mantenerlo cargado en segundo plano en un portatil Apple para autocompletado y explicacion de fragmentos de codigo.
- Procesamiento de documentos largos: la ventana de 32K permite resumir, extraer informacion o responder preguntas sobre articulos, informes o contratos de decenas de paginas en una sola pasada.
- Prototipado de aplicaciones MLX: sirve como modelo de referencia para desarrollar y depurar pipelines con `mlx-lm` u `oMLX` antes de escalar a modelos mayores, gracias a su baja huella de memoria.
- Clasificacion y etiquetado de texto por lotes: su coste de ejecucion nulo en hardware Apple lo hace adecuado para tareas de extraccion de entidades o categorizacion sobre volumenes moderados de texto.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye CSV y graficas de KL y top-1 frente a las variantes de 3, 4 y 6 bits, util para decidir el equilibrio calidad/memoria en un despliegue concreto.
- Inferencia offline en entornos sin conectividad: al ejecutarse localmente, encaja en escenarios con requisitos de privacidad o de operacion sin red.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 (divergencia KL y concordancia top-1), no benchmarks de tareas como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 2,07 GB | 0,000400 | 98,76% | 0,000457 | 98,88% | 0,000563 | 98,22% |
| Xylolabs MLX 6-bit | 1,602 GB | 0,003406 | 95,65% | 0,003778 | 96,65% | 0,004244 | 95,57% |
| Xylolabs MLX 4-bit | 1,151050 GB | 0,044418 | 87,912% | 0,044917 | 88,216% | 0,056776 | 86,118% |
| Xylolabs MLX 3-bit | 0,897 GB | 0,202989 | 75,69% | 0,234034 | 75,14% | 0,286883 | 69,39% |

Los datos muestran que la cuantizacion de 8 bits reduce la divergencia KL en mas de un orden de magnitud respecto a la de 6 bits y en dos ordenes respecto a la de 4 bits, a cambio de unos 470 MB adicionales frente a la de 6 bits.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el repositorio ocupa 2,1 GB; con la cache KV para 32K de contexto el consumo real sera mayor, aunque no se proporciona una cifra concreta.
- Hardware objetivo: Apple silicon con memoria unificada. La tabla del autor recomienda este archivo para equipos con 128 GB, 256 GB y 512 GB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, los pesos estan en formato MLX, especifico de Apple silicon.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple silicon y memoria unificada suficiente; no es ejecutable en GPUs NVIDIA o AMD con las herramientas indicadas.
- Opciones de despliegue: `mlx-lm==0.32.2` (`mlx_lm.generate`) y `oMLX >= 0.8.6rc1` (`omlx serve`) con `mtp_enabled = true` para decodificacion especulativa.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-MLX-8bit | no disponible (base 2B) | 32K | MLX 8-bit (2,07 GB) | Apache 2.0 | top-1 98,22-98,88% frente a BF16 |
| Xylolabs/Qwen3.5-2B-MLX-6bit | no disponible (base 2B) | 32K | MLX 6-bit (1,602 GB) | Apache 2.0 | top-1 95,57-96,65% |
| Xylolabs/Qwen3.5-2B-MLX-4bit | no disponible (base 2B) | 32K | MLX 4-bit (1,151 GB) | Apache 2.0 | top-1 86,12-88,22% |
| Qwen/Qwen3.5-2B | 2B (segun nombre) | no disponible | safetensors BF16 | Apache 2.0 | referencia original, incluye capacidades multimodales |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base Qwen3.5-2B.
- Riesgo de alucinacion: no cuantificado en la model card; un modelo de 2B presenta mayor propension a errores factuales que modelos de mayor escala.
- Idiomas soportados: no disponibles; la model card no lista idiomas.
- Contexto: la ventana es de 32K segun la tabla de hardware, pero no se documenta el comportamiento en el limite de la ventana.
- Multimodalidad: el pipeline declarado es `image-text-to-text`, pero el autor indica que los pesos son solo de texto; no debe asumirse soporte de imagenes.
- Licencia: Apache 2.0, permisiva para uso comercial, con obligacion de conservar `LICENSE` y `NOTICE`.
- Compatibilidad: los pesos MLX solo funcionan en Apple silicon; no son portables a vLLM, llama.cpp, TGI ni GPUs NVIDIA.
- Versionado de dependencias: la model card fija `mlx-lm==0.32.2` y `oMLX >= 0.8.6rc1`; versiones distintas pueden no cargar el drafter MTP correctamente.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano real de los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-3bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-2b-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit/blob/main/accuracy-by-size.csv
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit/blob/main/BENCHMARKS.md
