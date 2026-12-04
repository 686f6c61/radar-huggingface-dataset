# UnderTides/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es una cuantización en formato GGUF del modelo multimodal Qwen4-35B-A3B, desarrollado por el equipo Qwen y empaquetado por el usuario UnderTides para su uso con llama.cpp. Se trata de un modelo de lenguaje y visión de arquitectura mixta de expertos (MoE) cuyo backbone lingüístico cuenta con 35.000 millones de parámetros totales y 3.000 millones activos por token, a los que se suman 20.000 millones de parámetros de embeddings n-gram y un módulo de predicción multi-token de 2.000 millones. El modelo base combina Gated DeltaNet con Qwen Sparse Attention y ofrece un contexto nativo de 1.048.576 tokens.

El problema que resuelve esta publicación es la distribución del modelo original en BF16 en un formato cuantizado que pueda ejecutarse en entornos con memoria limitada mediante llama.cpp, incluyendo el proyector visual y el modelo borrador para decodificación especulativa. La relevancia actual radica en que permite desplegar un modelo multimodal de contexto extremadamente largo en hardware de consumo o estaciones de trabajo con GPU única, a costa de una degradación medible en tareas de razonamiento.

La ficha se basa exclusivamente en la información de la model card del repositorio y en los metadatos de Hugging Face; los datos no publicados se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con Gated DeltaNet y Qwen Sparse Attention; backbone lingüístico más embeddings n-gram y módulo de predicción multi-token |
| Parámetros totales | 35B en el backbone lingüístico, más 20B de embeddings n-gram y 2B del módulo de predicción multi-token |
| Parámetros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantización | BF16, Q4_K_M, IQ4_XS, IQ3_XXS, IQ2_M (según la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con ficheros `mmproj` BF16 para visión y `mtp` BF16 para decodificación especulativa |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con dos innovaciones arquitectónicas declaradas: Gated DeltaNet y Qwen Sparse Attention, que permiten sostener un contexto nativo de 1.048.576 tokens. El backbone lingüístico tiene 35B de parámetros con 3B activos por token; además incorpora 20B de parámetros de embeddings n-gram y un módulo de predicción multi-token (MTP) de 2B que actúa como modelo borrador para decodificación especulativa. La componente visual se sirve mediante un proyector compartido en BF16.

La cuantización se generó a partir del checkpoint oficial en BF16 con llama.cpp. La matriz de importancia se construyó con 512 conversaciones procedentes de UltraChat, COIG-CQIA, OpenCodeReasoning y ToolACE, formateadas con el tokenizador de Qwen4 y con el modo de razonamiento desactivado. La convolución depthwise de la capa 1 del PLE se mantiene en BF16; en IQ3_XXS e IQ2_M también se conservan en BF16 las dos proyecciones de hiperconexión de salida. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en modo directo, con posibilidad de desactivar el razonamiento (la evaluación se realizó con reasoning desactivado).
- Comprensión de imágenes y texto combinados (pipeline `image-text-to-text`) mediante el proyector visual `mmproj`.
- Generación de código, evaluada con LiveCodeBench en la model card.
- Tool calling y function calling, evaluado con BFCL V4 (simple-Python) y con ToolACE en la matriz de importancia.
- Seguimiento de instrucciones, evaluado con IFBench.
- Decodificación especulativa mediante el módulo MTP, con un test que aceptó 45 de 51 tokens borrador con Q4_K_M.
- Contexto muy largo de hasta 1.048.576 tokens, útil para documentos extensos o conversaciones multi-turno prolongadas.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentación extensa: el contexto nativo de 1.048.576 tokens permite procesar manuales, expedientes o bases de código completas en una sola pasada sin troceado, algo inviable en modelos con ventanas de 8K a 128K.
- Asistentes con visión en local: con el fichero `mmproj` se pueden enviar capturas, diagramas o documentos escaneados a llama.cpp y obtener descripciones o extracciones estructuradas sin depender de servicios en la nube.
- Automatización de soporte técnico: el soporte de tool calling permite conectar el modelo a APIs internas (consulta de estado de pedidos, tickets) y mantener conversaciones multi-turno con historial largo.
- Generación y revisión de código en pipelines: la evaluación en LiveCodeBench y BFCL sugiere uso en tareas de autocompletado, revisión de parches y llamadas a herramientas dentro de CI/CD, siempre con validación humana dada la degradación observada en cuantizaciones bajas.
- Procesamiento de imágenes en flujos documentales: extracción de campos de facturas o formularios escaneados combinando el proyector visual con instrucciones de formato estricto.
- Despliegue en estación de trabajo con GPU única: la variante Q4_K_M alcanza 44,2 tokens/s de decodificación en una NVIDIA GB10, lo que permite prototipado e inferencia interactiva sin clúster.
- Evaluación comparativa de cuantizaciones: los datos de la model card permiten elegir entre Q4_K_M e IQ4_XS según el equilibrio entre velocidad y precisión en tareas de razonamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card, sobre subconjuntos fijos de benchmark, con contexto de 8.192 tokens, razonamiento desactivado y temperatura cero, en una NVIDIA GB10. MMLU-Pro usó prompt de solo letra y límite de 64 tokens de generación; las respuestas que alcanzan el límite cuentan como incorrectas.

| Variante | MMLU-Pro | LiveCodeBench | BFCL V4 simple-Python | IFBench | MMLU-Pro en límite de tokens |
|---|---:|---:|---:|---:|---:|
| BF16 | 32/112 | 22/32 | 30/32 | 5/48 | 66/112 |
| Q4_K_M | 15/112 | 20/32 | 29/32 | 7/48 | 85/112 |
| IQ4_XS | 42/112 | 18/32 | 30/32 | 8/48 | 42/112 |

Rendimiento de inferencia en NVIDIA GB10, una petición simultánea, tiempo hasta el primer token incluyendo la petición en streaming y velocidad de decodificación sobre salidas de al menos 32 tokens:

| Variante | Mediana de tiempo hasta el primer token (s) | Mediana de decodificación (tokens/s) |
|---|---:|---:|
| BF16 | 0,907 | 25,6 |
| Q4_K_M | 0,808 | 44,2 |
| IQ4_XS | 0,781 | 47,5 |

No se han publicado resultados de benchmarks del modelo base frente a modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 35B de parámetros totales, las variantes Q4 e IQ4 requieren del orden de 20 GB o más solo para los pesos, a lo que se suman el proyector visual y el modelo borrador MTP en BF16.
- GPU recomendadas: la model card reporta evaluaciones en NVIDIA GB10; no se especifican otras GPU.
- GPU de consumo: no se confirma qué GPU consumer pueden alojar el modelo; el tamaño de los pesos cuantizados sugiere que las variantes Q4 podrían caber en GPU con 24 GB o más, pero no hay datos publicados que lo verifiquen.
- Opciones de despliegue: llama.cpp con soporte para Qwen4 (evaluado con el commit `74e7f44`), mediante `llama-server`; se indican los parámetros `--mmproj` para visión y `--spec-type draft-mtp` con `--spec-draft-model` y `--spec-draft-n-max 3` para decodificación especulativa. No se mencionan vLLM, TGI u Ollama.
- Latencia y throughput: en NVIDIA GB10, mediana de 0,781 a 0,907 s hasta el primer token y de 44,2 a 47,5 tokens/s de decodificación en las variantes cuantizadas; 25,6 tokens/s en BF16.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de la misma categoría (MoE multimodal de tamaño similar), por lo que no se puede elaborar una tabla comparativa con datos verificables.

## Limitaciones y advertencias

- Degradación significativa en razonamiento tras la cuantización: MMLU-Pro cae de 32/112 en BF16 a 15/112 en Q4_K_M, aunque IQ4_XS obtiene 42/112, lo que indica una alta varianza en esta tarea y obliga a validar la variante elegida antes de producción.
- Muchas respuestas de MMLU-Pro alcanzan el límite de 64 tokens (66/112 en BF16, 85/112 en Q4_K_M), lo que sugiere que el modelo tiende a extenderse y que los resultados de razonamiento están condicionados por el presupuesto de generación.
- IFBench es muy bajo en todas las variantes (5/48 a 8/48), lo que apunta a un seguimiento de instrucciones débil en este conjunto.
- Riesgo de alucinación: no se documenta mitigación específica; el contexto largo no elimina el riesgo en tareas de extracción o resumen.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano ni en otros idiomas.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y citar adecuadamente según la model card original.
- Requiere una build de llama.cpp con soporte específico para Qwen4; versiones anteriores pueden no cargar correctamente los pesos o el módulo MTP.
- Los datos de rendimiento proceden de una única plataforma (NVIDIA GB10) y de una sola petición simultánea; el throughput en producción con concurrencia no está caracterizado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/UnderTides/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Model card oficial del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/849378c8db0d4537b7c6731738147378729d8920/README.md
- Citación del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B#citation
- Commit de llama.cpp usado en la evaluación: https://github.com/ggml-org/llama.cpp/commit/74e7f44650e264c311e777cd894e24f9847dc050
