# Xylolabs/clairic-GGUF

## Resumen

Clairic GGUF es la distribucion cuantizada en formato GGUF del modelo Cloudflare/clairic, un fine-tune de Qwen/Qwen3.8-27B especializado en extraccion estructurada de informacion con capacidad multimodal (entrada de imagen y texto). La conversion y cuantizacion la realiza Xylolabs, que publica nueve niveles de cuantizacion (desde Q8_0 hasta Q2_K) junto con el proyector multimodal en BF16, todo listo para su uso con llama.cpp.

El modelo conserva la arquitectura transformer de Qwen3.8-27B con 26.895.998.464 parametros totales, e incorpora un encoder de vision para procesar imagenes. La model card indica que la cabeza de extraccion tipada de Cloudflare y el bloque de prediccion multi-token del checkpoint original no estan incluidos en estos ficheros GGUF, por lo que el modelo resultante se orienta a generacion de texto e imagen-a-texto con salida estructurada via JSON Schema.

La relevancia practica de esta publicacion esta en que permite ejecutar un modelo de 27B con vision en GPUs de consumo (una RTX 4090 con 24 GB puede cargar el Q4_K_M de 16,8 GB con 32K de contexto) y en servidores de una sola GPU hasta 256K de contexto, manteniendo una fidelidad respecto a la inferencia en f32 documentada cuantitativamente mediante divergencia KL y acuerdo top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), fine-tune de Qwen/Qwen3.8-27B |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | hasta 256K segun hardware; 32K en 24 GB, 64K en 32 GB, 128K en 48 GB, 256K en 80 GB o mas |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, Q2_K (con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), proyector multimodal en GGUF BF16 |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clairic es un fine-tune de Qwen/Qwen3.8-27B orientado a extraccion estructurada de informacion. La arquitectura es un transformer de 27B parametros con un encoder de vision acoplado, lo que habilita la pipeline image-text-to-text. Los ficheros GGUF publicados por Xylolabs incluyen el encoder de vision (mmproj-clairic-BF16.gguf, 931,15 MB) pero omiten explicitamente dos componentes del checkpoint original: la cabeza de extraccion tipada de Cloudflare y el bloque de prediccion multi-token no utilizado.

La cuantizacion se ha realizado con una matriz de importancia (clairic.imatrix.gguf, 23,38 MB), lo que permite que las cuantizaciones de baja precision conserven mejor la distribucion de salida. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La fidelidad de cada cuantizacion se mide frente a inferencia en f32 sobre pesos BF16 con texto mixto, reportando divergencia KL media y acuerdo top-1.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto (image-text-to-text) mediante el proyector multimodal incluido.
- Extraccion de informacion estructurada con salida JSON que sigue un esquema, via `response_format` con `json_schema` en llama-server o `--json-schema` en llama-cli.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.8-27B (no verificado en la informacion disponible).
- Modo thinking configurable: la plantilla de chat admite `enable_thinking` (el ejemplo de la model card lo desactiva).
- Soporte de plantilla Jinja (`--jinja`) para formateo de chat.
- Capacidades multilingues: no disponible.

## Casos de uso

- Extraccion de datos de facturas y albaranes: el modelo recibe la imagen del documento y devuelve un JSON validado contra un esquema definido por el usuario, gracias a la entrada multimodal y al soporte de `json_schema`.
- Digitalizacion de formularios manuscritos o escaneados: se envia la imagen junto con un esquema de campos y el modelo produce la estructura rellenada, adecuado por su pipeline image-text-to-text y su ventana de contexto configurable.
- Procesamiento de tickets y justificantes en pipelines contables: el Q4_K_M (16,8 GB) cabe en una RTX 4090 y permite ejecutar el modelo en local con 32K de contexto, evitando enviar documentos sensibles a APIs externas.
- Enriquecimiento de catalogos de producto: a partir de imagenes y descripciones, el modelo genera fichas estructuradas (atributos, categorias, especificaciones) siguiendo un esquema fijo.
- Analisis de documentos largos con imagenes intercaladas: con Q8_0 en una H100 o H200 se dispone de hasta 256K de contexto, lo que permite procesar informes completos con figuras y tablas en una sola pasada.
- Asistente de atencion al cliente con capacidad de leer capturas o documentos adjuntos: el modelo gestiona conversaciones multi-turno y puede extraer datos estructurados del adjunto del usuario para derivarlos a un sistema posterior.
- Clasificacion y etiquetado de imagenes con salida controlada: la generacion restringida por esquema permite obtener etiquetas y campos tipados de forma consistente para alimentar bases de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente proporciona metricas de fidelidad de cuantizacion frente a inferencia en f32 sobre pesos BF16, medidas con texto mixto:

| Cuantizacion | Tamano | KL media | Acuerdo top-1 |
|---|---:|---:|---:|
| Q8_0 | 28,62 GB | 0,0100 | 98,25% |
| Q6_K | 22,11 GB | 0,0161 | 97,35% |
| Q5_K_M | 19,36 GB | 0,0237 | 95,97% |
| Q4_K_M | 16,78 GB | 0,0518 | 93,93% |
| Q4_K_S | 15,63 GB | 0,0566 | 93,55% |
| IQ4_XS | 15,35 GB | 0,0611 | 92,42% |
| Q3_K_M | 13,55 GB | 0,1333 | 89,36% |
| IQ3_M | 12,82 GB | 0,1393 | 88,59% |
| Q2_K | 11,10 GB | 0,2348 | 84,86% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 11,1 GB (Q2_K) y 28,6 GB (Q8_0), mas 931,15 MB del proyector multimodal BF16.
- GPU de consumo: una RTX 4090 o RTX 3090 (24 GB) carga Q4_K_M con 32K de contexto; una RTX 5090 (32 GB) carga Q6_K con 64K.
- GPU profesionales: RTX 6000 Ada o 2 x 24 GB (48 GB) para Q8_0 con 128K; H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB) para Q8_0 con 256K.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256/512 GB) pueden ejecutar Q8_0 con 256K.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) con build e4b620af1 o superior; requiere `--jinja` y `--mmproj mmproj-clairic-BF16.gguf` para entrada de imagen.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Clairic GGUF (esta ficha) | 26,9B | hasta 256K | Si (imagen + texto) | Apache 2.0 | GGUF en Hugging Face |
| Cloudflare/clairic (base) | 26,9B | no disponible | Si | Apache 2.0 | Pesos originales en Hugging Face |
| Qwen/Qwen3.8-27B (base del fine-tune) | 27B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los ficheros GGUF no incluyen la cabeza de extraccion tipada de Cloudflare ni el bloque de prediccion multi-token del checkpoint original; el comportamiento puede diferir del modelo base en tareas que dependan de esos componentes.
- Las metricas de fidelidad se han medido solo con texto mixto; no hay datos publicados sobre la degradacion de la rama de vision en las cuantizaciones mas agresivas.
- Q3_K_M, IQ3_M y Q2_K presentan un acuerdo top-1 por debajo del 90% y una KL notablemente superior; no son recomendables para extraccion estructurada en produccion.
- Requiere una build concreta de llama.cpp (e4b620af1 o superior); versiones anteriores pueden no cargar correctamente el modelo o el proyector multimodal.
- El modo thinking debe gestionarse explicitamente mediante la plantilla de chat; el ejemplo de la model card lo desactiva con `enable_thinking: false`.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento uniforme fuera de los idiomas cubiertos por el modelo base.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en campos no presentes en la imagen de entrada; el uso de `json_schema` reduce pero no elimina este riesgo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el modelo; verificar la licencia del modelo base Cloudflare/clairic antes de desplegar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/clairic-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Modelo Qwen de referencia: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia: https://huggingface.co/Xylolabs/clairic-GGUF/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
