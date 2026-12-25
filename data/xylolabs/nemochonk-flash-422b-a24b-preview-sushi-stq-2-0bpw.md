# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.0bpw

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.0bpw es una cuantizacion optimizada de Mistral 5 Flash Preview, un modelo de lenguaje multimodal de tipo mixture-of-experts con 422,1B de parametros totales y 24,1B activos, desarrollado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition. La version original ofrece una ventana de contexto de 1M de tokens y acepta texto e imagen como entrada, produciendo texto como salida.

Esta variante, publicada por Xylolabs, aplica una cuantizacion STQ (Sushi Trellis Quantization) a 2,0 bits por peso en formato trellis, empaquetada en 103,64 GB de pesos safetensors (96,52 GiB). El objetivo es hacer viable la ejecucion del modelo en Macs de Apple Silicon con 128 GB de memoria unificada, un escenario donde el checkpoint original en MXFP4 + BF16 no cabe. El paquete incluye el drafter MTP y la torre de vision Pixtral de 30 capas.

La relevancia actual reside en que demuestra que un modelo frontier de 422B de parametros puede servirse en hardware de consumo de gama alta (Mac Studio o MacBook Pro con 128 GB) con una perdida de calidad medida y documentada, lo que amplia el acceso a capacidades agenticas y de codigo de nivel frontier fuera de clusters de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (transformer) con drafter MTP y vision Pixtral de 30 capas |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | STQ 2,0 bpw (trellis); otros formatos disponibles: GGUF, NVFP4, MLX 4-bit, MLX 3-bit, MLX 2-bit, Strata, Sushi |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (con atribucion en NOTICE) |
| Formato de pesos | safetensors (pack trellis de Sushi) |
| Tamano del repo | 103,7 GB (103,64 GB de pesos safetensors / 96,52 GiB) |
| Tokenizer | n4-v6 (~262k vocabulario) |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |
| Biblioteca | trellis |
| Hardware objetivo | Apple Silicon con 128 GB (macOS 26.2 o posterior) |

## Arquitectura y entrenamiento

El modelo base es un transformer de arquitectura mixture-of-experts con 422,1B de parametros totales y 24,1B activos por token, lo que permite un coste computacional por token comparable al de un modelo denso de ~24B manteniendo la capacidad de representacion de un modelo de 422B. Incorpora un drafter MTP (multi-token prediction) para decodificacion especulativa y una torre de vision Pixtral de 30 capas que habilita la entrada de imagenes. El tokenizer n4-v6 cubre un vocabulario de aproximadamente 262k tokens.

El entrenamiento del modelo base fue realizado conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion STQ 2,0 bpw es un trabajo de post-entrenamiento de Xylolabs que comprime los pesos por debajo de 4,5 bits por peso mediante una representacion trellis; la evaluacion de precision se realizo en NVIDIA H200 comparando contra el checkpoint upstream MXFP4 + BF16 sobre WikiText-2, Mistral v15 chat y texto held-out en ingles y coreano (ventanas de 512 tokens, 12 prompts greedy).

## Capacidades

- Generacion de texto y razonamiento con tres niveles de esfuerzo configurables (Low, High, Max) por peticion.
- Entrada multimodal texto e imagen, con salida de texto (pipeline image-text-to-text).
- Capacidades de codigo y trabajo agentico: uso de herramientas en multiples pasos y tareas de horizonte largo.
- Soporte de tool calling / function calling y flujos multi-paso.
- Ventana de contexto de 1M de tokens para documentos extensos y sesiones agenticas prolongadas.
- Decodificacion especulativa mediante el drafter MTP incluido en el paquete.
- Capacidades multilingues: la evaluacion menciona texto en ingles y coreano, aunque no se detalla la lista completa de idiomas soportados.

## Casos de uso

- Asistente de codigo local en Mac de 128 GB: el modelo puede ejecutarse con `sushi serve` en Apple Silicon, ofreciendo completado y refactorizacion de codigo sin depender de la nube gracias a sus 24,1B de parametros activos y modo de razonamiento configurable.
- Agente autonomo de multiples pasos: con 1M de tokens de contexto y soporte de tool calling, puede mantener sesiones largas de resolucion de tareas con llamadas encadenadas a herramientas.
- Analisis de documentos extensos con imagenes: la entrada multimodal (Pixtral 30L) combinada con el contexto de 1M tokens permite procesar informes, contratos o articulos con figuras y tablas en una sola pasada.
- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso sin truncar, ajustando el esfuerzo de razonamiento a Low para respuestas rapidas y a High para casos complejos.
- Revision de codigo en pipelines de CI/CD: uso de function calling para integrarse con herramientas de analisis estatico y generar informes de revision en modo agente.
- Prototipado de aplicaciones multimodales en investigacion: entorno de desarrollo local en macOS para experimentar con modelos frontier sin coste de GPU en la nube.
- Generacion aumentada por recuperacion (RAG) sobre corpus amplios: el contexto de 1M tokens reduce la necesidad de chunking agresivo en dominios con documentos muy largos.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion de esta variante frente al checkpoint upstream MXFP4 + BF16, medidas en NVIDIA H200 con ventanas de 512 tokens y 12 prompts greedy:

| Metrica | STQ-2.0bpw |
|---|---:|
| Tamano | 103,64 GB |
| WikiText-2 KL | 0,130427 |
| WikiText-2 top-1 | 87,69% |
| Mistral v15 chat KL | 0,054347 |
| Mistral v15 chat top-1 | 92,27% |
| Held-out (EN/KO) KL | 0,213342 |
| Held-out (EN/KO) top-1 | 87,02% |
| Respuestas validas | 12/12 |

No se han publicado en la informacion disponible resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) para este modelo ni para el base.

## Requisitos de hardware

- Inferencia en Apple Silicon con 128 GB de memoria unificada (unico destino de este pack; requiere macOS 26.2 o posterior y build de `sushi` con soporte para `mistral5_stq_v1`).
- El paquete ocupa 103,67 GB completos, por lo que no cabe en Macs de 64 GB ni en GPU consumer de 24 GB.
- El modelo base sin cuantizar requiere, segun la model card, 8xH100, 4xH200, 2xB200 o 2xB300.
- Alternativas de despliegue publicadas por el mismo autor: GGUF, NVFP4, MLX 2/3/4-bit, Strata y Sushi.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview (base) | 422,1B / 24,1B activos | 1M | MXFP4 + BF16 | Mistral 5 Ecosystem Open-Weight | Hugging Face (mistralai) |
| Esta variante STQ-2.0bpw | 422,1B / 24,1B activos | 1M | Trellis STQ 2,0 bpw | Mistral 5 Ecosystem Open-Weight | Hugging Face (Xylolabs) |
| Variantes NVFP4 / GGUF / MLX del mismo modelo | 422,1B / 24,1B activos | 1M | NVFP4, GGUF, MLX 2-4 bit | Mistral 5 Ecosystem Open-Weight | Hugging Face (Xylolabs) |
| Otros modelos frontier comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 2,0 bpw introduce perdida frente al checkpoint original: KL de 0,130 en WikiText-2 y top-1 de 87,69%, por lo que no equivale a la precision del modelo base.
- Riesgo de alucinacion inherente a modelos de lenguaje; la model card advierte de que no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto impacto sin revision humana.
- Requiere hardware y software muy especificos (Apple Silicon de 128 GB, macOS 26.2+, build de `sushi` con soporte `mistral5_stq_v1`); no es portable a un stack estandar de GPU sin usar otra variante.
- Uso comercial sujeto a la Mistral 5 Ecosystem Open-Weight License, con obligaciones de atribucion detalladas en NOTICE; es necesario revisar el texto de la licencia antes de desplegar en produccion.
- No se detalla la lista completa de idiomas soportados ni evaluaciones fuera de ingles y coreano.
- El modelo base tampoco inclination documentada de sesgos; esta informacion no esta disponible en el material proporcionado.

## Enlaces

- Hugging Face (este pack): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.0bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-sushi-stq-2.0bpw/
- Repositorio sushi: https://github.com/beamivalice/sushi
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Formatos alternativos: GGUF https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF | NVFP4 https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4 | MLX-4bit https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit | MLX-3bit https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-3bit | MLX-2bit https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-2bit | Strata https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model | Sushi https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi
- Documentacion de benchmarks y precision: BENCHMARKS.md y accuracy-by-size.csv en la pagina del modelo
