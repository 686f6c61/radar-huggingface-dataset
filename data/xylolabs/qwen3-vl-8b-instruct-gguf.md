# Xylolabs/Qwen3-VL-8B-Instruct-GGUF

## Resumen

Xylolabs/Qwen3-VL-8B-Instruct-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo Qwen/Qwen3-VL-8B-Instruct, calibradas con imatrix y orientadas a su ejecución con llama.cpp. El modelo base es un modelo multimodal de 8.190.735.360 parámetros desarrollado por Qwen (Alibaba), y esta variante la publica el usuario Xylolabs con el objetivo de ofrecer versiones comprimidas que cubren desde Q2_K hasta Q8_0, además de varias cuantizaciones propias con tipos de tensor ajustados por límite de bits.

La relevancia de esta ficha radica en que permite ejecutar un modelo de visión y lenguaje de 8B parámetros en hardware de consumo, con opciones que van desde 2,1 GB (IQ1_S) hasta 8,71 GB (Q8_0), y con archivos mmproj separados para el procesamiento de imagen. El repositorio incluye evaluaciones de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que facilita elegir el nivel de cuantización según la restricción de memoria y la pérdida de precisión aceptable.

Al estar bajo licencia Apache 2.0 y ser compatible con llama.cpp, el modelo se puede desplegar en estaciones de trabajo con GPU consumer, servidores y equipos Apple Silicon sin depender de infraestructura propietaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje); detalles de capas y atención no disponibles en la información proporcionada |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K (según la tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ3_S, IQ1_M, IQ4_NL, IQ3_M, IQ3_XXS, IQ2_M, IQ2_S, IQ1_S, IQ2_XS, IQ2_XXS |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivos mmproj separados para multimodal |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un transformer multimodal de 8.190.735.360 parámetros que combina un codificador visual con un modelo de lenguaje para tareas de texto e imagen. La información proporcionada no detalla el número de capas, la dimensión de los estados ocultos, el mecanismo de atención ni la composición del dataset de entrenamiento del modelo base.

Esta variante concreta no es un modelo entrenado desde cero, sino una cuantización post-entrenamiento del modelo base (relación `quantized` respecto a Qwen/Qwen3-VL-8B-Instruct, revisión `0c351dd0`). Las cuantizaciones se han calibrado con imatrix, una técnica que ajusta los factores de cuantización usando estadísticas de activaciones sobre un corpus de calibración, lo que reduce la pérdida de precisión respecto a cuantizaciones sin calibrar. Además de la escalera estándar de llama.cpp (Q2_K a Q8_0), Xylolabs publica cuantizaciones propias con tipos de tensor ajustados por límite de bits (por ejemplo, IQ4_NL con tipos Q5_K a Q4_K, o IQ3_M con tipos Q4_K a IQ4_XS) para afinar el compromiso entre tamaño y calidad. La model card no indica si el modelo base se entrenó con RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato instruct.
- Procesamiento multimodal de imagen y texto mediante los archivos mmproj (BF16 de 1,163 GB o Q8_0 de 0,752 GB), ejecutables con `llama-mtmd-cli`.
- Razonamiento y respuesta a instrucciones propias de un modelo Instruct.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecución en llama.cpp con `llama-cli -hf Xylolabs/Qwen3-VL-8B-Instruct-GGUF:Q4_K_M`.
- No se dispone de información sobre soporte de tool calling, agentes, modo de razonamiento explícito, audio u otras capacidades especiales en la información proporcionada.

## Casos de uso

- Asistente multimodal en estación de trabajo local: con la cuantización Q4_K_M (5,03 GB) y el mmproj Q8_0 (0,752 GB) se puede atender consultas sobre imágenes y texto en una GPU de 24 GB, manteniendo 32K de contexto según la tabla de hardware.
- Análisis de documentos con imágenes en entornos con restricciones de memoria: la variante IQ2_M (3,052 GB) o IQ3_S (3,790 GB) permite desplegar el modelo en equipos con 8-12 GB de VRAM, a costa de una mayor divergencia KL (los archivos por debajo de 4,5 bits por peso están marcados para uso con memoria limitada).
- Prototipado de aplicaciones de visión por computador sin servicios en la nube: al ser GGUF y Apache 2.0, se puede integrar en pipelines locales con llama.cpp y evitar el envío de imágenes a APIs externas.
- Evaluación comparativa de cuantizaciones: los datos de KL y top-1 frente a BF16 permiten seleccionar el nivel de compresión adecuado para una aplicación concreta antes de desplegar en producción.
- Despliegue en Apple Silicon: la tabla de hardware indica que un Mac Studio M5 Max con 128 GB puede ejecutar Q8_0 con 32K de contexto, lo que facilita entornos de desarrollo sin GPU dedicada.
- Servicio de generación de texto con endpoints compatibles: el tag `endpoints_compatible` sugiere integración con infraestructuras de inferencia que consumen modelos GGUF.
- Generación de descripciones y respuestas sobre capturas o diagramas en herramientas internas: el modelo base es Instruct y multimodal, y la variante Q5_K_M (5,85 GB) mantiene un 95,22 % de acuerdo top-1 en WikiText-2, un compromiso razonable para uso interactivo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas de fidelidad de la cuantización frente a la referencia BF16 en WikiText-2 y en prosa reservada (held-out):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,28 GB | 0,209577 | 80,50 % | 0,212153 | 81,34 % |
| Q3_K_M | 4,12 GB | 0,060863 | 89,05 % | 0,059914 | 89,25 % |
| IQ4_XS | 4,56 GB | 0,023000 | 93,26 % | 0,021234 | 93,88 % |
| Q4_K_S | 4,80 GB | 0,022811 | 93,43 % | 0,019342 | 94,08 % |
| Q4_K_M | 5,03 GB | 0,020018 | 93,75 % | 0,016494 | 94,30 % |
| Q5_K_M | 5,85 GB | 0,009959 | 95,22 % | 0,006901 | 96,22 % |
| Q6_K | 6,73 GB | 0,005222 | 96,25 % | 0,003209 | 97,43 % |
| Q8_0 | 8,71 GB | 0,002069 | 97,79 % | 0,001020 | 98,47 % |

No se han publicado resultados de benchmarks de tareas (razonamiento, código, visión) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,1 GB (IQ1_S) y 8,71 GB (Q8_0) solo para los pesos; hay que sumar el archivo mmproj (0,752 GB en Q8_0 o 1,163 GB en BF16) si se usa entrada multimodal, más la memoria para el contexto (32K según la tabla del autor).
- GPU recomendadas según la model card: RTX 4090 / 3090 (24 GB) con Q8_0 y 32K de contexto; RTX 5090 (32 GB); RTX 6000 Ada (48 GB); H100 (80 GB); RTX PRO 6000 (96 GB); Mac Studio M5 Max (128 GB).
- Cabe en GPU consumer: sí, con cuantizaciones Q4_K_M (5,03 GB) o inferiores en tarjetas de 8-12 GB; Q8_0 requiere alrededor de 24 GB para 32K de contexto según la tabla del autor.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Xylolabs/Qwen3-VL-8B-Instruct-GGUF:Q4_K_M`), `llama-mtmd-cli` con `--mmproj` para multimodal. No se mencionan otras opciones (vLLM, Ollama, TGI) en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-GGUF | 8.190.735.360 | 32K | GGUF (18 cuantizaciones) | Apache 2.0 | Cuantizaciones calibradas con imatrix y métricas KL frente a BF16 |
| Qwen/Qwen3-VL-8B-Instruct | 8.190.735.360 | No disponible | Pesos originales del modelo base | Apache 2.0 | Modelo base sin cuantizar; referencia para las métricas de fidelidad |
| Otras cuantizaciones GGUF del mismo modelo base | 8.190.735.360 | 32K | GGUF | Apache 2.0 | No se dispone de datos concretos de otros repositorios en la información proporcionada |

No se dispone de información sobre modelos comparables de otros autores o familias en la información proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bits por peso (marcadas con asterisco en la model card) están pensadas para uso con memoria limitada y presentan una pérdida de fidelidad notable: Q2_K baja al 80,50 % de acuerdo top-1 en WikiText-2 frente al 97,79 % de Q8_0.
- Varias cuantizaciones propias de Xylolabs (IQ3_S, IQ1_M, IQ4_NL, IQ3_M, IQ3_XXS, IQ2_M, IQ2_S, IQ1_S, IQ2_XS, IQ2_XXS) aparecen marcadas como "pending" en la model card, por lo que su disponibilidad y evaluación pueden no estar completas.
- No se dispone de información sobre sesgos, tasas de alucinación ni comportamiento multilingüe del modelo base en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3-VL-8B-Instruct, ya que esta variante es una cuantización derivada.
- La evaluación de calidad se limita a divergencia KL y acuerdo top-1 en texto (WikiText-2 y prosa reservada); no hay métricas de rendimiento en tareas de visión, razonamiento o código, por lo que el impacto de la cuantización en esas capacidades no está cuantificado.
- El repositorio ocupa 76,3 GB en total, aunque cada archivo individual es mucho menor; hay que descargar solo la cuantización y el mmproj necesarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
