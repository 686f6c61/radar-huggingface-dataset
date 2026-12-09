# Xylolabs/ERNIE-5.5-Flash-Preview-GGUF

## Resumen

ERNIE-5.5-Flash-Preview-GGUF es la versión cuantizada en formato GGUF del modelo ERNIE-5.5-Flash-Preview desarrollado por Baidu, publicada por el usuario Xylolabs. Se trata de un modelo de generación de texto de arquitectura Mixture of Experts (MoE) con 279.591.615.959 parámetros totales, orientado a conversación y generación de texto en inglés y chino. Su relevancia radica en que permite ejecutar un modelo de escala frontera en hardware de una sola GPU o en estaciones de trabajo con memoria unificada, algo imposible con los pesos originales en FP8.

La conversión incluye seis niveles de cuantización que van desde 72,97 GB (IQ1_M) hasta 162,20 GB (MXFP4-BF16), lo que la convierte en una de las pocas distribuciones públicas que hacen viable el despliegue local de un MoE de casi 280.000 millones de parámetros. El repositorio incluye una matriz de importancia (imatrix) de 1,10 GB utilizada para los niveles IQ1_M a Q3_K_M, y el autor publica métricas de divergencia KL y acuerdo top-1 frente a los pesos originales.

Requiere una compilación específica de llama.cpp (pull request #31925, commit `7d9d5c35`) para funcionar, y no incluye la cabeza de borrador DSpark del modelo original. La licencia es Apache 2.0, heredada del release de Baidu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parametros totales | 279.591.615.959 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M en configuraciones de hardware alto (estimado por el autor); 32K en RTX PRO 6000 Blackwell |
| Tipos de cuantizacion | MXFP4-BF16, Q3_K_M, IQ3_XXS, Q2_K, IQ2_XXS, IQ1_M |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en 5 partes por archivo |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts (MoE), según indican las etiquetas del repositorio y la referencia del autor a los "routed experts". Los pesos originales de Baidu se distribuyen en FP8, y la conversión de Xylolabs preserva los expertos enrutados en MXFP4 tal como se publicaron, con normas y tensores pequeños en F32 y el resto en BF16 (los valores FP8 exactos). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que la model card del repositorio cuantizado no los detalla.

La innovación técnica destacable de esta distribución es el proceso de cuantización con matriz de importancia (imatrix), que permite niveles agresivos como IQ1_M e IQ2_XXS manteniendo una divergencia KL controlada. El autor publica métricas de fidelidad frente a los pesos originales (WikiText-2 KL, Chat KL y Held-out KL con su acuerdo top-1), lo que permite evaluar el compromiso entre tamaño y calidad. El modelo original incluye una cabeza de borrador DSpark que no se incluye en esta conversión GGUF.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Razonamiento y comprensión de lenguaje natural a escala de modelo frontera.
- Generación de código (implícita en un modelo de esta categoría, aunque no se detalla explícitamente en la model card).
- Capacidades matemáticas (no documentadas explícitamente en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- Modo thinking: no disponible en la información proporcionada.
- Visión y audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un modelo de escala frontera en una sola GPU: con la cuantización IQ2_XXS (82,84 GB) cabe en una RTX PRO 6000 Blackwell de 96 GB con 32K de contexto, lo que permite ejecutar un MoE de 280.000 millones de parámetros en hardware de estación de trabajo.
- Servicio de conversación en chino e inglés: el modelo está entrenado para ambos idiomas y puede gestionar diálogos multi-turno con contexto largo (hasta 1M en configuraciones de memoria alta), adecuado para asistentes bilingües.
- Procesamiento de documentos extensos: con 256K o 1M de contexto en un B200, H200 o Mac Studio de memoria unificada, se pueden analizar contratos, informes o bases de código completas en una sola pasada.
- Investigación en cuantización: los seis niveles publicados con métricas KL y top-1 permiten estudiar el compromiso entre tamaño y calidad en modelos MoE de gran escala, y el archivo imatrix facilita reproducir el proceso.
- Desarrollo y pruebas en Apple Silicon: con Q2_K (108,21 GB) en un Mac Studio M5 Max o Ultra, se puede ejecutar el modelo con llama.cpp sin GPU dedicada, útil para prototipado e investigación.
- Fine-tuning y evaluación comparativa: al estar bajo Apache 2.0, se puede usar como base para experimentos académicos o industriales sin restricciones de uso comercial, comparando su comportamiento con otros MoE de escala similar.
- Inferencia en clúster con offload de expertos: la opción `--n-cpu-moe 43` permite mantener los pesos de expertos en RAM del sistema (97,9 GB con Q2_K), habilitando configuraciones híbridas GPU+CPU en servidores con menos VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente a los pesos originales:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q3_K_M | 138,51 GB | 0,159302 | 88,93% | 0,034455 | 93,82% | 0,064832 | 91,10% |
| IQ3_XXS | 127,23 GB | 0,225180 | 86,94% | 0,050677 | 92,61% | 0,101372 | 87,88% |
| Q2_K | 108,21 GB | 0,451899 | 80,26% | 0,099800 | 88,94% | 0,197415 | 83,57% |
| IQ2_XXS | 82,84 GB | 0,781156 | 72,97% | 0,251677 | 84,04% | 0,370447 | 78,00% |
| IQ1_M | 72,97 GB | 1,119074 | 66,62% | 0,404082 | 79,51% | 0,622966 | 70,45% |

## Requisitos de hardware

- VRAM/RAM estimada según cuantización: IQ1_M 72,97 GB, IQ2_XXS 82,84 GB, Q2_K 108,21 GB, IQ3_XXS 127,23 GB, Q3_K_M 138,51 GB, MXFP4-BF16 162,20 GB. A ello hay que sumar la caché KV (f16).
- GPU recomendadas por configuración del autor:
  - RTX PRO 6000 Blackwell (96 GB GDDR7): IQ2_XXS con 32K de contexto.
  - Una H200 (141 GB HBM3e): Q2_K con 1M de contexto.
  - Una B200 (192 GB): MXFP4-BF16 con 256K de contexto.
  - Una B300 (288 GB HBM3e): MXFP4-BF16 con 1M de contexto.
- Memoria unificada: DGX Spark (128 GB) y Mac Studio M5 Max (128 GB) con Q2_K y 256K de contexto; Mac Studio M5 Ultra (256 GB y 512 GB) con MXFP4-BF16 y 1M de contexto.
- Offload a CPU: `--n-cpu-moe 43` mantiene los expertos en RAM del sistema (97,9 GB con Q2_K), lo que permite configuraciones híbridas.
- Opciones de despliegue: llama.cpp (compilación específica del PR #31925, commit `7d9d5c35`), con `llama-server` y plantilla de chat `chat_template.jinja`. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas ni de especificaciones completas de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A nivel estructural, este modelo se sitúa en la categoría de MoE de escala frontera (≈280.000 millones de parámetros totales) distribuidos en GGUF, un nicho con pocas alternativas públicas de tamaño similar. La comparación con otros MoE de gran escala requeriría datos de benchmarks y de parámetros activos que no se han publicado en esta ficha.

| Modelo | Parametros totales | Contexto | Licencia | Formato |
|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview (este) | 279.591.615.959 | hasta 1M (según hardware) | Apache 2.0 | GGUF |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se documenta soporte de castellano ni de otros idiomas.
- No se han publicado benchmarks de tareas, por lo que el rendimiento real en razonamiento, código o matemáticas no está verificado de forma independiente.
- La cuantización introduce degradación medible: IQ1_M pierde aproximadamente 22 puntos de acuerdo top-1 en WikiText-2 (66,62% frente al 88,93% de Q3_K_M), lo que puede afectar a tareas sensibles a la precisión.
- Requiere una compilación específica de llama.cpp (PR #31925); no funciona con versiones estándar ni con mlx-lm sin un adaptador `ernie5_5_moe` que no está en la versión estándar.
- No incluye la cabeza de borrador DSpark del modelo original, por lo que no se beneficia de decodificación especulativa nativa.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala; no se documentan medidas específicas de mitigación.
- Sesgos conocidos: no documentados en la información disponible.
- El tamaño del repositorio (687,8 GB) y de cada archivo (hasta 162,20 GB en 5 partes) exige almacenamiento considerable y descargas largas.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones del modelo base de Baidu y las obligaciones de atribución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ERNIE-5.5-Flash-Preview-GGUF
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Pull request de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/31925
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/ERNIE-5.5-Flash-Preview-GGUF/blob/main/BENCHMARKS.md
- Gráfica de divergencia KL: https://huggingface.co/Xylolabs/ERNIE-5.5-Flash-Preview-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de acuerdo top-1: https://huggingface.co/Xylolabs/ERNIE-5.5-Flash-Preview-GGUF/resolve/main/accuracy-top1-dark.png
