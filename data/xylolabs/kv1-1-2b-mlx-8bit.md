# Xylolabs/KV1-1.2B-MLX-8bit

## Resumen

KV1-1.2B-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo klein-ml/KV1-1.2B, que a su vez deriva de LiquidAI/LFM2.5-1.2B-Instruct. El modelo base incorpora entrenamiento consciente de cuantizacion del KV-cache para operar con una cache de 2 bits, una innovacion orientada a reducir el consumo de memoria en contextos largos. Xylolabs se encarga de la conversion a formato MLX y de la cuantizacion de los pesos a 8 bits, manteniendo la arquitectura LFM2 del original.

El checkpoint ocupa 1,244 GB y esta pensado para ejecucion en Apple Silicon mediante mlx-lm (version 0.32.2 o superior) y en Linux con CUDA 12 a traves de mlx-lm[cuda12]. La model card advierte de que mlx-lm estandar no implementa la cache KV de 2 bits del checkpoint original; el runtime que si la soporta se describe en la model card de klein-ml.

Se trata de una publicacion de nicho (98 descargas, 0 likes en el momento de la consulta) orientada a desarrolladores que quieran ejecutar un modelo conversacional de 1,2B parametros en hardware Apple con cuantizacion de alta fidelidad. La tabla de precision del autor reporta una divergencia KL media de 0,001219 en WikiText-2 y un acuerdo top-1 del 98,020 % frente a la referencia BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia LiquidAI LFM2.5), transformer con entrenamiento de cuantizacion del KV-cache a 2 bits |
| Parametros totales | 1,2B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (MLX); el modelo base admite cuantizacion de KV-cache a 2 bits |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licenciante: Liquid AI, Inc.; uso comercial solo con ingresos anuales inferiores a 10 M USD) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia LFM2 de Liquid AI y se presenta como una variante de LFM2.5-1.2B-Instruct con entrenamiento consciente de cuantizacion del KV-cache para una cache de 2 bits. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada. La innovacion tecnica destacable es precisamente el entrenamiento con cache KV de 2 bits, que reduce drasticamente la memoria dedicada al contexto durante la inferencia.

Xylolabs realiza la conversion del checkpoint a MLX y la cuantizacion de los pesos a 8 bits. Es importante senalar que mlx-lm estandar no implementa la cache de 2 bits del checkpoint; ejecuta los pesos con sus propios tipos de cache. Para aprovechar la cache de 2 bits es necesario el runtime descrito en la model card de klein-ml/KV1-1.2B.

## Capacidades

- Generacion de texto conversacional en ingles (la model card no documenta otros idiomas).
- Conversacion multi-turno, segun el tag `conversational` del repositorio.
- Inferencia en Apple Silicon mediante mlx-lm y en Linux con CUDA 12 mediante mlx-lm[cuda12].
- Soporte de contexto de hasta 32K tokens segun la tabla de hardware del autor.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito; no disponible.
- No se documentan capacidades multilingues; no disponible.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo se ejecuta con mlx-lm en Apple Silicon y su tamano de 1,24 GB permite mantenerlo residente en memoria unificada mientras se atienden conversaciones multi-turno.
- Prototipado rapido en equipos Apple: al requerir solo `pip install mlx-lm` y una unica llamada a `mlx_lm.generate`, sirve para validar prompts y flujos conversacionales antes de escalar a modelos mayores.
- Procesamiento de documentos de hasta 32K tokens: la ventana de contexto permite resumir o extraer informacion de textos largos en una sola pasada, con la ventaja de la cache KV de 2 bits para reducir memoria.
- Despliegue en estaciones de trabajo con CUDA: la variante `mlx-lm[cuda12]` permite ejecutar el mismo checkpoint en GPUs NVIDIA (RTX 4090, RTX 3090, H100, entre otras) segun la tabla de hardware del autor.
- Evaluacion de tecnicas de cuantizacion: las tablas de divergencia KL y acuerdo top-1 por formato (8 bits MLX, GGUF BF16, Q2_K a Q8_0, 4 bits MLX) lo convierten en un banco de pruebas para comparar perdida de precision entre esquemas.
- Generacion de texto en entornos con restricciones de memoria: con 1,244 GB de pesos, cabe en GPUs de 24 GB o en Mac con memoria unificada, dejando margen amplio para el KV-cache y el resto del pipeline.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL media y acuerdo top-1 frente a la referencia BF16) sobre fragmentos de 512 tokens de WikiText-2, texto de chat y texto reservado. No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks de tareas.

| Formato | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,244 GB | 0,001219 | 98,020 % | 0,000999 | 98,618 % | 0,001056 | 98,137 % |
| Xylolabs GGUF BF16 | 2,343330 GB | 0,000045 | 99,598 % | 0,000032 | 99,725 % | 0,000038 | 99,745 % |
| Xylolabs GGUF Q2_K | 0,483402 GB | 0,489100 | 65,603 % | 0,364506 | 73,882 % | 0,530517 | 65,275 % |
| Xylolabs GGUF Q3_K_M | 0,600351 GB | 0,121888 | 81,426 % | 0,081154 | 87,588 % | 0,118618 | 83,118 % |
| Xylolabs GGUF IQ4_XS | 0,663380 GB | 0,047491 | 88,235 % | 0,033110 | 91,608 % | 0,047569 | 88,451 % |
| Xylolabs GGUF Q4_K_S | 0,700474 GB | 0,035893 | 89,833 % | 0,024449 | 92,559 % | 0,034045 | 90,686 % |
| Xylolabs GGUF Q4_K_M | 0,730899 GB | 0,032203 | 90,147 % | 0,022258 | 93,127 % | 0,030316 | 91,176 % |
| Xylolabs GGUF Q5_K_M | 0,843358 GB | 0,009376 | 94,716 % | 0,006321 | 96,275 % | 0,009376 | 94,853 % |
| Xylolabs GGUF Q6_K | 0,962847 GB | 0,004100 | 96,446 % | 0,002398 | 97,892 % | 0,003592 | 96,902 % |
| Xylolabs GGUF Q8_0 | 1,246257 GB | 0,000844 | 98,402 % | 0,000539 | 99,039 % | 0,000835 | 98,333 % |
| Xylolabs MLX 4-bit | 0,658540 GB | 0,104739 | 82,402 % | 0,067397 | 88,000 % | 0,099935 | 82,941 % |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,24 GB de pesos en 8 bits MLX; el KV-cache para 32K tokens depende del runtime y de si se usa la cache de 2 bits del checkpoint original.
- GPUs recomendadas segun la tabla del autor: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB).
- Apple Silicon: Mac Studio M5 Max (128 GB unificados), Mac Studio M5 Ultra (256 GB y 512 GB unificados) y DGX Spark (128 GB unificados).
- Cabe en GPUs de consumo: si, en RTX 4090, RTX 3090 y RTX 5090, con contexto de 32K.
- Opciones de despliegue: mlx-lm 0.32.2 o superior (Apple Silicon y Linux con CUDA 12). No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| KV1-1.2B-MLX-8bit (este) | 1,2B | 32K | safetensors MLX 8 bits | LFM Open License v1.0 | 1,244 GB; KL 0,001219 en WikiText-2 |
| KV1-1.2B-GGUF Q8_0 (Xylolabs) | 1,2B | 32K | GGUF Q8_0 | LFM Open License v1.0 | 1,246257 GB; KL 0,000844; mejor fidelidad que la variante MLX 8 bits |
| KV1-1.2B-GGUF BF16 (Xylolabs) | 1,2B | 32K | GGUF BF16 | LFM Open License v1.0 | 2,343330 GB; referencia de maxima fidelidad (KL 0,000045) |
| KV1-1.2B-MLX-4bit (Xylolabs) | 1,2B | 32K | safetensors MLX 4 bits | LFM Open License v1.0 | 0,658540 GB; KL 0,104739, perdida notable frente a 8 bits |

## Limitaciones y advertencias

- La licencia LFM Open License v1.0 restringe el uso comercial a empresas con ingresos anuales inferiores a 10 M USD; por encima de ese umbral se requiere licencia adicional de Liquid AI, Inc.
- mlx-lm estandar no implementa la cache KV de 2 bits del checkpoint; ejecutar el modelo con mlx-lm usa los tipos de cache propios de la libreria, no el esquema para el que fue entrenado.
- No se documentan idiomas soportados; la model card esta en ingles y no hay evidencia de capacidades multilingues.
- No se publican datos sobre sesgos, tasa de alucinacion ni evaluaciones de seguridad.
- No se documentan capacidades de tool calling, agentes, vision ni audio, lo que limita su uso en pipelines que requieran esas funciones.
- El recuento de parametros (1,2B) procede del nombre del modelo y no esta verificado.
- La cuantizacion a 8 bits introduce una perdida medible frente a BF16 (KL 0,001219 frente a 0,000045 en WikiText-2); para aplicaciones sensibles a la fidelidad conviene valorar la variante GGUF Q8_0 o BF16.
- Requiere mlx-lm 0.32.2 o superior; versiones anteriores pueden no cargar el checkpoint correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Modelo original de LiquidAI: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Variante GGUF de Xylolabs: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF
- Variante MLX 4 bits: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-4bit
- Benchmarks completos: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit/blob/main/NOTICE
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
