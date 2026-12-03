# Xylolabs/Qwen3.6-27B-GGUF

## Resumen

Xylolabs/Qwen3.6-27B-GGUF es una colección de pesos cuantizados en formato GGUF del modelo de texto Qwen/Qwen3.6-27B, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de Qwen con 26.895.998.464 parámetros (aproximadamente 27B) y pesos de referencia en BF16. Esta ficha cubre exclusivamente la distribución cuantizada; las capacidades del modelo subyacente se heredan del base.

La relevancia de esta publicación radica en que ofrece tres niveles de cuantización verificados con métricas de divergencia KL frente a los pesos BF16 de referencia, además de dos proyectores de visión opcionales (mmproj) que permiten procesar imágenes con los ficheros Q6_K y Q8_0. El fichero Q4_K_M fue reemplazado el 2 de diciembre de 2026 tras reducir su KL en WikiText-2 de 0,035809 a 0,015047.

La licencia es Apache 2.0 y los idiomas declarados son inglés y coreano. El repositorio ocupa 69,9 GB e incluye matrices imatrix para las cuantizaciones Q4_K_M y superiores, lo que permite reproducir el proceso de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.6-27B); pesos en formato GGUF para llama.cpp |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 256K según el fichero y el hardware (32K con Q4_K_M en 24 GB; 128K con Q8_0 en 48 GB; 256K con Q8_0 en 80 GB o más) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M (con imatrix dedicada) |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), más ficheros imatrix y proyectores mmproj en F16 y Q8_0 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 27B parámetros con pesos de referencia en BF16, según indica la model card. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO, ya que la model card de esta distribución cuantizada no los detalla.

La innovación técnica de esta publicación es el proceso de cuantización: Xylolabs genera matrices imatrix (`Qwen3.6-27B.imatrix` y `Qwen3.6-27B-Q4_K_M.imatrix`, 27,30 MB cada una) que se usan para guiar la cuantización de Q6_K y Q8_0, y de Q4_K_M respectivamente. Además, se incluyen dos proyectores de visión (`mmproj-Qwen3.6-27B-F16.gguf`, 0,928 GB, y `mmproj-Qwen3.6-27B-Q8_0.gguf`, 0,629 GB) que se pasan a llama.cpp mediante `--mmproj` para habilitar entrada de imágenes con los ficheros Q6_K o Q8_0. El fichero Q4_K_M no incluye capa MTP (multi-token prediction).

## Capacidades

- Generación de texto conversacional en inglés y coreano, según los idiomas declarados.
- Procesamiento de imágenes mediante los proyectores mmproj, disponible únicamente con los ficheros Q6_K y Q8_0.
- Compatible con el flag `--jinja` de llama.cpp, lo que permite plantillas de chat y tool calling según el soporte del modelo base.
- Modo de razonamiento controlable con `--reasoning off` en la CLI de llama.cpp.
- Ejecución local en CPU, GPU y memoria unificada mediante llama.cpp.
- No se dispone de información específica sobre soporte de agentes, multi-step reasoning o capacidades matemáticas más allá de lo que herede del modelo base Qwen3.6-27B.

## Casos de uso

- Despliegue local en estación de trabajo con GPU de 24 GB: usar `Qwen3.6-27B-Q4_K_M.gguf` (16,8 GB) en una RTX 4090 o RTX 3090 con 32K de contexto para asistentes conversacionales sin depender de la nube.
- Servicio de inferencia en GPU profesional: `Qwen3.6-27B-Q8_0.gguf` (29,0 GB) en una H100 de 80 GB permite 256K de contexto, adecuado para procesar documentos largos o conversaciones multi-turno extensas.
- Análisis de documentos con imágenes: combinar `Qwen3.6-27B-Q6_K.gguf` con `mmproj-Qwen3.6-27B-Q8_0.gguf` mediante `--mmproj` para tareas de descripción de imágenes o extracción de información de capturas y diagramas.
- Prototipado en Apple Silicon: Mac Studio M5 Max o M5 Ultra con memoria unificada de 128 GB o más ejecuta el fichero Q8_0 con contexto de hasta 256K, útil para desarrollo y pruebas sin GPU dedicada.
- Evaluación de cuantizaciones: las matrices imatrix y la tabla de KL permiten reproducir el pipeline de cuantización y medir el impacto de cada nivel de compresión antes de desplegar en producción.
- Atención al cliente en coreano e inglés: el modelo declara soporte para ambos idiomas, por lo que puede usarse en entornos bilingües con llama.cpp y una ventana de contexto amplia para historiales de conversación.
- Investigación sobre cuantización: los datos de divergencia KL y top-1 frente a BF16 permiten estudiar la relación entre tamaño de fichero y degradación de la distribución de salida.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Sí publica métricas de fidelidad de cuantización frente a los pesos BF16 de referencia:

| Cuantización | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q8_0 (Xylolabs) | 29,047 GB | 0,003514 | 98,667% | 0,000964 | 98,784% |
| Q6_K (Xylolabs) | 22,431 GB | 0,005024 | 97,873% | 0,002893 | 97,833% |
| Q4_K_M (Xylolabs, revisado) | 16,817 GB | 0,015047 | 95,569% | 0,019468 | 95,510% |
| llama.cpp Q6_K | 22,431 GB | 0,006756 | 97,407% | 0,003622 | 97,990% |
| llama.cpp Q5_K_M | 19,536 GB | 0,013483 | 96,299% | 0,010187 | 96,343% |
| llama.cpp Q3_K_M | 13,501 GB | 0,085259 | 88,966% | 0,108096 | 88,569% |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: 16,8 GB (Q4_K_M), 22,4 GB (Q6_K) y 29,0 GB (Q8_0) solo para los pesos; hay que sumar la memoria del contexto KV según la longitud configurada.
- GPU consumer: RTX 4090 y RTX 3090 (24 GB) con Q4_K_M y 32K de contexto; RTX 5090 (32 GB) con Q6_K y 32K de contexto.
- GPU profesional: RTX 6000 Ada o 2 x 24 GB (48 GB) con Q8_0 y 128K; H100 (80 GB) con Q8_0 y 256K; H200 (141 GB) y B200 (192 GB) con Q8_0 y 256K; B300 (288 GB) con Q8_0 y 256K.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256 GB o 512 GB) con Q8_0 y 256K.
- Despliegue: llama.cpp; la model card exige una build igual o posterior a la referenciada (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8`). Ejemplo: `llama-cli -m Qwen3.6-27B-Q6_K.gguf --jinja --reasoning off`.
- Visión: requiere Q6_K o Q8_0 junto con un fichero mmproj pasado a `--mmproj`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-GGUF | 26,9B | Hasta 256K según hardware | Apache 2.0 | GGUF en Hugging Face | Cuantizaciones Q8_0, Q6_K, Q4_K_M con imatrix y proyectores de visión |
| Unsloth Q8_0 / Q6_K / Q4_K_M (mismo base) | 26,9B | Depende del despliegue | Apache 2.0 | GGUF | KL ligeramente distinta; Q8_0 idéntico en métricas, Q4_K_M con KL 0,018637 frente a 0,015047 de Xylolabs |
| llama.cpp Q6_K / Q5_K_M / Q3_K_M (mismo base) | 26,9B | Depende del despliegue | Apache 2.0 | GGUF | Cuantizaciones estándar sin imatrix; KL superior en Q6_K (0,006756) y Q3_K_M (0,085259) |

No se dispone de información sobre otros modelos de 27B comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Solo se declaran los idiomas inglés y coreano; el rendimiento en castellano no está verificado.
- El fichero Q4_K_M no incluye capa MTP, a diferencia de otros ficheros del repositorio.
- La visión solo está disponible con Q6_K y Q8_0; Q4_K_M no admite el proyector mmproj.
- La cuantización Q4_K_M experimentó una corrección el 2 de diciembre de 2026; descargas anteriores a esa fecha tienen peor fidelidad (KL 0,035809 frente a 0,015047).
- Riesgo de alucinación y sesgos: no documentados en la model card de esta distribución; deben evaluarse sobre el modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los avisos del modelo base Qwen/Qwen3.6-27B.
- Requiere una build concreta o posterior de llama.cpp; versiones anteriores pueden no cargar los ficheros correctamente.
- No se han publicado benchmarks de tareas, por lo que la calidad en razonamiento, código o matemáticas no está cuantificada en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Build de llama.cpp referenciada: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/Xylolabs/Qwen3.6-27B-GGUF/blob/main/LICENSE
