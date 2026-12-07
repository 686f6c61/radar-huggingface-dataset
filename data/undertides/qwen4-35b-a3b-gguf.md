# UnderTides/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es la cuantizacion en formato GGUF del modelo vision-lenguaje Qwen4-35B-A3B, desarrollado por el equipo Qwen y distribuida por el usuario UnderTides. Se trata de un modelo de arquitectura mixta de expertos (MoE) cuyo backbone de lenguaje tiene 35.000 millones de parametros con 3.000 millones activos por token, a los que se suman 20.000 millones de parametros de embedding n-gram y un modulo de prediccion multi-token de 2.000 millones. El repositorio safetensors real del modelo base totaliza 55.518.065.792 parametros.

El modelo resuelve el problema de desplegar un VLM de gran tamano en hardware limitado mediante cuantizaciones de 2 a 5 bits calibradas con una importance matrix. Combina en su arquitectura Gated DeltaNet con Qwen Sparse Attention y ofrece una ventana de contexto nativa de 1.048.576 tokens, lo que lo hace relevante para tareas de documento largo, agentes y razonamiento multimodal.

Esta ficha se centra en la distribucion GGUF para llama.cpp, que incluye el proyector de vision en BF16, un modelo borrador MTP para decodificacion especulativa y variantes de cuantizacion desde IQ2_M hasta Q5_K_M. La licencia Apache 2.0 del modelo base se mantiene en esta redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-lenguaje; Gated DeltaNet + Qwen Sparse Attention; modulo MTP |
| Parametros totales | 55.518.065.792 (35B lenguaje + 20B embedding n-gram + 2B MTP) |
| Parametros activos | 3B por token (backbone de lenguaje) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | IQ2_M, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M (BF16 en proyector y MTP) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El backbone de lenguaje emplea una mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, combinando capas Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) con Qwen Sparse Attention. A esto se anaden 20.000 millones de parametros de embedding n-gram y un modulo de prediccion multi-token (MTP) de 2.000 millones que actua como modelo borrador para decodificacion especulativa. El modelo es multimodal: incorpora un proyector de vision compartido en BF16 (fichero `mmproj`, 0,84 GiB).

Las cuantizaciones GGUF se generaron desde el checkpoint oficial BF16 con llama.cpp, usando una importance matrix construida con 512 conversaciones de UltraChat, COIG-CQIA, OpenCodeReasoning y ToolACE, formateadas con el tokenizador de Qwen4 y con el modo de razonamiento desactivado. La convolucion depthwise de la capa 1 del modulo PLE se mantiene en BF16; IQ3_XXS e IQ2_M conservan ademas en BF16 las dos proyecciones de hiperconexion de salida. No se dispone de informacion sobre el volumen total de tokens de entrenamiento ni sobre el proceso de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional, con soporte de modo de razonamiento (thinking) que el autor desactiva durante la calibracion.
- Comprension de imagenes: pipeline image-text-to-text con proyector de vision BF16.
- Generacion de codigo y razonamiento sobre codigo (evaluado en LiveCodeBench).
- Tool calling y function calling: evaluado con BFCL V4 y entrenado con datos de ToolACE.
- Seguimiento de instrucciones: evaluado con IFBench.
- Decodificacion especulativa mediante modulo MTP (hasta 3 tokens borrador por paso con `--spec-draft-n-max 3`).
- Contexto muy largo: hasta 1.048.576 tokens nativos, verificado a 65.536 tokens en una GPU GB10.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens nativos) y adjuntar capturas o documentos como imagen, adecuado para soporte con historial extenso.
- Analisis de documentos largos con imagenes: procesar informes, contratos o manuales de cientos de miles de tokens combinando texto e imagenes en una sola ventana.
- Generacion de codigo en produccion: soporta tool calling y ha sido evaluado en LiveCodeBench y BFCL V4, lo que permite integrarlo en pipelines de CI/CD con llamadas a herramientas.
- Agentes multi-paso: la combinacion de tool calling, contexto largo y decodificacion especulativa MTP lo hace util para bucles de agente con muchas iteraciones.
- Despliegue en hardware de consumo o estaciones de trabajo: las variantes IQ2_M (21,76 GiB) e IQ3_XXS (23,62 GiB) permiten ejecutar el modelo en GPUs con 24 GB de VRAM.
- Servidor local de inferencia con llama.cpp: `llama-server` con `--jinja` y `--mmproj` ofrece una API compatible con OpenAI para prototipado y pruebas.
- Procesamiento de imagenes en lote: el proyector BF16 permite tareas de captioning, extraccion de informacion de capturas o moderacion visual.

## Benchmarks y rendimiento

Resultados del autor sobre subconjuntos fijos, con contexto de 8.192 tokens, razonamiento desactivado y temperatura cero, en una NVIDIA GB10. MMLU-Pro usa prompt de solo letra con limite de 64 tokens; las respuestas que agotan el limite cuentan como incorrectas.

| Variante | MMLU-Pro | LiveCodeBench | BFCL V4 simple-Python | IFBench | MMLU-Pro en limite de tokens |
|---|---:|---:|---:|---:|---:|
| BF16 | 32/112 | 22/32 | 30/32 | 5/48 | 66/112 |
| Q4_K_M | 15/112 | 20/32 | 29/32 | 7/48 | 85/112 |
| IQ4_XS | 42/112 | 18/32 | 30/32 | 8/48 | 42/112 |
| IQ3_XXS | 22/112 | 20/32 | 21/32 | 6/48 | 76/112 |
| Q5_K_M | 30/112 | 21/32 | 29/32 | 7/48 | 64/112 |
| IQ2_M | 53/112 | 13/32 | 29/32 | 7/48 | 17/112 |

Rendimiento de inferencia en NVIDIA GB10 (una peticion a la vez):

| Variante | TTFT mediano (s) | Decodificacion mediana (tokens/s) |
|---|---:|---:|
| BF16 | 0,907 | 25,6 |
| Q4_K_M | 0,808 | 44,2 |
| IQ4_XS | 0,781 | 47,5 |
| IQ3_XXS | 0,746 | 47,0 |
| Q5_K_M | 0,800 | 41,3 |
| IQ2_M | 0,140 | 76,5 |

Prueba de contexto largo: Q4_K_M proceso 65.408 tokens de prompt a 1.901 tokens/s y genero 64 tokens a 59,8 tokens/s con contexto de 65.536 tokens. Prueba MTP: 45 de 51 tokens borrador aceptados con Q4_K_M.

## Requisitos de hardware

- VRAM estimada segun fichero: IQ2_M 21,76 GiB; IQ3_XXS 23,62 GiB; IQ4_XS 28,41 GiB; Q4_K_M 33,08 GiB; Q5_K_M 37,62 GiB. Sumar 0,84 GiB para vision y 3,51 GiB para MTP si se usan.
- GPU recomendadas: NVIDIA GB10 (validada por el autor), A100 40/80 GB, H100, RTX 6000 Ada. Para IQ2_M e IQ3_XXS cabe en RTX 4090 (24 GB) con margen justo.
- En consumer GPU: IQ2_M e IQ3_XXS son las unicas variantes viables en 24 GB; Q4_K_M requiere al menos 34 GB y Q5_K_M unos 38 GB.
- Despliegue: llama.cpp con soporte Qwen4 (commit `74e7f44` probado). Opciones: `llama-server`, `llama-cli`. No se documenta soporte en vLLM, TGI u Ollama.
- Latencia y throughput en GB10: TTFT entre 0,14 y 0,91 s; decodificacion entre 25,6 y 76,5 tokens/s segun variante. Con MTP se aceptan aproximadamente el 88 % de tokens borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este, GGUF) | 55,5B (35B lenguaje) | 3B | 1.048.576 | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (BF16 original) | 55,5B | 3B | 1.048.576 | Apache 2.0 | safetensors |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Calidad degradada en cuantizaciones bajas: IQ2_M obtiene 53/112 en MMLU-Pro pero solo 13/32 en LiveCodeBench y un 17/112 de respuestas dentro del limite de tokens, indicando problemas de formato y truncamiento.
- Inconsistencia entre variantes: IQ4_XS supera a BF16 en MMLU-Pro (42 frente a 32), lo que sugiere alta varianza en los subconjuntos de evaluacion y dificulta extrapolar calidad.
- Tool calling fragil: en la prueba de resultado de herramienta, IQ4_XS solo devolvio el resultado tras fijar `tool_choice: none`; el turno automatico fallo la prueba.
- Riesgo de alucinacion: no se documentan tasas; comportamiento estandar de modelos generativos.
- Idiomas soportados no documentados en esta distribucion.
- Sesgos: no disponibles en la informacion proporcionada.
- Requiere una build especifica de llama.cpp con soporte Qwen4; versiones antiguas no cargaran los pesos.
- El contexto nativo de 1M tokens no se ha validado en esta distribucion mas alla de 65.536 tokens; el consumo de memoria crece linealmente con el contexto.
- El modo de razonamiento se desactivo durante la calibracion de la importance matrix; el rendimiento con thinking activo no esta evaluado.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre la calidad de las variantes comprimidas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/UnderTides/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Model card del base y citacion: https://huggingface.co/Qwen/Qwen4-35B-A3B#citation
- Commit de llama.cpp usado en evaluacion: https://github.com/ggml-org/llama.cpp/commit/74e7f44650e264c311e777cd894e24f9847dc050
- Detalles de la prueba de contexto: https://huggingface.co/UnderTides/Qwen4-35B-A3B-GGUF/blob/main/validation/context-q4-64k.json
- Importance matrix: https://huggingface.co/UnderTides/Qwen4-35B-A3B-GGUF/blob/main/calibration/imatrix-fast.gguf
