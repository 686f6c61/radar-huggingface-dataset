# Xylolabs/KV1-1.2B-GGUF

## Resumen

KV1-1.2B-GGUF es la colección de conversiones al formato GGUF del modelo klein-ml/KV1-1.2B, un modelo de lenguaje de 1.170 millones de parámetros derivado de LiquidAI/LFM2.5-1.2B-Instruct mediante entrenamiento consciente de la cuantización de la caché KV (KV-cache quantization-aware training) para operar con una caché de 2 bits. Lo publica Xylolabs, que se encarga exclusivamente de la conversión a GGUF y de la cuantización de los ficheros no-BF16 usando su propia matriz de importancia (imatrix). El modelo subyacente pertenece a la familia LFM2 de Liquid AI, una arquitectura híbrida orientada a eficiencia en dispositivos de borde.

La relevancia de esta publicación es doble. Por un lado, ofrece un abanico amplio de cuantizaciones (desde BF16 de 2,34 GB hasta IQ1_S de 0,30 GB) con métricas de divergencia KL y acuerdo top-1 frente al BF16 publicadas por el autor, lo que permite elegir el fichero en función de la memoria disponible con datos objetivos. Por otro lado, el checkpoint original incorpora una innovación poco común: entrenamiento para una caché KV de 2 bits, que reduce drásticamente el coste de memoria del contexto.

Es importante advertir que llama.cpp estándar no implementa la caché KV de 2 bits del checkpoint original; ejecuta los pesos con los tipos de caché que soporta. Para aprovechar la caché de 2 bits hay que usar el runtime específico indicado en la model card de klein-ml. La licencia es la LFM Open License v1.0, con uso comercial permitido solo bajo un umbral de facturación anual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia Liquid AI); arquitectura exacta no detallada en la informacion disponible |
| Parametros totales | 1.170.340.608 (1,17 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | BF16, Q2_K, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licensor: Liquid AI, Inc.; uso comercial con ingresos anuales inferiores a 10 M USD) |
| Formato de pesos | GGUF (llama.cpp); BF16 como conversion sin cuantizar |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia LFM2 de Liquid AI, presentada en la model card como una arquitectura de la que no se detallan componentes internos en la informacion proporcionada. El checkpoint KV1-1.2B se deriva de LFM2.5-1.2B-Instruct mediante entrenamiento consciente de la cuantizacion de la caché KV para una caché de 2 bits, lo que constituye la innovación técnica principal: reduce el coste de memoria asociado al contexto durante la inferencia. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La aportación de Xylolabs se limita a la conversión a GGUF y a la cuantización de los ficheros no-BF16 con su propia matriz de importancia (imatrix.gguf, 2,34 MB). El BF16 es la conversión sin cuantizar y sirve de referencia para las métricas de fidelidad. Los ficheros por debajo de 4,5 bits por peso (marcados como "pending" y con asterisco) están pensados para entornos con memoria muy limitada y degradan notablemente la fidelidad.

## Capacidades

- Generación de texto conversacional: el modelo base es un Instruct derivado de LFM2.5-1.2B-Instruct y la pipeline declarada es text-generation.
- Conversación multi-turno: la etiqueta conversational y la ventana de 32K permiten mantener diálogos con contexto extenso.
- Eficiencia en memoria de contexto: el checkpoint original está entrenado para una caché KV de 2 bits, lo que reduce el consumo de memoria del contexto (requiere el runtime que implementa esa caché).
- Ejecución local en llama.cpp: los ficheros GGUF funcionan con builds de llama.cpp que soporten LFM2.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingües: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en dispositivos de borde y hardware modesto: con el fichero Q4_K_M (0,73 GB) el modelo cabe en GPUs de consumo y en equipos con poca memoria, lo que permite desplegar generación de texto local sin depender de la nube.
- Asistentes conversacionales locales: la ventana de 32K y el formato GGUF permiten ejecutar un chat multi-turno en un portátil con llama.cpp, manteniendo el contexto de la conversación.
- Prototipado rápido de aplicaciones de texto: el BF16 (2,34 GB) y el Q8_0 (1,25 GB) ofrecen fidelidad alta (KL de 0,000045 y 0,000844 en WikiText-2) para validar pipelines antes de pasar a producción.
- Despliegue en entornos con restricciones de memoria: las cuantizaciones IQ2 e IQ1 (desde 0,30 GB) permiten ejecutar el modelo en dispositivos con muy poca RAM o VRAM, asumiendo la pérdida de calidad documentada (por ejemplo, IQ1_S con KL de 2,08 bits por peso).
- Evaluación de técnicas de cuantización: la tabla de divergencia KL y acuerdo top-1 por fichero sirve para estudiar el compromiso entre tamaño y fidelidad en un modelo pequeño con caché KV comprimida.
- Experimentación con caché KV de 2 bits: usando el runtime de klein-ml, el modelo permite medir el ahorro de memoria de contexto en tareas de generación larga, algo poco habitual en modelos de este tamaño.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización (divergencia KL media y acuerdo top-1 frente al BF16) medidas sobre fragmentos de 512 tokens de WikiText-2, texto de chat y texto reservado. No se publican resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros).

| Fichero | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 | 2,343 GB | 0,000045 | 99,598% | 0,000032 | 99,725% | 0,000038 | 99,745% |
| Q2_K | 0,483 GB | 0,489100 | 65,603% | 0,364506 | 73,882% | 0,530517 | 65,275% |
| Q3_K_M | 0,600 GB | 0,121888 | 81,426% | 0,081154 | 87,588% | 0,118618 | 83,118% |
| IQ4_XS | 0,663 GB | 0,047491 | 88,235% | 0,033110 | 91,608% | 0,047569 | 88,451% |
| Q4_K_S | 0,700 GB | 0,035893 | 89,833% | 0,024449 | 92,559% | 0,034045 | 90,686% |
| Q4_K_M | 0,731 GB | 0,032203 | 90,147% | 0,022258 | 93,127% | 0,030316 | 91,176% |
| Q5_K_M | 0,843 GB | 0,009376 | 94,716% | 0,006321 | 96,275% | 0,009376 | 94,853% |
| Q6_K | 0,963 GB | 0,004100 | 96,446% | 0,002398 | 97,892% | 0,003592 | 96,902% |
| Q8_0 | 1,246 GB | 0,000844 | 98,402% | 0,000539 | 99,039% | 0,000835 | 98,333% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,30 GB (IQ1_S) y 2,34 GB (BF16) solo para pesos; hay que sumar la memoria de la caché KV según el contexto (32K en la tabla del autor).
- GPU recomendadas por el autor: RTX 4090 o RTX 3090 (24 GB) con BF16 y contexto de 32K; RTX 5090 (32 GB); RTX 6000 Ada (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); B200 (192 GB); B300 (288 GB).
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~1 GB de VRAM libre usando cuantizaciones Q4 o inferiores; el BF16 requiere unos 2,34 GB más caché.
- Memoria unificada: el autor lista DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256/512 GB) como opciones válidas.
- Opciones de despliegue: llama.cpp (requiere build con soporte LFM2); el ejemplo de la model card usa llama-cli. Para la caché KV de 2 bits hace falta el runtime específico indicado en la model card de klein-ml, ya que llama.cpp estándar no la implementa.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| KV1-1.2B-GGUF | 1,17 B | 32K | GGUF | LFM Open License v1.0 | Cuantizaciones con imatrix propia; caché KV de 2 bits en el checkpoint original |
| LFM2.5-1.2B-Instruct | no disponible | no disponible | no disponible | LFM Open License v1.0 | Modelo base del que deriva KV1; sin entrenamiento específico de caché KV de 2 bits |
| klein-ml/KV1-1.2B | 1,17 B | 32K | no disponible | LFM Open License v1.0 | Checkpoint original con caché KV de 2 bits; runtime propio |

No se dispone de datos de benchmarks de tarea que permitan comparar el rendimiento cualitativo con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- llama.cpp estándar no implementa la caché KV de 2 bits del checkpoint; ejecuta los pesos con tipos de caché propios, por lo que se pierde la ventaja principal del entrenamiento original salvo que se use el runtime de klein-ml.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ3, IQ2, IQ1, marcadas como "pending") degradan mucho la fidelidad: IQ1_S baja a 2,081 bits por peso y el acuerdo top-1 cae drásticamente en Q2_K (65,6% en WikiText-2).
- Licencia LFM Open License v1.0: el uso comercial exige que los ingresos anuales sean inferiores a 10 M USD; hay que revisar LICENSE y NOTICE antes de producción.
- Riesgo de alucinación: no cuantificado en la informacion disponible; es esperable en un modelo de 1,17 B.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingüe.
- No se publican benchmarks de tarea (MMLU, HumanEval, GSM8K), solo métricas de fidelidad de cuantización.
- El repositorio ocupa 13,1 GB, pero cada fichero individual es pequeño; conviene descargar solo el GGUF necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: ./LICENSE (LFM Open License v1.0)
- Aviso legal: ./NOTICE
- Comparativa completa: ./BENCHMARKS.md
- Datos de precisión: ./accuracy-by-size.csv
