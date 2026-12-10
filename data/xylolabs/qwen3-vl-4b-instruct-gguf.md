# Xylolabs/Qwen3-VL-4B-Instruct-GGUF

## Resumen

Qwen3-VL-4B-Instruct-GGUF es una colección de cuantizaciones en formato GGUF del modelo multimodal Qwen/Qwen3-VL-4B-Instruct, publicada por Xylolabs para su uso con llama.cpp. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer de 4.022.468.096 parámetros (aproximadamente 4B) que combina procesamiento de texto e imagen bajo una licencia Apache 2.0. Esta publicación no entrena un modelo nuevo: su valor está en ofrecer una escalera de cuantizaciones calibradas con imatrix, desde Q2_K hasta Q8_0, más variantes propias IQ1 a IQ4 para entornos con memoria muy limitada, y proyecciones multimodales (mmproj) separadas en BF16 y Q8_0.

El interés práctico de esta ficha es doble. Por un lado, permite ejecutar un modelo visión-lenguaje de 4B en hardware de consumo, incluyendo GPUs de 24 GB con contexto de 32K según las tablas del autor. Por otro, el autor publica métricas de fidelidad (divergencia KL y acuerdo top-1 frente a la referencia BF16), lo que facilita elegir el nivel de cuantización adecuado con datos objetivos en lugar de estimaciones.

La relevancia actual radica en la combinación de tamaño contenido, capacidades multimodales y licencia permisiva, que lo sitúan como candidato para despliegues locales de OCR, análisis de documentos o asistentes con entrada de imagen, sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), modelo base Qwen3-VL-4B-Instruct; detalles internos no disponibles en la información proporcionada |
| Parametros totales | 4.022.468.096 (dato safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K según la tabla de hardware del autor; contexto nativo del modelo base no disponible en la información proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, más variantes propias IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_S, IQ1_M; proyección multimodal mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base original en safetensors |

## Arquitectura y entrenamiento

Esta publicación es una cuantización del modelo Qwen/Qwen3-VL-4B-Instruct (commit `ebb281ec`), no un entrenamiento nuevo. El modelo base es un transformer multimodal de aproximadamente 4B parámetros que procesa texto e imágenes; la información proporcionada no detalla la composición interna de la torre de visión, el número de capas ni la política de entrenamiento (tokens, dataset, RLHF/DPO) del modelo original.

La innovación técnica de esta ficha está en el proceso de cuantización: el autor aplica calibración con imatrix y evalúa cada nivel de cuantización frente a una referencia BF16 en GGUF, midiendo divergencia KL media y acuerdo top-1 sobre WikiText-2 y prosa reservada. Las variantes propias por debajo de 4,5 bits por peso (IQ3_M, IQ3_S, IQ3_XXS, IQ2_*, IQ1_*) se marcan como "pending" y orientadas a entornos con memoria limitada. La proyección multimodal se distribuye como archivo separado (mmproj) para su uso con `llama-mtmd-cli`.

## Capacidades

- Generación de texto conversacional (pipeline declarado: text-generation).
- Procesamiento de imágenes: el modelo base es visión-lenguaje y esta publicación incluye archivos mmproj para entrada multimodal con llama.cpp.
- Razonamiento y respuesta a instrucciones: el modelo base es la variante Instruct.
- Capacidades de código, matemáticas y tool calling: no disponibles en la información proporcionada para esta publicación; deben consultarse en la model card del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- OCR y extracción de datos de documentos: usando los archivos mmproj con `llama-mtmd-cli`, el modelo puede recibir imágenes de facturas o formularios y devolver texto estructurado, ejecutándose en local con cuantizaciones Q4_K_M o superiores.
- Análisis de capturas de pantalla en herramientas de soporte: un asistente local puede interpretar la imagen que envía el usuario y responder en la misma conversación, con contexto de 32K para hilos largos.
- Asistente de escritorio offline: la cuantización Q4_K_M (2,50 GB) cabe en GPUs de consumo y permite un chatbot con entrada de imagen sin conexión a internet, útil en entornos con requisitos de privacidad.
- Descripción y etiquetado de imágenes a escala: procesamiento por lotes de un catálogo de imágenes con Q8_0 en una RTX 4090 o H100, generando descripciones o metadatos.
- Prototipado de agentes multimodales: integración en pipelines de llama.cpp con tool calling del modelo base para flujos de varios pasos que combinan lectura de imágenes y acciones.
- Evaluación de cuantizaciones en investigación: las métricas KL y top-1 publicadas permiten estudiar el impacto de la cuantización en modelos multimodales pequeños y comparar con otras técnicas.

## Benchmarks y rendimiento

El autor no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Sí publica métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,67 GB | 0,336552 | 76,05% | 0,353277 | 75,66% |
| Q3_K_M | 2,08 GB | 0,109679 | 86,50% | 0,107540 | 86,75% |
| IQ4_XS | 2,27 GB | 0,040277 | 91,82% | 0,036905 | 91,78% |
| Q4_K_S | 2,38 GB | 0,037197 | 91,94% | 0,037601 | 91,64% |
| Q4_K_M | 2,50 GB | 0,034793 | 92,48% | 0,031710 | 92,32% |
| Q5_K_M | 2,89 GB | 0,014166 | 95,50% | 0,012058 | 95,50% |
| Q6_K | 3,31 GB | 0,005376 | 96,76% | 0,005425 | 96,53% |
| Q8_0 | 4,28 GB | 0,001742 | 98,22% | 0,001975 | 98,19% |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 1,1 GB (IQ1_S, 1,055 GB) hasta 4,28 GB (Q8_0) solo para los pesos; hay que sumar la caché KV para el contexto elegido y, en multimodal, el archivo mmproj (0,839 GB en BF16 o 0,454 GB en Q8_0).
- GPU recomendadas según el autor: RTX 4090/3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: sí; Q4_K_M (2,50 GB) o Q5_K_M (2,89 GB) son adecuados para GPUs de 8-12 GB con contexto moderado, y las variantes IQ2/IQ3 para equipos con 4-6 GB.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Xylolabs/Qwen3-VL-4B-Instruct-GGUF:Q4_K_M`), `llama-mtmd-cli` para multimodal con `--mmproj`, y por extensión cualquier frontend compatible con GGUF (Ollama, LM Studio); vLLM y TGI no se mencionan para esta publicación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---:|---|---|---|
| Qwen3-VL-4B-Instruct (base) | ~4B | no disponible | Sí | Apache 2.0 | safetensors |
| Esta publicacion (GGUF) | ~4B | 32K (según tabla del autor) | Sí (con mmproj) | Apache 2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento de modelos alternativos de la misma categoría para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bits por peso (IQ3_M, IQ3_S, IQ3_XXS, IQ2_*, IQ1_*) están marcadas como "pending" por el autor y degradan notablemente la fidelidad: Q2_K baja al 76% de acuerdo top-1 frente al 98% de Q8_0.
- Las variantes IQ propias no incluyen métricas de fidelidad publicadas; solo se documentan las de la escalera estándar Q2_K-Q8_0.
- El modelo base es de 4B parámetros: cabe esperar menor capacidad de razonamiento complejo y mayor tasa de alucinación que modelos mayores; no hay datos específicos publicados en esta ficha.
- Sesgos conocidos: no disponibles en la información proporcionada; deben consultarse en la model card de Qwen3-VL-4B-Instruct.
- Idiomas soportados: no disponibles; conviene validar el rendimiento en castellano antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base por si hubiera condiciones adicionales.
- El contexto de 32K citado corresponde a la tabla de hardware del autor; verificar el contexto nativo real del modelo base antes de planificar despliegues con ventanas largas.
- El uso multimodal requiere descargar y pasar el archivo mmproj; sin él, el modelo funciona solo con texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
