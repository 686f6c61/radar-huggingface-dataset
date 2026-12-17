# Xylolabs/KV1-1.2B-GGUF

## Resumen

KV1-1.2B-GGUF es la colección de conversiones a formato GGUF del modelo klein-ml/KV1-1.2B, un modelo de lenguaje de 1.170.340.608 parámetros derivado de LiquidAI/LFM2.5-1.2B-Instruct. El modelo base incorpora entrenamiento con conciencia de cuantización del KV-cache (QAT) para operar con una caché de 2 bits. Xylolabs se encarga de la conversión a GGUF y de la cuantización de los archivos no-BF16 mediante su propia matriz de importancia (imatrix).

La relevancia de esta publicación radica en que ofrece hasta ocho niveles de cuantización (desde Q2_K de 0,483 GB hasta Q8_0 de 1,246 GB), con métricas de divergencia KL y acuerdo top-1 frente al GGUF en BF16 medidas sobre WikiText-2, texto de chat y texto reservado. La arquitectura subyacente es LFM2 (familia Liquid Foundation Models de Liquid AI), orientada a generación de texto conversacional y ejecutable con llama.cpp.

El repo ocupa 10,8 GB e incluye todos los archivos cuantizados, la matriz de importancia y los datos de evaluación. La licencia es la LFM Open License v1.0, con restricción de uso comercial para entidades con ingresos anuales superiores a 10 millones de dólares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia Liquid Foundation Models), segun tags y model card |
| Parametros totales | 1.170.340.608 (1,17B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; la model card menciona configuraciones con 32K de contexto en GPU de 24 GB |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (BF16 eliminado el 2026-12-17) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (licensor: Liquid AI, Inc.) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM2.5-1.2B-Instruct, de la familia LFM2 de Liquid AI. La model card no detalla la composición interna de la arquitectura (número de capas, atención, SSM o híbrida), por lo que no se dispone de esos datos. El punto técnico diferencial es que klein-ml/KV1-1.2B fue entrenado con conciencia de cuantización del KV-cache para soportar una caché de 2 bits, lo que reduce la memoria necesaria durante la inferencia con contextos largos.

Xylolabs realizó la conversión a GGUF y cuantizó los archivos no-BF16 con su propia matriz de importancia (imatrix). Es importante señalar que llama.cpp estándar no implementa la caché de 2 bits del checkpoint: ejecuta los pesos con sus propios tipos de caché soportados. Para el runtime que sí implementa la caché del modelo hay que consultar la model card de klein-ml/KV1-1.2B. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional (tag `conversational` y pipeline `text-generation`).
- Ejecución local mediante llama.cpp (requiere una build con soporte LFM2).
- Compatible con endpoints (tag `endpoints_compatible`).
- Cuantización de la caché KV a 2 bits en el checkpoint original (no implementada en llama.cpp estándar).
- No se dispone de información sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, código, visión, audio o modo de pensamiento.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistentes conversacionales locales en equipos de escritorio: con archivos de 0,7-1,25 GB, el modelo puede ejecutarse en GPU de consumo y mantener conversaciones multi-turno en un entorno sin conexión, usando llama.cpp como runtime.
- Prototipado rápido de aplicaciones de texto: la disponibilidad de ocho niveles de cuantización permite ajustar el equilibrio entre tamaño y fidelidad (por ejemplo, Q4_K_M con 90,1% de acuerdo top-1 en WikiText-2) para iterar en portátiles antes de pasar a producción.
- Despliegue en dispositivos con memoria limitada: la variante Q2_K (0,483 GB) permite ejecutar el modelo en entornos con restricciones severas de RAM/VRAM, aceptando la pérdida de fidelidad documentada (65,6% de acuerdo top-1 en WikiText-2).
- Evaluación comparativa de cuantizaciones: los datos de divergencia KL y acuerdo top-1 por archivo permiten seleccionar la cuantización óptima para una carga de trabajo concreta (chat frente a texto general) antes de desplegar.
- Servicio de generación de texto en endpoints compatibles: el tag `endpoints_compatible` facilita integrar el modelo en infraestructuras de inferencia gestionadas que acepten GGUF.
- Investigación sobre compresión de caché KV: el checkpoint base con caché de 2 bits sirve como referencia para estudiar el impacto de la cuantización del KV-cache en modelos de ~1B de parámetros, usando el runtime de klein-ml.
- Generación de texto en pipelines de CI/CD o herramientas de línea de comandos: el comando `llama-cli` documentado permite invocar el modelo desde scripts para tareas de texto acotadas (resúmenes, explicaciones, respuestas cortas de hasta 128 tokens).

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización (divergencia KL media y acuerdo top-1 frente al GGUF en BF16, medidos sobre fragmentos de 512 tokens de WikiText-2, texto de chat y texto reservado):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q2_K | 0,483 GB | 0,489100 | 65,603% | 0,364506 | 73,882% | 0,530517 | 65,275% |
| Xylolabs Q3_K_M | 0,600 GB | 0,121888 | 81,426% | 0,081154 | 87,588% | 0,118618 | 83,118% |
| Xylolabs IQ4_XS | 0,663 GB | 0,047491 | 88,235% | 0,033110 | 91,608% | 0,047569 | 88,451% |
| Xylolabs Q4_K_S | 0,700 GB | 0,035893 | 89,833% | 0,024449 | 92,559% | 0,034045 | 90,686% |
| Xylolabs Q4_K_M | 0,731 GB | 0,032203 | 90,147% | 0,022258 | 93,127% | 0,030316 | 91,176% |
| Xylolabs Q5_K_M | 0,843 GB | 0,009376 | 94,716% | 0,006321 | 96,275% | 0,009376 | 94,853% |
| Xylolabs Q6_K | 0,963 GB | 0,004100 | 96,446% | 0,002398 | 97,892% | 0,003592 | 96,902% |
| Xylolabs Q8_0 | 1,246 GB | 0,000844 | 98,402% | 0,000539 | 99,039% | 0,000835 | 98,333% |

No se han publicado en la información disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para las cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~0,5 GB (Q2_K) y ~1,25 GB (Q8_0) solo para pesos; hay que añadir la memoria de la caché KV, que depende del contexto.
- La model card indica que todos los archivos caben en una GPU de 24 GB con un contexto de 32K.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM para pesos y contexto corto; en equipos de 24 GB o más se recomienda Q8_0 (1,25 GB), el archivo más grande disponible.
- Cabe en GPU de consumo (tarjetas de gama media y alta con 8-24 GB) y también en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (requiere build con soporte LFM2); el comando documentado es `llama-cli -m KV1-1.2B-Q4_K_M.gguf -st -p "..." -n 128`. No se mencionan vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KV1-1.2B-GGUF (este) | 1,17B | Hasta 32K segun la model card | LFM Open License v1.0 | GGUF en Hugging Face | Cuantizaciones Q2_K a Q8_0 con datos de fidelidad |
| klein-ml/KV1-1.2B | 1,17B | No disponible | LFM Open License v1.0 | Checkpoint original | Implementa caché KV de 2 bits |
| LiquidAI/LFM2.5-1.2B-Instruct | ~1,2B | No disponible | LFM Open License v1.0 | Hugging Face | Modelo base del que deriva KV1 |

No se dispone de datos de rendimiento de tareas para comparar con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- llama.cpp estándar no implementa la caché KV de 2 bits del checkpoint; los pesos se ejecutan con los tipos de caché propios de llama.cpp, por lo que se pierde la ventaja de memoria del entrenamiento original.
- La cuantización Q2_K presenta una fidelidad muy reducida (65,6% de acuerdo top-1 en WikiText-2); no es recomendable para tareas sensibles a la precisión.
- Licencia LFM Open License v1.0: el uso comercial requiere que los ingresos anuales de la entidad sean inferiores a 10 millones de dólares.
- No hay información sobre idiomas soportados, sesgos conocidos, riesgo de alucinación ni limitaciones de contexto más allá de la mención a 32K.
- El archivo BF16 se eliminó el 2026-12-17; las métricas de fidelidad se midieron frente a ese BF16, que ya no está en el repo.
- No se dispone de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K), por lo que no se puede evaluar su calidad absoluta frente a otros modelos de ~1B.
- El modelo es de 1,17B de parámetros; su capacidad de razonamiento complejo y conocimiento factual es limitada en comparación con modelos de mayor tamaño.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Datos de precisión por tamaño: ./accuracy-by-size.csv (referenciado en la model card)
- Comparativa completa: ./BENCHMARKS.md (referenciado en la model card)
- Licencia: ./LICENSE y ./NOTICE (referenciados en la model card)
