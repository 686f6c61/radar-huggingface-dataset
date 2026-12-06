# Xylolabs/ERNIE-5.5-Flash-Preview-GGUF

## Resumen

ERNIE-5.5-Flash-Preview-GGUF es la versión cuantizada en formato GGUF del modelo ERNIE-5.5-Flash-Preview desarrollado por Baidu, publicada por Xylolabs. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 279.591.615.959 parámetros totales, diseñado para generación de texto y conversación, y orientado a su ejecución local mediante llama.cpp. La relevancia de esta publicación radica en que permite desplegar un modelo de escala frontera en hardware de gama alta pero relativamente accesible, incluidas estaciones de trabajo con memoria unificada y GPUs profesionales.

El repositorio ofrece múltiples niveles de cuantización (desde MXFP4-BF16 hasta IQ1_M) junto con una importance matrix propia, lo que permite ajustar el equilibrio entre calidad y requisitos de memoria según el hardware disponible. Los pesos están derivados de la publicación original de Baidu bajo licencia Apache 2.0, y el autor documenta métricas de divergencia KL y acuerdo top-1 frente a los pesos originales para cada nivel de cuantización.

La ventana de contexto que reporta el autor es de hasta 1M tokens en configuraciones con memoria suficiente, aunque las estimaciones de memoria se basan en el tamaño de archivo más la caché KV, no en velocidades medidas. El modelo soporta los idiomas inglés y chino, y está empaquetado para su uso con una versión específica de llama.cpp que incluye soporte para la arquitectura MoE de ERNIE 5.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; adaptador `ernie5_5_moe` requerido en MLX |
| Parametros totales | 279.591.615.959 (279,6 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M tokens (según memoria disponible; 32K en RTX PRO 6000 con IQ2_XXS, 256K en DGX Spark / Mac Studio M5 Max con Q2_K) |
| Tipos de cuantizacion | MXFP4-BF16, Q3_K_M, IQ3_XXS, Q2_K, IQ2_XXS, IQ1_M (más imatrix) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multiparte, 5 ficheros por cuantización) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts, tal como indican las etiquetas del repositorio y la necesidad de un adaptador específico `ernie5_5_moe` en mlx-lm. La versión GGUF se genera a partir de los pesos originales de Baidu, preservando los expertos enrutados en MXFP4 tal como se publicaron, con normas y tensores pequeños en F32 y el resto en BF16 (conservando exactamente los valores FP8 originales) en el fichero MXFP4-BF16. El autor indica que los ficheros GGUF funcionan con llama.cpp sin la cabeza de borrador DSpark.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. La innovación técnica destacable en esta publicación es el proceso de cuantización con importance matrix (imatrix) propia, utilizada para los niveles IQ1_M a Q3_K_M, junto con la documentación de métricas de fidelidad (KL y top-1) frente a los pesos originales.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, `conversational`).
- Razonamiento y generación de contenido en inglés y chino.
- Ejecución local mediante llama.cpp con soporte de plantilla de chat (`--jinja`, `chat_template.jinja`).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Soporte de arquitectura MoE con offloading de expertos a RAM del sistema (`--n-cpu-moe`).
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Despliegue local de un modelo de gran escala en estaciones de trabajo con memoria unificada: con 128 GB (DGX Spark o Mac Studio M5 Max) se puede ejecutar el fichero Q2_K con contexto de hasta 256K, adecuado para asistentes de código y análisis de documentos largos sin depender de la nube.
- Procesamiento de documentos extensos en chino e inglés: la ventana de hasta 1M tokens en configuraciones con 256 GB o más permite resumir, extraer y responder preguntas sobre corpus muy largos en una sola pasada.
- Inferencia en servidor con una sola GPU: en una H200 (141 GB) el fichero Q2_K permite contexto de 1M, útil para servicios de generación de texto con requisitos de privacidad que impiden usar APIs externas.
- Investigación sobre cuantización: las métricas de KL y top-1 por nivel de cuantización permiten estudiar el impacto de la compresión en la calidad y elegir el punto de equilibrio adecuado para cada tarea.
- Evaluación comparativa de modelos MoE de gran escala: el repositorio facilita reproducir experimentos con llama.cpp sobre la arquitectura ERNIE 5.5 sin necesidad de infraestructura propietaria.
- Desarrollo y pruebas de aplicaciones conversacionales en local: la integración con `llama-server` y plantilla de chat Jinja permite levantar un endpoint compatible con clientes de chat para prototipado.
- Offloading híbrido CPU/GPU: con `--n-cpu-moe 43` se mantienen los pesos de expertos en RAM del sistema (97,9 GB con Q2_K), lo que permite ejecutar el modelo en equipos con menos VRAM que el tamaño total del fichero.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a los pesos originales (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q3_K_M | 138,51 GB | 0,159302 | 88,93% | 0,034455 | 93,82% | 0,064832 | 91,10% |
| IQ3_XXS | 127,23 GB | 0,225180 | 86,94% | 0,050677 | 92,61% | 0,101372 | 87,88% |
| Q2_K | 108,21 GB | 0,451899 | 80,26% | 0,099800 | 88,94% | 0,197415 | 83,57% |
| IQ2_XXS | 82,84 GB | 0,781156 | 72,97% | 0,251677 | 84,04% | 0,370447 | 78,00% |
| IQ1_M | 72,97 GB | 1,119074 | 66,62% | 0,404082 | 79,51% | 0,622966 | 70,45% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada según fichero: desde 72,97 GB (IQ1_M) hasta 162,20 GB (MXFP4-BF16), más la caché KV.
- RTX PRO 6000 Blackwell (96 GB GDDR7): IQ2_XXS (82,8 GB) con contexto de 32K.
- DGX Spark y Mac Studio M5 Max (128 GB unificada): Q2_K (108,2 GB) con contexto de 256K.
- H200 (141 GB HBM3e): Q2_K con contexto de 1M.
- B200 (192 GB) y B300 (288 GB HBM3e): MXFP4-BF16 (162,2 GB) con contexto de 256K y 1M respectivamente.
- Mac Studio M5 Ultra (256 GB y 512 GB unificada): MXFP4-BF16 con contexto de 1M.
- Offloading de expertos a RAM del sistema con `--n-cpu-moe 43`: 97,9 GB de pesos de expertos en RAM con Q2_K.
- Despliegue: llama.cpp compilado desde la pull request #31925 (commit `7d9d5c35`), con `llama-server`, `--jinja`, plantilla de chat y `-ngl 99`. No se documentan opciones para vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles (las estimaciones del autor se basan en tamaño de archivo y memoria, no en velocidades medidas).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, el propio repositorio menciona los pesos originales `baidu/ERNIE-5.5-Flash-Preview` (FP8, licencia Apache 2.0) como alternativa de mayor precisión y mayor requisito de memoria, y el ecosistema mlx-lm como vía de ejecución alternativa que requiere un adaptador `ernie5_5_moe` ausente en la versión estándar.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Los niveles de cuantización agresivos (IQ2_XXS, IQ1_M) degradan notablemente la fidelidad: top-1 de 72,97% y 66,62% en WikiText-2 respectivamente.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de factualidad.
- No se documentan sesgos conocidos en la información disponible.
- Requiere una compilación específica de llama.cpp (PR #31925); no funciona con versiones estándar ni con MLX sin adaptador.
- Las estimaciones de contexto y memoria son teóricas (tamaño de archivo más caché KV), no medidas empíricamente.
- El repositorio ocupa 687,8 GB, lo que exige espacio de almacenamiento considerable para descargar varias cuantizaciones.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los términos de la publicación original de Baidu.
- No se documentan capacidades de tool calling, agentes o modo de razonamiento extendido, lo que limita su uso en pipelines agénticos sin validación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ERNIE-5.5-Flash-Preview-GGUF
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Pull request de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/31925
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- mlx-lm: https://github.com/ml-explore/mlx-lm
- BENCHMARKS.md: https://huggingface.co/Xylolabs/ERNIE-5.5-Flash-Preview-GGUF/blob/main/BENCHMARKS.md
