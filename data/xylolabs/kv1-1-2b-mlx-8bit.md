# Xylolabs/KV1-1.2B-MLX-8bit

## Resumen

KV1-1.2B-MLX-8bit es una version cuantizada a 8 bits en formato MLX del modelo klein-ml/KV1-1.2B, publicado por Xylolabs. El modelo base deriva a su vez de LiquidAI/LFM2.5-1.2B-Instruct, un transformer de 1.170 millones de parametros de la familia LFM2 (Liquid Foundation Models). La particularidad de esta variante es que el checkpoint original fue entrenado con cuantizacion del KV-cache consciente del entrenamiento (QAT) para operar con un cache de 2 bits, lo que reduce drasticamente la memoria necesaria durante la generacion con contextos largos.

Esta publicacion concreta no introduce cambios en los pesos mas alla de la conversion a MLX y la cuantizacion a 8 bits: el autor declara explicitamente que mlx-lm estandar no implementa el cache de 2 bits del checkpoint y que ejecuta los pesos con sus propios tipos de cache. Para aprovechar el cache de 2 bits hay que recurrir al runtime descrito en la model card de klein-ml.

El interes practico es disponer de un modelo conversacional pequeno (1,2B) ejecutable en Apple Silicon con MLX, con un peso de solo 1,24 GB y un contexto declarado de 32K tokens, lo que lo hace apto para prototipado local en portatiles y estaciones Mac. La licencia LFM Open v1.0 limita el uso comercial a empresas con ingresos anuales inferiores a 10 millones de dolares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer LFM2 (familia Liquid Foundation Models), con cuantizacion del KV-cache entrenada para 2 bits |
| Parametros totales | 1.170.340.608 (1,17B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (este repo, MLX); el ecosistema del modelo base incluye GGUF BF16, Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 y MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licenciante: Liquid AI, Inc.; uso comercial solo con ingresos anuales inferiores a 10M USD) |
| Formato de pesos | safetensors (MLX, 8-bit); tamano del repo 1,2 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia LFM2 de Liquid AI, con 1,17B parametros. La innovacion tecnica destacable de KV1-1.2B es la cuantizacion del KV-cache consciente del entrenamiento (QAT) para operar con un cache de 2 bits, lo que reduce el coste de memoria del cache durante la inferencia con contextos largos. Esta variante de Xylolabs no reentrena ni modifica la arquitectura: convierte el checkpoint a MLX y cuantiza los pesos a 8 bits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card no proporciona esos datos. La conversion a MLX requiere mlx-lm 0.32.2 o superior. El autor advierte que mlx-lm estandar no implementa el cache de 2 bits del checkpoint y ejecuta los pesos con sus propios tipos de cache; el runtime que si lo implementa se describe en la model card de klein-ml/KV1-1.2B.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generacion de texto general derivados del modelo instruct base LFM2.5-1.2B-Instruct.
- Ejecucion en Apple Silicon mediante MLX y en Linux con CUDA 12 via mlx-lm[cuda12].
- Contexto de 32K tokens segun la tabla de hardware de la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no se declaran.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado local en Mac: con 1,24 GB de pesos en MLX 8-bit, el modelo se ejecuta en portatiles Apple Silicon para experimentar con un asistente conversacional sin depender de la nube, gracias a mlx-lm 0.32.2 o superior.
- Asistente de escritorio con contexto largo: el contexto declarado de 32K tokens y el cache de 2 bits entrenado permiten mantener conversaciones con historial extenso o documentos largos en memoria reducida, siempre que se use un runtime que implemente el cache de 2 bits.
- Generacion de texto en pipelines de CI: la CLI `mlx_lm.generate` permite integrar el modelo en scripts de generacion de documentacion, resumenes o respuestas de prueba con una sola linea de comando.
- Evaluacion de cuantizacion: el repositorio incluye datos de divergencia KL y acuerdo top-1 frente a BF16 en WikiText-2, texto de chat y texto reservado, utiles para medir el impacto de la cuantizacion 8-bit antes de desplegar.
- Educacion e investigacion: modelo pequeno y ligero para estudiar tecnicas de QAT de KV-cache y comparar el comportamiento de distintos formatos (GGUF frente a MLX) con las metricas publicadas.
- Base para ajuste fino experimental: al ser un checkpoint de 1,17B en safetensors, sirve como punto de partida para experimentos de fine-tuning en hardware modesto, sujeto a los terminos de la licencia LFM Open v1.0.
- Despliegue en estaciones de trabajo con GPU: la tabla de hardware del autor lista RTX 4090, RTX 3090, RTX 5090, RTX 6000 Ada, H100, H200, B200, B300 y DGX Spark, todos con el mismo archivo de 1,24 GB y contexto de 32K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye metricas de fidelidad de cuantizacion: divergencia KL media y acuerdo top-1 frente a la referencia BF16 en fragmentos de 512 tokens de WikiText-2, texto de chat y texto reservado.

| Formato | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Reservado KL | top-1 |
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
| MLX 8-bit (este repo) | 1,244 GB | 0,001219 | 98,020% | 0,000999 | 98,618% | 0,001056 | 98,137% |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos MLX 8-bit ocupan 1,24 GB; el consumo real depende del cache KV y del runtime. No se publican cifras de VRAM total.
- GPU recomendadas segun la model card: RTX 4090 y RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB unificada), H200 (141 GB), B200 (192 GB), Mac Studio M5 Ultra (256 GB y 512 GB unificada) y B300 (288 GB).
- Cabe en GPU de consumo: si, el archivo de 1,24 GB cabe en cualquier GPU consumer moderna; la tabla del autor lo valida en RTX 3090, 4090 y 5090.
- Opciones de despliegue: mlx-lm (requiere 0.32.2 o superior) en Apple Silicon y en Linux con CUDA 12 mediante `mlx-lm[cuda12]`; la CLI `mlx_lm.generate` es el metodo documentado. Para el cache de 2 bits se necesita el runtime descrito en la model card de klein-ml/KV1-1.2B.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| KV1-1.2B-MLX-8bit (este) | 1,17B | 32K | LFM Open v1.0 (uso comercial <10M USD) | safetensors MLX 8-bit | Cache KV QAT a 2 bits; ejecucion en MLX |
| klein-ml/KV1-1.2B (base) | 1,17B | 32K | LFM Open v1.0 | safetensors | Checkpoint original con cache de 2 bits; runtime propio |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2B | no disponible | LFM Open v1.0 | safetensors | Modelo instruct original del que deriva KV1 |
| Variantes GGUF del mismo modelo | 1,17B | 32K | LFM Open v1.0 | GGUF (BF16 a Q2_K) | Mismo modelo en formato llama.cpp, con metricas de fidelidad publicadas |

## Limitaciones y advertencias

- El cache KV de 2 bits del checkpoint no esta implementado en mlx-lm estandar: ejecutar con mlx-lm usa otros tipos de cache y no reproduce el comportamiento previsto del modelo.
- La licencia LFM Open v1.0 restringe el uso comercial a empresas con ingresos anuales inferiores a 10 millones de dolares; por encima de ese umbral se requiere licencia adicional de Liquid AI, Inc.
- No se declaran idiomas soportados, por lo que el rendimiento multilingue es desconocido y no debe asumirse.
- No hay datos publicados de benchmarks de tareas (MMLU, HumanEval, GSM8K) ni de sesgos, alucinacion o robustez.
- El modelo tiene 1,17B parametros: su capacidad de razonamiento y conocimiento factual es limitada en comparacion con modelos de mayor tamano, con mayor riesgo de alucinacion en dominios especializados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria independiente.
- El contexto de 32K aparece en la tabla de hardware de la model card, no en una ficha tecnica detallada del modelo base; conviene verificarlo en el checkpoint original.
- No se dispone de informacion sobre tool calling, soporte de agentes ni modo thinking; no deben asumirse en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Modelo instruct original: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Licencia (LFM Open v1.0): https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit/blob/main/LICENSE
- Aviso legal del repositorio: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit/blob/main/NOTICE
- Datos de precision de cuantizacion: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit/blob/main/accuracy-by-size.csv
