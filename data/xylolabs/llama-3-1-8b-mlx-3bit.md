# Xylolabs/Llama-3.1-8B-MLX-3bit

## Resumen

Llama-3.1-8B-MLX-3bit es una versión cuantizada a 3 bits del modelo meta-llama/Llama-3.1-8B, publicada por Xylolabs y empaquetada en formato MLX para su ejecución en hardware Apple Silicon. El modelo base es un transformer autorregresivo de 8.000 millones de parámetros desarrollado por Meta, con una ventana de contexto de 128.000 tokens y entrenado sobre más de 15 billones de tokens. Esta variante concreta reduce el peso de los pesos a aproximadamente 4,2 GB, lo que la hace apta para equipos con memoria unificada limitada.

La relevancia de esta ficha radica en que ofrece un compromiso explícito entre tamaño en disco y fidelidad respecto al modelo BF16 de referencia. El autor publica métricas de divergencia KL y acuerdo top-1 frente al original, lo que permite cuantificar la pérdida de calidad introducida por la cuantización a 3 bits, algo poco habitual en releases cuantizados de la comunidad.

Se trata de un artefacto de inferencia, no de un modelo entrenado desde cero: no incorpora fine-tuning adicional ni cambios en el dataset. Su utilidad principal es desplegar Llama 3.1 8B en Macs con 8-16 GB de memoria unificada, asumiendo una degradación medible pero controlada de la calidad respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con Grouped-Query Attention (GQA), basado en Llama 3.1 |
| Parametros totales | 8B (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128k tokens (modelo base) |
| Tipos de cuantizacion | 3 bits (MLX); el autor publica tambien variantes de 4, 6 y 8 bits |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y thai (modelo base) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.1 8B, un transformer autorregresivo con atención de consultas agrupadas (GQA) que Meta entrenó sobre una mezcla de datos públicos en línea con más de 15 billones de tokens y un corte de conocimiento en diciembre de 2023. La versión instruct fue alineada mediante SFT y RLHF. Esta release de Xylolabs no reentrena ni ajusta el modelo: parte del checkpoint `d04e592bb4f6` de meta-llama/Llama-3.1-8B y aplica cuantización de pesos a 3 bits en el formato nativo de MLX.

La innovación técnica relevante aquí es la propia cuantización y su evaluación: el autor reporta divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2, un conjunto de chat y un conjunto held-out, además de una comprobación cualitativa de respuestas (6/7 correctas). No se documentan detalles del algoritmo de cuantización (por ejemplo, granularidad de grupo o calibración) más allá de la referencia al repositorio tensix-bfp-gptq del autor.

## Capacidades

- Generación de texto y conversación multi-turno en ocho idiomas, incluido el español.
- Razonamiento, matemáticas y generación de código, heredados del modelo base.
- Soporte de ventana de contexto larga de hasta 128k tokens (sujeto a memoria disponible en inferencia).
- Capacidad de seguir instrucciones y mantener rol de asistente (versión instruct del modelo base).
- No incluye visión, audio ni otras modalidades: es un modelo solo de texto.
- El soporte de tool calling y de agentes depende del prompt y del harness de inferencia; no se documenta de forma específica en esta release.

## Casos de uso

- Asistente local en Mac: desplegar un chatbot privado en un MacBook con 16 GB de memoria unificada usando `mlx_lm.generate`, sin enviar datos a la nube.
- Prototipado rápido en Apple Silicon: validar prompts y flujos de conversación antes de pasar a una variante de 4 u 8 bits o a un servidor con GPU.
- Procesamiento de documentos largos: aprovechar la ventana de 128k tokens para resumir o extraer información de contratos e informes, asumiendo que la memoria limita la longitud efectiva.
- Generación de código en local para tareas de autocompletado o explicación, con la advertencia de que la cuantización a 3 bits degrada más las tareas sensibles a la precisión.
- Traducción y redacción multilingüe en entornos sin conexión, apoyándose en los ocho idiomas del modelo base.
- Experimentación académica con cuantización: usar las métricas KL y top-1 publicadas como referencia para estudiar el impacto de la cuantización agresiva en modelos de 8B.
- Filtrado y clasificación de texto por lotes en local, donde el throughput importa más que la fidelidad exacta.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente a la referencia BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de tareas en la información disponible.

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit | 4,16 GB | 0,129544 | 85,14% | 0,075244 | 88,33% | 0,102968 | 83,92% | 6/7 |
| MLX 4-bit | 4,64 GB | 0,038611 | 90,68% | 0,024559 | 92,86% | 0,027745 | 90,04% | no disponible |
| MLX 6-bit | 6,90 GB | 0,002927 | 97,12% | 0,001657 | 97,94% | 0,002140 | 97,20% | 6/7 |
| MLX 8-bit | 8,54 GB | 0,000621 | 98,10% | 0,000415 | 98,69% | 0,000571 | 98,10% | no disponible |

## Requisitos de hardware

- Memoria: el repo ocupa 4,2 GB, por lo que la inferencia requiere al menos unos 5-6 GB de memoria unificada contando overhead de runtime y caché KV.
- Hardware recomendado: equipos Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada de 8 GB o más; 16 GB es el mínimo cómodo para contexto largo.
- No está pensado para GPU NVIDIA: el formato MLX es específico de Apple. Para CUDA habría que recurrir a otras cuantizaciones (GGUF, AWQ, GPTQ).
- Despliegue: `mlx_lm.generate` o `mlx_lm.server` de la librería MLX; no aplica vLLM, TGI ni llama.cpp para estos pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-MLX-3bit | 8B | 128k | MLX safetensors | Llama 3.1 Community | 4,16 GB, top-1 85,14% |
| Xylolabs Llama-3.1-8B-MLX-4bit | 8B | 128k | MLX safetensors | Llama 3.1 Community | 4,64 GB, top-1 90,68% |
| Xylolabs Llama-3.1-8B-MLX-8bit | 8B | 128k | MLX safetensors | Llama 3.1 Community | 8,54 GB, top-1 98,10% |
| meta-llama/Llama-3.1-8B (BF16) | 8B | 128k | safetensors | Llama 3.1 Community | Referencia de calidad |

La comparación más directa es con las otras cuantizaciones del mismo autor: la variante de 4 bits ocupa solo 0,48 GB más y mejora el top-1 en más de 5 puntos, por lo que la de 3 bits solo tiene sentido cuando la memoria es un límite estricto.

## Limitaciones y advertencias

- Degradación de calidad medible: la divergencia KL en WikiText-2 (0,1295) es dos órdenes de magnitud superior a la de 8 bits (0,0006), y el acuerdo top-1 cae al 85,14%.
- Mayor riesgo de alucinación y de errores en tareas de precisión (matemáticas, código) que la versión BF16 o la de 4 bits.
- La cuantización a 3 bits puede afectar de forma desigual a idiomas distintos del inglés; no se publican métricas por idioma.
- Solo funciona en el ecosistema MLX (Apple Silicon); no es portable a CUDA sin reconversión.
- Licencia Llama 3.1 Community: uso comercial permitido con condiciones (atribución "Built with Llama", política de uso aceptable y umbral de 700 millones de usuarios mensuales para licencia adicional).
- Repo con muy poca tracción (98 descargas, 0 likes) y creado recientemente; no hay validación independiente de las métricas reportadas.
- El recuento de parámetros no está verificado en la información disponible; el tamaño de 8B procede del modelo base.
- No se documenta el algoritmo exacto de cuantización ni el proceso de calibración en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-3bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Variante 4 bits: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Repositorio de cuantización del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Repositorio de recetas Llama: https://github.com/meta-llama/llama-recipes
- Paper referenciado (arXiv:2204.05149): no disponible enlace directo en la información proporcionada
