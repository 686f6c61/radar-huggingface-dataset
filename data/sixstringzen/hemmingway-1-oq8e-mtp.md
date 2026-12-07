# sixstringzen/Hemmingway-1-oQ8e-mtp

## Resumen

Hemmingway-1-oQ8e-mtp es una cuantización de 8 bits del modelo Hemmingway-1, desarrollado originalmente por Altworld y convertido por sixstringzen para su uso con MLX y oMLX en Apple Silicon. El modelo base es un transformer de 27.320.697.856 parámetros orientado a generación de texto y escritura creativa, identificado internamente con la arquitectura `qwen3_5_text` (etiquetada como `qwen3_5` en el artefacto convertido). Esta versión concreta preserva los tensores de predicción multi-token (MTP) del modelo original, lo que permite decodificación especulativa nativa en el runtime oMLX.

La relevancia de esta ficha radica en que documenta una de las pocas alternativas de cuantización de alta precisión (8 bits) para un modelo de casi 27.3B parámetros ejecutable en hardware de Apple Silicon, con un tamaño de salida de 27,10 GiB y una licencia Apache 2.0 que permite uso comercial. El proceso de cuantización se realizó con oMLX 0.7.0.dev2 mediante cuantización afín con cobertura de sensibilidad oQe, grupo de tamaño 64, dtype no cuantizado `bfloat16`, y calibración sobre `oqe_code_multilingual` (128 muestras de 512 tokens, 504 entradas de imatrix).

No se dispone de información sobre la longitud de contexto del modelo base ni sobre su composición de datos de entrenamiento en la información proporcionada. El autor de la cuantización documenta explícitamente que no se ha registrado una prueba de humo de generación para este artefacto y que las comprobaciones realizadas no establecen paridad de calidad con el modelo BF16 de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, identificada como `qwen3_5_text` en el modelo base y `qwen3_5` en el artefacto convertido; incluye tensores MTP |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8e (8 bits, cuantización afín con cobertura de sensibilidad oQe, grupo 64, dtype no cuantizado `bfloat16`) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (6 shards, 1.876 tensores indexados, 29 tensores MTP); no es GGUF |

## Arquitectura y entrenamiento

El modelo base Hemmingway-1 es un transformer de 27.320.697.856 parámetros cuya arquitectura el autor identifica como `qwen3_5_text`, lo que sugiere una variante de la familia Qwen 3.5 adaptada para generación de texto. La innovación técnica destacable de esta versión es la preservación de 29 tensores de predicción multi-token (MTP), que habilitan decodificación especulativa en el runtime oMLX y pueden mejorar el throughput en Apple Silicon. El artefacto contiene 1.876 tensores indexados distribuidos en seis shards de safetensors, sin shards faltantes según la verificación estructural del 20 de septiembre de 2026.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF, DPO u otras técnicas de alineación. La cuantización se realizó con oMLX 0.7.0.dev2 sobre la revisión `4d711aac0f0043075ae334d2a3de3db3e10135c9` del modelo fuente, con calibración sobre el dataset `oqe_code_multilingual` (128 muestras de 512 tokens) y 504 entradas de imatrix reutilizadas de la pasada de sensibilidad del modelo fuente. En este nivel de 8 bits, la precisión base y la máxima cuantizada coinciden, por lo que la pasada de sensibilidad no promueve tensores por encima de la precisión base; `language_model.lm_head` utiliza el fallback de 8 bits.

## Capacidades

- Generación de texto en inglés, con orientación declarada a escritura creativa (`creative-writing`).
- Generación conversacional multi-turno (`conversational`).
- Decodificación especulativa mediante tensores MTP preservados (29 tensores), soportada por el runtime oMLX.
- Modo de razonamiento controlable: la model card indica establecer `enable_thinking` a `false` para obtener prosa directa sin planificación visible (etiquetas think).
- Compatibilidad con el ecosistema MLX y oMLX en Apple Silicon.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.
- No se documentan capacidades multilingües más allá del inglés.

## Casos de uso

- Escritura creativa asistida en local: el modelo está etiquetado explícitamente para `creative-writing`, por lo que puede emplearse para generar narrativa, diálogos y borradores literarios en un flujo de trabajo sobre Apple Silicon, con la ventaja de privacidad de ejecución local y sin dependencia de API externa.
- Generación de prosa directa sin planificación visible: configurando `enable_thinking` a `false`, el modelo produce texto directo, adecuado para pipelines de generación de contenido donde no se desea que el modelo emita trazas de razonamiento intermedias.
- Prototipado de aplicaciones conversacionales en Mac: gracias a la integración con oMLX y al formato MLX safetensors, se puede cargar como LLM en el navegador de modelos de oMLX para desarrollar y probar asistentes conversacionales en inglés sobre hardware Apple.
- Investigación en cuantización: el repositorio incluye `oq_imatrix_report.json` con la pasada de sensibilidad, ajustes de calibración, cobertura de tensores y fallbacks, lo que lo convierte en un artefacto útil para estudiar el impacto de la cuantización de 8 bits en modelos de ~27B parámetros.
- Evaluación comparativa de precisión de cuantización: al formar parte de una colección con builds de 2, 3, 3.5, 4, 6 y 8 bits del mismo modelo fuente, permite comparar calidad frente al BF16 de referencia en un mismo conjunto de prompts y jueces.
- Decodificación especulativa en local: los 29 tensores MTP preservados permiten aprovechar la decodificación multi-token en oMLX, útil para reducir la latencia en generación de texto largo sobre Apple Silicon.
- Despliegue de un modelo de 27.3B parámetros en estaciones de trabajo Mac: con 27,10 GiB de pesos en 8 bits, es viable en equipos con memoria unificada suficiente, sin necesidad de GPUs dedicadas.

## Benchmarks y rendimiento

La model card incluye una evaluación de calidad de la cuantización (v1, análisis corregido revisión 2) que compara cada build con la referencia BF16 local sobre 15 prompts, con tres carriles de jueces y ambos órdenes de respuesta, produciendo 90 valoraciones por cuantización. Los jueces puntuaron adherencia a instrucciones, ajuste a la tarea, claridad y control, y criterio de escritura en escala 0-4. Los resultados publicados parcialmente en la información disponible son:

| Condicion | Victorias | Derrotas | Empates | Valoraciones | % victorias | % derrotas | % empates |
|---|---:|---:|---:|---:|---:|---:|---:|
| oQ2e | 31 | 58 | 1 | 90 | 34,4 | 64,4 | 1,1 |
| oQ3.5e | 44 | 42 | 4 | 90 | 48,9 | 46,7 | 4,4 |
| oQ3e | 54 | 35 | 1 | 90 | no disponible (truncado) | no disponible (truncado) | no disponible (truncado) |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para este modelo ni para su base. El autor advierte que las valoraciones describen una única salida congelada por condición y prompt, que múltiples jueces y órdenes intercambiados no generan muestras de generación independientes, y que no se reportan intervalos de confianza ni significación estadística.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 27,10 GiB de pesos en 8 bits (29.100.362.375 bytes), más overhead de activaciones y KV cache; se recomienda al menos 32 GiB de memoria unificada en Apple Silicon.
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente; el artefacto está diseñado para MLX y oMLX, no para CUDA.
- Cabe en consumer GPU: no aplica en el sentido habitual; está pensado para Mac con memoria unificada. No se documenta compatibilidad con GPUs NVIDIA consumer.
- Opciones de despliegue: oMLX 0.7.0.dev2 (runtime de referencia), cargándolo como LLM desde el navegador de modelos de oMLX. No se ha verificado compatibilidad con otros runtimes MLX ni con versiones anteriores de oMLX. No es compatible con llama.cpp, Ollama ni TGI al no ser GGUF.
- Latencia y throughput: no disponibles. La preservación de tensores MTP sugiere soporte de decodificación especulativa, pero no se publican cifras de rendimiento.
- Alternativas de menor huella en la misma colección: oQ2e (10,14 GiB), oQ3e (12,22 GiB), oQ3.5e (13,19 GiB), oQ4e (15,21 GiB) y oQ6e (21,39 GiB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Hemmingway-1-oQ8e-mtp (este) | 27,32B | no disponible | 8 bits oQ8e | Apache 2.0 | MLX safetensors | Hugging Face, 61 descargas |
| Hemmingway-1-oQ4e-mtp | 27,32B (mismo origen) | no disponible | 4 bits oQ4e (15,21 GiB) | Apache 2.0 | MLX safetensors | Hugging Face |
| Hemmingway-1-oQ6e-mtp | 27,32B (mismo origen) | no disponible | 6 bits oQ6e (21,39 GiB) | Apache 2.0 | MLX safetensors | Hugging Face |
| Altworld/Hemmingway-1 (BF16) | 27,32B | no disponible | BF16 | Apache 2.0 | safetensors | Hugging Face |

No se dispone de información sobre modelos de otras familias comparables en parámetros, contexto o rendimiento en la documentación proporcionada. La comparación más directa es con los demás builds de la colección de cuantizaciones del mismo modelo fuente, que comparten revisión, grupo, dtype no cuantizado, calibración y política de preservación de MTP.

## Limitaciones y advertencias

- No se ha registrado una prueba de humo de generación para esta cuantización; las comprobaciones estructurales no establecen paridad de calidad con el modelo BF16 de origen.
- La evaluación de calidad publicada es limitada: 15 prompts, una salida congelada por condición, sin intervalos de confianza ni significación estadística, y con una corrección posterior por errores en la decodificación A/B y el emparejamiento de prompts.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos generativos de ~27B parámetros.
- Sesgos conocidos: no documentados en la información proporcionada.
- Limitaciones de idioma: el modelo declara únicamente inglés (`en`); no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Limitaciones de contexto: la longitud de contexto no está disponible, lo que impide planificar casos de uso con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribuirse tanto a Altworld (modelo fuente) como a sixstringzen (conversión).
- Compatibilidad restringida: solo verificada con oMLX 0.7.0.dev2; no se ha comprobado con otros runtimes MLX ni versiones anteriores. No es un archivo GGUF, por lo que no funciona en llama.cpp, Ollama ni TGI.
- El identificador de modelo registrado y los valores por defecto del runtime pueden variar según la instalación local de oMLX.
- El fallback conocido en `language_model.lm_head` (8 bits) está documentado y la cobertura estricta de imatrix se desactivó para ese tensor.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/sixstringzen/Hemmingway-1-oQ8e-mtp
- Modelo base: https://huggingface.co/Altworld/Hemmingway-1
- Colección de cuantizaciones oMLX oQe: https://huggingface.co/collections/sixstringzen/hemmingway-1-omlx-oqe-quantizations-apple-silicon-evidence-6ab06103552bc3c7e9ad8afa
- Build oQ2e: https://huggingface.co/sixstringzen/Hemmingway-1-oQ2e-mtp
- Build oQ3e: https://huggingface.co/sixstringzen/Hemmingway-1-oQ3e-mtp
- Build oQ3.5e: https://huggingface.co/sixstringzen/Hemmingway-1-oQ3.5e-mtp
- Build oQ4e: https://huggingface.co/sixstringzen/Hemmingway-1-oQ4e-mtp
- Build oQ6e: https://huggingface.co/sixstringzen/Hemmingway-1-oQ6e-mtp
- Informe de imatrix: https://huggingface.co/sixstringzen/Hemmingway-1-oQ8e-mtp/blob/main/oq_imatrix_report.json
- Dataset de benchmark de cuantización: https://huggingface.co/datasets/sixstringzen/hemmingway-1-omlx-quantization-benchmark-v1
- Registro de corrección del benchmark: https://huggingface.co/datasets/sixstringzen/hemmingway-1-omlx-quantization-benchmark-v1/blob/main/CORRECTION.md
- Repositorio de oMLX: https://github.com/jundot/omlx
