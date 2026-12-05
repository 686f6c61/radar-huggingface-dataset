# positron-ai/Qwen_Qwen3.5-0.8B-ingest-best-gptq

## Resumen

Esta ficha describe `positron-ai/Qwen_Qwen3.5-0.8B-ingest-best-gptq`, una compilación cuantizada por Positron AI del modelo base `Qwen/Qwen3.5-0.8B` de Alibaba Qwen. No se trata de un modelo entrenado desde cero, sino de un artefacto de inferencia que aplica cuantización GPTQ de 4 bits sobre los pesos originales, con el objetivo de reducir el espacio en disco y la memoria de vídeo necesaria para ejecutar el modelo en GPUs de gama baja.

El modelo base pertenece a la familia Qwen3.5, de arquitectura transformer y orientada a generación de texto conversacional. Con 873.438.784 parámetros totales (aproximadamente 0,87 mil millones), se sitúa en el segmento de modelos compactos, pensado para despliegues con recursos limitados, prototipado rápido y tareas de procesamiento de lenguaje natural donde la latencia y el coste importan más que el rendimiento máximo en benchmarks.

La relevancia de este artefacto es práctica: ofrece un formato listo para cargar con Transformers y compatible con endpoints, lo que facilita su integración en pipelines existentes. El repositorio ocupa 2,2 GB y emplea cuantización de solo pesos (activaciones sin cuantizar), con grupo de 64, simétrica y sin `desc_act`. La licencia Apache 2.0 del modelo base se mantiene, lo que permite uso comercial con las condiciones habituales de atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), segun modelo base |
| Parametros totales | 873.438.784 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4 bits (solo pesos; activaciones sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (GPTQ), compatible con transformers |
| Grupo de cuantizacion | 64 |
| Cuantizacion simetrica | true |
| desc_act | false |
| Damp percent | 0,05 |
| Muestras de calibracion | 491 (secuencia de 2048 tokens) |
| Toolchain | GPTQModel 7.6.0, transformers 5.12.1, torch 2.10.0, CUDA 12.8 |
| Tamano del repo | 2,2 GB |
| Pipeline | text-generation / image-text-to-text (tag) |

## Arquitectura y entrenamiento

El artefacto no incluye entrenamiento propio: hereda la arquitectura y los pesos del modelo base `Qwen/Qwen3.5-0.8B`. La model card del build cuantizado no detalla la arquitectura interna del base (número de capas, dimensión oculta, mecanismo de atención), por lo que esos datos deben consultarse en la ficha del modelo original de Qwen, que no forma parte de la información proporcionada. El tag `qwen3_5` y el pipeline `image-text-to-text` sugieren una variante multimodal dentro de la familia, aunque el pipeline declarado en el repositorio es `text-generation`.

El proceso de cuantización sí está documentado con precisión: GPTQ de 4 bits sobre pesos, con calibración en un conjunto mixto de 491 muestras de 2048 tokens, grupo de 64, cuantización simétrica y sin `desc_act`. Se usó GPTQModel 7.6.0 sobre transformers 5.12.1, torch 2.10.0 y CUDA 12.8. No se especifica la precisión de origen ni el hardware objetivo. La model card declara explícitamente que no publica métricas de calidad (KL-divergence, accuracy ni perplexity) y que la validación se gestiona internamente.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline `text-generation` y el tag `conversational`.
- Procesamiento de entrada imagen-texto, según el tag `image-text-to-text` del repositorio (no confirmado en la model card).
- Cuantización de 4 bits que reduce el peso en memoria respecto al modelo base en precisión completa.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita el despliegue como servicio.
- Tool calling y function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas.
- Modo thinking, visión o audio: no confirmado; el tag de imagen-texto es la única referencia.

## Casos de uso

- Prototipado de asistentes conversacionales: el modelo, con menos de mil millones de parámetros, permite iterar rápidamente en local sobre diálogos multi-turno sin depender de APIs externas, y el formato GPTQ reduce el coste de cada prueba.
- Clasificación y extracción de información en texto: tareas de etiquetado, resumen corto o extracción de entidades en lotes grandes, donde un modelo compacto cuantizado ofrece un coste por token muy bajo.
- Servicio de generación de texto en GPU de consumo: al ocupar 2,2 GB en disco en 4 bits, puede desplegarse en tarjetas con 8 GB o menos, lo que lo hace adecuado para demos y entornos de desarrollo.
- Preprocesamiento en pipelines RAG: generación de consultas reformuladas, resúmenes de fragmentos o respuestas preliminares antes de escalar a un modelo mayor, aprovechando su bajo coste de inferencia.
- Evaluación comparativa de cuantizaciones: sirve como artefacto de referencia para medir la degradación de un GPTQ 4 bits frente al modelo base en una tarea concreta, ya que la model card no publica métricas.
- Despliegue en entornos con restricciones de memoria: inferencia en dispositivos edge o contenedores con VRAM limitada, donde el modelo base en fp16 no cabría con comodidad.
- Generación asistida en herramientas de desarrollo: autocompletado de texto o borradores de documentación en local, sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no reporta métricas de rendimiento ni de calidad (KL-divergence, accuracy o perplexity) y que la validación se gestiona internamente por Positron AI.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB en 4 bits, incluyendo pesos y overhead de activaciones y caché KV; el cálculo exacto depende de la longitud de contexto, que no está disponible.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para contexto moderado; tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores son suficientes.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más; en 4 GB podría ser ajustado según el contexto.
- Opciones de despliegue: Transformers con soporte GPTQ (versión 5.12.1 o compatible), y previsiblemente librerías que consuman GPTQ como vLLM o TGI; llama.cpp y Ollama requerirían conversión a GGUF, no incluida en el repositorio.
- Latencia y throughput: no disponibles; no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| positron-ai/Qwen_Qwen3.5-0.8B-ingest-best-gptq | 873 M | no disponible | GPTQ 4 bits | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 873 M | no disponible | fp16/bf16 | Apache 2.0 | Hugging Face |
| Otros modelos de ~1B de la familia Qwen | no disponible | no disponible | varias | Apache 2.0 en la mayoria | Hugging Face |

La comparación directa con alternativas de otros fabricantes no está disponible en la información proporcionada. La referencia más fiable es el propio modelo base, del que este artefacto es una versión cuantizada: misma arquitectura y mismos parámetros, con menor huella de memoria a cambio de una posible degradación de calidad no cuantificada públicamente.

## Limitaciones y advertencias

- No se han publicado métricas de calidad: se desconoce la degradación real introducida por el GPTQ 4 bits frente al modelo base.
- La model card no detalla idiomas soportados, longitud de contexto ni composición del entrenamiento; estos datos deben verificarse en la ficha del modelo base.
- Riesgo de alucinación inherente a los modelos generativos de este tamaño, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Sesgos: no documentados en la información disponible; al heredar los pesos del base, arrastra los sesgos de su dataset de entrenamiento.
- La cuantización de solo pesos con activaciones sin cuantizar implica que la memoria de activaciones no se reduce; el ahorro se limita a los pesos.
- Uso comercial permitido por la licencia Apache 2.0, sujeta a las condiciones del modelo base y a la atribución correspondiente.
- El tag `image-text-to-text` no está confirmado en la model card; conviene validar el soporte multimodal antes de usarlo en producción.
- Compatibilidad de toolchain: requiere versiones recientes de transformers y GPTQModel; entornos con versiones antiguas pueden fallar al cargar los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/positron-ai/Qwen_Qwen3.5-0.8B-ingest-best-gptq
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
