# Xylolabs/ETA0-27B-GGUF

## Resumen

ETA0-27B-GGUF es la version cuantizada en formato GGUF del modelo ETA0-27B, un modelo multimodal de 27.000 millones de parametros desarrollado por el equipo OpenETA (Shanghai Innovation Institute) y distribuido en cuantizaciones por Xylolabs. El modelo base esta disenado como agente encarnado (embodied agent): lee multiples vistas de camara y el estado de un robot, razona sobre el siguiente paso y emite llamadas a herramientas estructuradas que un entorno de ejecucion interpreta y devuelve como observaciones.

El modelo es un derivado afinado de Qwen3.8-27B con configuracion `Qwen3_5ForConditionalGeneration`, soporte de hasta 262.144 tokens de contexto y pesos de prediccion multi-token (MTP) entrenados. Esta publicacion concreta ofrece cuantizaciones desde Q8_0 hasta IQ1_S para `llama.cpp`, con ficheros `mmproj` separados para la entrada de imagen, lo que permite ejecutar el modelo en hardware de consumo o en GPUs con memoria limitada.

Su relevancia actual radica en que combina razonamiento multimodal, salida estructurada de acciones y cuantizacion agresiva verificada con metricas de divergencia KL frente al modelo BF16, algo poco habitual en publicaciones de cuantizaciones de modelos de agentes encarnados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal condicional (`Qwen3_5ForConditionalGeneration`), derivado de Qwen3.8-27B, con pesos de prediccion multi-token (MTP) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens maximos; el contexto usable depende del runtime y la memoria disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_XS, IQ2_XXS, IQ1_S; ficheros mmproj en Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base usa 18 shards Safetensors mas `model-mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo base ETA0-27B es un transformer multimodal con arquitectura `Qwen3_5ForConditionalGeneration`, afinado a partir de Qwen3.8-27B. Acepta entradas de texto e imagen (pipeline `image-text-to-text`) y dispone de pesos de prediccion multi-token entrenados en un fichero separado (`model-mtp.safetensors`), lo que habilita decodificacion especulativa o prediccion de varios tokens por paso. La evaluacion del equipo emplea DFlash2 con K=7 y TP2 para inferencia en simulacion.

El checkpoint publicado corresponde al paso JSON Step 2279 en BF16. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion de Xylolabs emplea imatrix (segun los tags del repositorio) y se evalua frente al modelo BF16 en WikiText-2, conversacion y texto retenido, con metricas de divergencia KL y tasa de acuerdo top-1.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa varias vistas de camara junto con estado del robot y texto.
- Salida estructurada de llamadas a herramientas (tool calling): emite acciones en formato estructurado que un entorno externo ejecuta.
- Razonamiento multi-paso y agentes: el bucle OpenETA ejecuta las llamadas y devuelve observaciones para que el modelo verifique el resultado y ajuste el siguiente paso.
- Entrada de imagen mediante ficheros `mmproj` (Q8_0 o BF16) en `llama.cpp`.
- Contexto largo de hasta 262.144 tokens, sujeto a memoria y runtime.
- Prediccion multi-token (MTP) entrenada, util para decodificacion especulativa.
- Capacidades multilingues: no disponible.

## Casos de uso

- Control de robots manipuladores en simulacion: el modelo recibe imagenes de camaras y el estado articular, emite tool calls que OpenETA ejecuta en LIBERO, LIBERO-Pro o RoboCasa Cosmos y corrige su plan con las observaciones devueltas. Es adecuado por su entrenamiento especifico como agente encarnado y su tasa de exito del 79,79% agregada en estos entornos.
- Prototipado de agentes encarnados en GPU de consumo: la cuantizacion Q4_K_M (16,30 GB) permite cargar el modelo en una RTX 4090 de 24 GB con `llama-server -ngl 99`, manteniendo un 95,37% de acuerdo top-1 en WikiText-2 respecto al BF16.
- Evaluacion de politicas de manipulacion de horizonte largo: los benchmarks LIBERO-10 y RoboCasa Cosmos permiten medir el comportamiento del modelo antes de trasladar una politica a hardware fisico, validando primero las tool calls en simulacion.
- Asistentes multimodales con contexto extenso: la ventana de 262.144 tokens permite mantener historiales largos de observaciones, imagenes y acciones en una misma sesion de agente.
- Despliegue en entornos con memoria muy limitada: las cuantizaciones IQ2_XXS (7,34 GB) e IQ1_S (6,23 GB) permiten ejecutar el modelo en GPUs de 8-12 GB, a costa de una degradacion notable (65,27% de acuerdo top-1 en IQ1_S).
- Integracion en pipelines de investigacion con `llama.cpp`: la compatibilidad con `llama-server --jinja` y ficheros `mmproj` facilita montar un endpoint compatible con OpenAI para experimentos de agentes con entrada de imagen.
- Generacion de acciones estructuradas en entornos simulados personalizados: el modelo puede conectarse a un ejecutor propio que interprete sus tool calls y devuelva observaciones, siguiendo el esquema del bucle OpenETA.

## Benchmarks y rendimiento

Resultados de simulacion del modelo base ETA0-27B (checkpoint BF16, evaluacion del equipo con simulacion en CPU e inferencia TP2 con DFlash2 K=7):

| Benchmark | Episodios exitosos / validos | Tasa de exito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75% | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38% | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30% | 19 min 20 s |
| Overall | 1.307 / 1.638 | 79,79% | no disponible |

Desglose en LIBERO: 100/100 en Spatial, 98/100 en Object, 96/100 en Goal y 65/100 en LIBERO-10. Los timeouts cuentan como fallos; se excluyeron dos fallos de compresion de contexto clasificados como errores de infraestructura.

Metricas de fidelidad de las cuantizaciones GGUF frente al BF16 (medidas en NVIDIA H200 con `llama.cpp` b12973, `-ngl 99`):

| Cuantizacion | Tamano | KL medio | Top-1 WikiText-2 | Top-1 chat | Top-1 held-out | Answer check |
|---|---:|---:|---:|---:|---:|---|
| Q8_0 | 28,60 GB | 0,010539 | 99,00% | 98,02% | 98,80% | 38/40 |
| Q6_K | 21,77 GB | 0,018568 | 98,28% | 97,18% | 98,21% | 36/40 |
| Q5_K_M | 19,70 GB | 0,022523 | 97,72% | 96,95% | 97,46% | 39/40 |
| Q4_K_M | 16,30 GB | 0,045204 | 95,37% | 94,67% | 95,08% | 39/40 |
| Q4_K_S | 15,25 GB | 0,054811 | 95,18% | 94,06% | 95,16% | 39/40 |
| IQ4_XS | 14,07 GB | 0,069008 | 94,36% | 93,40% | 94,16% | 40/40 |
| Q3_K_M | 12,94 GB | 0,100790 | 91,50% | 91,44% | 91,72% | 38/40 |
| IQ3_S | 12,00 GB | 0,152220 | 90,30% | 89,18% | 90,03% | 36/40 |
| IQ3_XXS | 11,47 GB | 0,202818 | 88,56% | 86,51% | 88,55% | 37/40 |
| Q2_K | 9,68 GB | 0,245054 | 85,18% | 85,04% | 84,82% | 38/40 |
| IQ2_XS | 9,52 GB | 0,417639 | 82,22% | 78,37% | 81,54% | 38/40 |
| IQ2_XXS | 7,34 GB | 0,490469 | 76,45% | 76,37% | 75,25% | 38/40 |
| IQ1_S | 6,23 GB | 0,903704 | 65,27% | 65,83% | 66,25% | 30/40 |

Las cuantizaciones por debajo de 4,5 bits por peso estan pensadas para entornos con memoria limitada.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 6,23 GB (IQ1_S) y 28,60 GB (Q8_0) para los pesos; anadir la memoria del contexto KV y del `mmproj` para entrada de imagen.
- GPU recomendadas: NVIDIA H200 para evaluacion y cuantizaciones de alta precision; A100/H100 para Q8_0 y Q6_K; RTX 4090 (24 GB) para Q5_K_M, Q4_K_M, Q4_K_S e inferiores.
- Cabe en GPU de consumo: si. Q4_K_M (16,30 GB) y Q4_K_S (15,25 GB) en RTX 4090; IQ3_S (12,00 GB) e inferiores en GPUs de 12-16 GB; IQ2_XXS (7,34 GB) e IQ1_S (6,23 GB) en GPUs de 8 GB.
- Opciones de despliegue: `llama.cpp` (build b12973 o superior) con `llama-server -m ETA0-27B-Q4_K_M.gguf -ngl 99 --jinja`; para imagen, anadir `--mmproj mmproj-ETA0-27B-Q8_0.gguf` o `mmproj-ETA0-27B-BF16.gguf`. El modelo base se sirve con Transformers 5.12.1 y el bucle de control de OpenETA.
- Latencia y throughput: no disponibles para esta cuantizacion; el tiempo medio por episodio exitoso en simulacion (6-19 minutos) incluye simulacion e inferencia.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas directas con modelos de la misma categoria. Como referencia estructural, el modelo base es un afinado de Qwen3.8-27B; los datos de parametros, contexto y licencia de ese modelo no se incluyen en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| ETA0-27B-GGUF (esta ficha) | ~27B | 262.144 | Apache 2.0 | GGUF en Hugging Face, 10.779 descargas |
| OpenMOSS-Team/ETA0-27B (base BF16) | ~27B | 262.144 | Apache 2.0 | Safetensors en Hugging Face |
| Alternativas de agentes encarnados | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La manipulacion de horizonte largo sigue siendo dificil, especialmente en LIBERO-10 (65/100 episodios exitosos).
- Los resultados de simulacion describen este checkpoint bajo la configuracion de evaluacion del equipo y no establecen tasas de exito para robots fisicos ni para variantes cuantizadas.
- Riesgo de alucinacion y errores en tool calls: el equipo recomienda validar las llamadas a herramientas y el comportamiento de la tarea en simulacion antes de usar hardware.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_XS, IQ2_XXS, IQ1_S) degradan notablemente la fidelidad; IQ1_S baja al 65,27% de acuerdo top-1 y 30/40 en answer check.
- El contexto usable de 262.144 tokens depende del runtime y de la memoria disponible; en la evaluacion se registraron dos fallos de compresion de contexto.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones de atribucion y aviso de la licencia.
- En el modelo base deben mantenerse juntos los 18 shards Safetensors y `model-mtp.safetensors`; los pesos DFlash2 y NVFP4 son artefactos separados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/ETA0-27B-GGUF
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/eta0-27b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Proyecto y demos OpenETA: https://openmoss.ai/OpenETA/
- Codigo OpenETA: https://github.com/OpenMOSS/OpenETA
- Coleccion de modelos OpenETA: https://huggingface.co/collections/OpenMOSS-Team/openeta
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
