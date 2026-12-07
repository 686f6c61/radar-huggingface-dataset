# Xylolabs/KV1-1.2B-MLX-4bit

## Resumen

KV1-1.2B-MLX-4bit es una conversión a formato MLX con cuantización de pesos a 4 bits del modelo klein-ml/KV1-1.2B, publicado por Xylolabs. El modelo base deriva a su vez de LiquidAI/LFM2.5-1.2B-Instruct, un transformer de tipo LFM2 con 1.170.340.608 parámetros, y fue sometido a un entrenamiento con reconocimiento de cuantización de la caché KV orientado a operar con una caché de 2 bits.

El problema que resuelve esta variante es el despliegue eficiente en hardware Apple Silicon y en entornos Linux con CUDA 12 mediante la librería MLX: los pesos ocupan 0,659 GB, lo que permite ejecutar el modelo en GPUs de consumo y en equipos con memoria unificada. La model card declara una ventana de contexto de 32K tokens, si bien el repositorio no detalla la longitud de contexto nativa del modelo base.

La relevancia de esta ficha radica en que documenta una de las pocas conversiones MLX 4-bit de la familia LFM2, con métricas de fidelidad frente a BF16 publicadas por el autor (divergencia KL y acuerdo top-1 sobre WikiText-2, texto de chat y texto reservado), lo que permite evaluar la pérdida de calidad introducida por la cuantización antes de adoptarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM2 (transformer, según el tag `lfm2` de la model card) |
| Parámetros totales | 1.170.340.608 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (según la tabla de hardware de la model card) |
| Tipos de cuantización | 4 bits (MLX); el repositorio hermano GGUF ofrece BF16, Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K y Q8_0, y existe una variante MLX de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licenciante: Liquid AI, Inc.) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia LFM2 de Liquid AI, identificada en las etiquetas del repositorio como `lfm2`. Se trata de un transformer de 1,2B parámetros afinado como modelo instructivo (LFM2.5-1.2B-Instruct). La model card no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron fases de RLHF o DPO; esa información corresponde al modelo base y no se reproduce en este repositorio.

La innovación técnica destacable es el entrenamiento con reconocimiento de cuantización de la caché KV para operar con una caché de 2 bits, según declara el autor. Esta conversión concreta aplica cuantización de pesos a 4 bits y conversión a MLX. La model card advierte de que el `mlx-lm` estándar no implementa la caché KV de 2 bits del checkpoint y ejecuta los pesos con sus propios tipos de caché; para el runtime que sí la implementa remite a la model card de klein-ml. Se requiere `mlx-lm` 0.32.2 o superior.

## Capacidades

- Generación de texto y conversación multi-turno, según los tags `text-generation` y `conversational`.
- Razonamiento y respuesta a instrucciones, al derivar de un modelo instructivo (LFM2.5-1.2B-Instruct).
- Ejecución en Apple Silicon mediante MLX y en Linux con CUDA 12 mediante `mlx-lm[cuda12]`.
- Soporte de contexto largo de hasta 32K tokens según la tabla de hardware de la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en local sobre Mac: el modelo puede ejecutarse con `mlx_lm.generate` en equipos Apple Silicon con memoria unificada, lo que permite desplegar un chatbot sin dependencia de la nube y con los 0,659 GB de pesos en memoria.
- Generación de texto en GPUs de consumo: con 0,66 GB de pesos, cabe holgadamente en una RTX 4090 o RTX 3090 de 24 GB y deja margen para la caché KV de 32K tokens, lo que lo hace adecuado para prototipado rápido en estaciones de trabajo.
- Procesamiento de documentos largos: la ventana de 32K tokens permite resumir o extraer información de contratos, informes o hilos de correo sin truncar el contenido en fragmentos pequeños.
- Clasificación y etiquetado de texto por lotes: al ser un modelo pequeño y cuantizado, puede procesar grandes volúmenes de texto en pipelines batch con coste de memoria reducido.
- Evaluación de cuantización en investigación: las métricas de divergencia KL y acuerdo top-1 publicadas permiten usar este checkpoint como referencia para estudiar el impacto de la cuantización 4-bit frente a BF16 en modelos de 1,2B.
- Despliegue en dispositivos con memoria unificada limitada: la model card lista equipos como DGX Spark (128 GB unificados) o Mac Studio, donde el modelo ocupa una fracción mínima de la memoria disponible y deja espacio para otros procesos.
- Filtrado y moderación de contenido en tiempo casi real: el reducido tamaño del checkpoint permite baja latencia por petición en GPUs de consumo, adecuado para prefiltrar textos antes de pasarlos a modelos mayores.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización (divergencia KL media y acuerdo top-1 frente a la referencia BF16 del mismo formato) sobre fragmentos de 512 tokens de WikiText-2, texto de chat y texto reservado:

| Formato | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Reservado KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (este repo) | 0,659 GB | 0,104739 | 82,402% | 0,067397 | 88,000% | 0,099935 | 82,941% |
| GGUF BF16 | 2,343330 GB | 0,000045 | 99,598% | 0,000032 | 99,725% | 0,000038 | 99,745% |
| GGUF Q2_K | 0,483402 GB | 0,489100 | 65,603% | 0,364506 | 73,882% | 0,530517 | 65,275% |
| GGUF Q3_K_M | 0,600351 GB | 0,121888 | 81,426% | 0,081154 | 87,588% | 0,118618 | 83,118% |
| GGUF IQ4_XS | 0,663380 GB | 0,047491 | 88,235% | 0,033110 | 91,608% | 0,047569 | 88,451% |
| GGUF Q4_K_S | 0,700474 GB | 0,035893 | 89,833% | 0,024449 | 92,559% | 0,034045 | 90,686% |
| GGUF Q4_K_M | 0,730899 GB | 0,032203 | 90,147% | 0,022258 | 93,127% | 0,030316 | 91,176% |
| GGUF Q5_K_M | 0,843358 GB | 0,009376 | 94,716% | 0,006321 | 96,275% | 0,009376 | 94,853% |
| GGUF Q6_K | 0,962847 GB | 0,004100 | 96,446% | 0,002398 | 97,892% | 0,003592 | 96,902% |
| GGUF Q8_0 | 1,246257 GB | 0,000844 | 98,402% | 0,000539 | 99,039% | 0,000835 | 98,333% |
| MLX 8-bit | 1,243646 GB | 0,001219 | 98,020% | 0,000999 | 98,618% | 0,001056 | 98,137% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0,659 GB de pesos en 4 bits; a ello hay que sumar la memoria de la caché KV para el contexto utilizado (hasta 32K tokens).
- GPU recomendadas según la model card: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB).
- Cabe en GPU de consumo: sí; la tabla del autor lista explícitamente RTX 4090, RTX 3090 y RTX 5090 con contexto de 32K.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB y 512 GB).
- Opciones de despliegue: `mlx-lm` 0.32.2 o superior, con `mlx_lm.generate` como comando de referencia; en Linux con CUDA 12 se instala con `mlx-lm[cuda12]`. Para el runtime con caché KV de 2 bits, el autor remite a la model card de klein-ml.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KV1-1.2B-MLX-4bit (este repo) | 1,17B | 32K | MLX 4-bit, 0,659 GB | LFM Open 1.0 | Hugging Face (Xylolabs) |
| KV1-1.2B-MLX-8bit | 1,17B | 32K | MLX 8-bit, 1,244 GB | LFM Open 1.0 | Hugging Face (Xylolabs) |
| KV1-1.2B-GGUF (Q4_K_M) | 1,17B | 32K | GGUF, 0,731 GB | LFM Open 1.0 | Hugging Face (Xylolabs) |
| klein-ml/KV1-1.2B (base) | 1,17B | 32K | safetensors sin cuantizar | LFM Open 1.0 | Hugging Face (klein-ml) |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2B | no disponible | safetensors | LFM Open 1.0 | Hugging Face (LiquidAI) |

En fidelidad frente a BF16, el MLX 4-bit de este repositorio (KL 0,104739 en WikiText-2, top-1 82,402%) queda por detrás del GGUF IQ4_XS (KL 0,047491, top-1 88,235%) y del GGUF Q4_K_M (KL 0,032203, top-1 90,147%) con tamaños de fichero comparables, y muy por detrás del MLX 8-bit (KL 0,001219, top-1 98,020%) a costa de casi duplicar el tamaño.

## Limitaciones y advertencias

- La cuantización 4-bit introduce una pérdida de fidelidad medible: divergencia KL de 0,104739 y acuerdo top-1 del 82,402% en WikiText-2 frente a BF16, con un acuerdo del 88,000% en texto de chat. Para tareas sensibles a la precisión conviene valorar la variante de 8 bits o GGUF Q5/Q6.
- El `mlx-lm` estándar no implementa la caché KV de 2 bits del checkpoint y ejecuta los pesos con sus propios tipos de caché; el beneficio de memoria de la caché de 2 bits solo se obtiene con el runtime específico indicado por el autor.
- Licencia LFM Open v1.0: el uso comercial exige que los ingresos anuales sean inferiores a 10 millones de dólares; por encima de ese umbral es necesario un acuerdo con Liquid AI, Inc.
- Idiomas soportados no documentados en el repositorio: no hay garantía explícita de calidad en castellano ni en otros idiomas distintos del inglés.
- Riesgo de alucinación inherente a un modelo de 1,2B parámetros; no se han publicado evaluaciones de veracidad ni de sesgos.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) que permitan comparar su calidad con otros modelos de la misma categoría.
- El repositorio tiene 57 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- Fecha de creación declarada en 2026-12-03 y actualización en 2026-12-06: verificar la vigencia de los enlaces y del runtime antes de adoptarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-4bit
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Modelo origen de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Variante GGUF: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia (LFM Open License v1.0): https://huggingface.co/Xylolabs/KV1-1.2B-MLX-4bit/blob/main/LICENSE
- Aviso legal del repositorio: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-4bit/blob/main/NOTICE
- Benchmarks completos: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-4bit/blob/main/BENCHMARKS.md
