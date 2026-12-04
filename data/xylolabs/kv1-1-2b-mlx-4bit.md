# Xylolabs/KV1-1.2B-MLX-4bit

## Resumen

KV1-1.2B-MLX-4bit es una version cuantizada a 4 bits en formato MLX de los pesos del modelo klein-ml/KV1-1.2B, publicado por Xylolabs. El modelo original deriva de LiquidAI/LFM2.5-1.2B-Instruct, un transformer de la familia LFM2 de Liquid AI, y ha sido sometido a un entrenamiento de cuantizacion consciente (QAT) de la cache KV para operar con una cache de 2 bits. Esta publicacion concreta se limita a convertir el checkpoint a MLX y cuantizar los pesos a 4 bits para su ejecucion en Apple silicon y en Linux con CUDA 12.

El modelo resuelve el problema de desplegar un LLM conversacional de 1.170 millones de parametros en hardware de consumo y en entornos Apple, con un peso de repositorio de 0,7 GB y un fichero de pesos de 0,66 GB. Su interes radica en la combinacion de un modelo base pequeno con una cache KV de baja precision, lo que reduce el coste de memoria en contextos largos (hasta 32K tokens segun la model card) sin renunciar a la generacion de texto conversacional.

Es relevante ahora porque permite ejecutar inferencia de un modelo de la familia LFM2.5 con mlx-lm 0.32.2 o superior tanto en Mac como en GPUs NVIDIA, y porque la model card publica una tabla de fidelidad de cuantizacion (divergencia KL y acuerdo top-1) frente a BF16, lo que facilita evaluar el coste de la cuantizacion a 4 bits antes de adoptarlo. No obstante, el propio autor advierte de que mlx-lm estandar no implementa la cache KV de 2 bits del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia LFM2 (tag lfm2), con cuantizacion consciente de cache KV a 2 bits |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits (MLX); el repositorio base ofrece tambien GGUF Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 y MLX 8-bit |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licencia "other", licenciante Liquid AI, Inc.) |
| Formato de pesos | safetensors (MLX), fichero model.safetensors de 0,66 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia LFM2 (Liquid Foundation Models 2) de Liquid AI, con 1.170 millones de parametros. El checkpoint original klein-ml/KV1-1.2B se deriva de LiquidAI/LFM2.5-1.2B-Instruct y se ha sometido a un entrenamiento de cuantizacion consciente de la cache KV para que esta opere a 2 bits. Xylolabs ha realizado unicamente la conversion del checkpoint a MLX y la cuantizacion de los pesos a 4 bits; no se documenta en la informacion disponible ningun entrenamiento adicional, composicion del dataset ni fases de RLHF o DPO.

La innovacion tecnica destacable es la cuantizacion de la cache KV a 2 bits mediante QAT, que reduce la memoria necesaria para contextos largos. La model card advierte de que mlx-lm estandar no implementa esa cache de 2 bits y ejecuta los pesos con sus propios tipos de cache; para el runtime que si la implementa remite a la model card de klein-ml. La cuantizacion a 4 bits de los pesos se evalua con divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre fragmentos de 512 tokens de WikiText-2, texto de chat y texto reservado.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y respuesta a instrucciones heredados del modelo base LFM2.5-1.2B-Instruct.
- Ejecucion en Apple silicon mediante mlx-lm y en Linux con CUDA 12 mediante el extra mlx-lm[cuda12].
- Contexto de hasta 32K tokens segun la tabla de hardware de la model card.
- Soporte de cache KV de 2 bits en el runtime adecuado (no en mlx-lm estandar).
- Capacidades multilingues: no disponible.
- Tool calling, function calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con mlx-lm en Apple silicon con un fichero de 0,66 GB, adecuado para prototipos de chat en un Mac Studio o MacBook con memoria unificada.
- Inferencia en GPUs de consumo: con 0,66 GB de pesos cabe holgadamente en una RTX 4090 o RTX 3090 de 24 GB y permite reservar el resto de VRAM para la cache KV de 32K tokens.
- Despliegue en estaciones de trabajo NVIDIA: la model card contempla RTX 6000 Ada, H100, H200, B200 y B300, lo que permite servir el modelo en infraestructura de centro de datos con CUDA 12.
- Evaluacion de cuantizacion: la tabla de divergencia KL y acuerdo top-1 frente a BF16 permite comparar el coste de la cuantizacion 4-bit MLX (KL 0,1047 en WikiText-2, top-1 82,4%) con alternativas GGUF antes de fijar un formato en produccion.
- Experimentacion con cache KV de baja precision: util para investigadores que quieran medir el efecto de una cache de 2 bits en tareas de contexto largo, usando el runtime de klein-ml.
- Generacion de texto en pipelines ligeros: al ser un modelo de 1,2B, encaja en tareas de resumen, clasificacion o respuesta automatizada donde el coste por token y la huella de memoria son criticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente publica metricas de fidelidad de cuantizacion frente a BF16:

| Formato | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| GGUF BF16 | 2,343 GB | 0,000045 | 99,598% | 0,000032 | 99,725% | 0,000038 | 99,745% |
| GGUF Q2_K | 0,483 GB | 0,489100 | 65,603% | 0,364506 | 73,882% | 0,530517 | 65,275% |
| GGUF Q3_K_M | 0,600 GB | 0,121888 | 81,426% | 0,081154 | 87,588% | 0,118618 | 83,118% |
| GGUF IQ4_XS | 0,663 GB | 0,047491 | 88,235% | 0,033110 | 91,608% | 0,047569 | 88,451% |
| GGUF Q4_K_S | 0,700 GB | 0,035893 | 89,833% | 0,024449 | 92,559% | 0,034045 | 90,686% |
| GGUF Q4_K_M | 0,731 GB | 0,032203 | 90,147% | 0,022258 | 93,127% | 0,030316 | 91,176% |
| GGUF Q5_K_M | 0,843 GB | 0,009376 | 94,716% | 0,006321 | 96,275% | 0,009376 | 94,853% |
| GGUF Q6_K | 0,963 GB | 0,004100 | 96,446% | 0,002398 | 97,892% | 0,003592 | 96,902% |
| GGUF Q8_0 | 1,246 GB | 0,000844 | 98,402% | 0,000539 | 99,039% | 0,000835 | 98,333% |
| MLX 4-bit | 0,659 GB | 0,104739 | 82,402% | 0,067397 | 88,000% | 0,099935 | 82,941% |
| MLX 8-bit | 1,244 GB | 0,001219 | 98,020% | 0,000999 | 98,618% | 0,001056 | 98,137% |

## Requisitos de hardware

- VRAM estimada para inferencia: 0,66 GB para los pesos en 4 bits MLX; el resto de memoria se destina a la cache KV. Con contexto de 32K la cache KV de 2 bits reduce el consumo, pero el requisito exacto no esta disponible.
- GPUs recomendadas segun la model card: RTX 4090, RTX 3090, RTX 5090, RTX 6000 Ada, H100, H200, B200 y B300, todas con el fichero model.safetensors de 0,66 GB y contexto de 32K.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y RTX 5090, y en equipos Apple silicon con memoria unificada (Mac Studio M5 Max, M5 Ultra y DGX Spark).
- Opciones de despliegue: mlx-lm 0.32.2 o superior (Apple silicon y Linux con CUDA 12); para la cache KV de 2 bits se requiere el runtime descrito en la model card de klein-ml. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI para este checkpoint MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/KV1-1.2B-MLX-4bit | 1,17B | 32K | MLX safetensors 4-bit | LFM Open 1.0 | Cache KV 2 bits via QAT; 0,66 GB |
| klein-ml/KV1-1.2B | 1,17B | 32K (segun model card base) | safetensors | LFM Open 1.0 | Checkpoint base del que deriva esta version |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2B (aprox.) | no disponible | safetensors | LFM Open 1.0 | Modelo instruct original de Liquid AI |
| Formatos GGUF de Xylolabs (Q4_K_M, Q8_0, etc.) | 1,17B | 32K | GGUF | LFM Open 1.0 | Alternativa para llama.cpp; el Q4_K_M (0,731 GB) logra top-1 90,1% frente al 82,4% del MLX 4-bit |

## Limitaciones y advertencias

- La cuantizacion MLX 4-bit degrada la fidelidad: divergencia KL de 0,104739 y acuerdo top-1 del 82,402% en WikiText-2, frente a 0,032203 y 90,147% del GGUF Q4_K_M. Para tareas sensibles conviene valorar MLX 8-bit o GGUF de mayor precision.
- mlx-lm estandar no implementa la cache KV de 2 bits del checkpoint; se ejecuta con sus propios tipos de cache, por lo que el beneficio de memoria de la cache de 2 bits no se materializa sin el runtime adecuado.
- Requiere mlx-lm 0.32.2 o superior; versiones anteriores no estan soportadas.
- Licencia LFM Open License v1.0: el uso comercial exige ingresos anuales inferiores a 10 millones de dolares; por encima de ese umbral se necesita licencia adicional de Liquid AI, Inc.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; es un modelo de 1,2B, por lo que la fiabilidad en razonamiento complejo es limitada frente a modelos mayores.
- Idiomas soportados: no disponible; no se documenta cobertura multilingue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- La fecha de creacion indicada (2026-12-03) es futura respecto a la informacion habitual de publicaciones; conviene verificar la vigencia del checkpoint antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-4bit
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Modelo instruct original: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Licencia: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-4bit/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-4bit/blob/main/NOTICE
- Datos de precision de cuantizacion: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-4bit/blob/main/accuracy-by-size.csv
