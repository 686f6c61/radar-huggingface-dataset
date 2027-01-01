# Xylolabs/Qwen3-4B-Uncensored-EXL3-8.0bpw

## Resumen

Xylolabs/Qwen3-4B-Uncensored-EXL3-8.0bpw es una cuantización de 8 bits por peso (8.0 bpw) en formato EXL3 (librería exllamav3) del modelo Qwen/Qwen3-4B, publicada por el usuario Xylolabs. El modelo resultante está etiquetado como "uncensored", lo que indica que se ha eliminado o reducido el filtrado de contenidos del modelo base, y está orientado a generación de texto y conversación. La cuantización reduce el peso del repositorio a 4.8 GB frente a los aproximadamente 8 GB que ocuparía el modelo en precisión nativa (BF16).

El modelo base Qwen3-4B es un transformer denso de 4.000 millones de parámetros (aunque los metadatos del Hub informan de 2.402.507.136 pesos en esta cuantización, es decir, aproximadamente 2,4 B parámetros almacenados) con soporte de modo "thinking" y más de 100 idiomas. La versión de Xylolabs es relevante para desarrolladores que necesitan desplegar el modelo en GPU de consumo con vLLM/ExLlamaV3 y requieren menor huella de memoria manteniendo una calidad cercana a la del modelo en BF16.

Caveats importantes: el repositorio está en acceso restringido (gated) y no se han publicado datos de benchmarks, idiomas soportados ni detalles del proceso de "uncensoring" en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 4.000.000.000 (Qwen3-4B); 2.402.507.136 pesos almacenados en la cuantización EXL3 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la ficha (depende de Qwen3-4B: 32K nativo, extensible a 128K; no confirmado aquí) |
| Tipos de cuantizacion | EXL3 8.0 bits por peso (exllamav3) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer denso de la familia Qwen3 entrenado con datos multilingües y con modo de razonamiento opcional (etiquetas think). La cuantización EXL3 aplica cuantización de 8 bits por peso con el runtime exllamav3, lo que reduce el tamaño del repositorio a 4.8 GB. No se ha publicado información sobre el proceso de entrenamiento adicional, si lo hubo, para la versión "uncensored", ni si se trata de un ajuste fino, una ablación o una modificación de la función de pérdida/preferencias.

No hay detalles disponibles sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO) específicas de esta versión. La parte de cuantización es puramente de compresión; no se confirma si la cuantización afecta a la capa de razonamiento del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas de Qwen3-4B.
- Razonamiento paso a paso con modo "thinking" (etiquetas think), sujeto al comportamiento de la versión uncensored.
- Generación de código y matemáticas básicas, según las capacidades del modelo base (no verificadas con benchmarks en esta ficha).
- Soporte de tool calling / function calling: no disponible para esta versión concreta; depende de la plantilla de chat y del runtime.
- Capacidades multilingües: no disponible; el modelo base soporta más de 100 idiomas, pero esta cuantización no lo detalla.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidad de "uncensored": el autor indica que el modelo está liberado de filtros, pero no se describe el método.

## Casos de uso

- Despliegue en GPU de consumo: el modelo cuantizado a 8 bits ocupa unos 4.8 GB, por lo que puede ejecutarse en tarjetas como RTX 4090 o RTX 3090 con margen para contexto; útil para prototipos y demos locales.
- Generación de texto en entornos con VRAM limitada: con exllamav3 y 8 bpw se obtiene una huella mucho menor que en BF16, manteniendo calidad cercana al modelo original en tareas de generación.
- Asistentes de chat locales: conversaciones multi-turno con un modelo pequeño y rápido, siempre que se respete la licencia Apache 2.0 y las políticas internas.
- Investigación sobre alineación y filtrado: al ser una versión "uncensored" del Qwen3-4B, es útil para estudiar cómo los filtros de seguridad afectan al comportamiento del modelo, siempre que se apliquen controles de abuso.
- Generación de contenido creativo sin rechazos: aplicaciones de escritura creativa o brainstorming donde el autor ha eliminado las barreras de moderación; requiere supervisión humana.
- Evaluación de cuantizaciones EXL3: como ejemplo de cuantización 8.0bpw de un modelo de 4B para comparar perplejidad y velocidad frente a EXL2, GGUF Q8_0 y BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay datos de MMLU, HumanEval, GSM8K ni de perplejidad para esta versión uncensored cuantizada.

## Requisitos de hardware

- VRAM estimada: ~4.8 GB en disco para los pesos; en inferencia EXL3 8bpw se necesita aproximadamente 5-6 GB de VRAM para el modelo más KV cache (el tamaño exacto depende del contexto y del runtime).
- GPU recomendadas: RTX 3090, RTX 4090, A100, H100; en tarjetas de 8-12 GB (RTX 3060 12GB, RTX 4070) cabe con contexto reducido.
- ¿Cabe en consumer GPU? Sí, en GPUs con al menos 8 GB de VRAM; en RTX 4090/3090 sobra espacio para contextos amplios.
- Opciones de despliegue: exllamav3 (nativo por el formato EXL3). vLLM, llama.cpp y Ollama no soportan EXL3 de forma directa en la información disponible; sería necesario reconvertir a otro formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Uncensored-EXL3-8.0bpw | 4B (2,4 B pesos cuantizados) | no disponible | Apache 2.0 | safetensors EXL3 | Uncensored, acceso gated |
| Qwen/Qwen3-4B (base) | 4B | 32K–128K | Apache 2.0 | safetensors BF16 | Modelo original, con filtros |
| Qwen3-4B GGUF (Q8_0) | 4B | 32K–128K | Apache 2.0 | GGUF | Compatible con llama.cpp/Ollama |
| Qwen3-4B AWQ/GPTQ | 4B | 32K–128K | Apache 2.0 | safetensors | Compatible con vLLM/TGI |

La comparativa se limita al ecosistema Qwen3-4B; no hay datos de rendimiento publicados para este modelo concreto que permitan comparar calidad.

## Limitaciones y advertencias

- El modelo está marcado como "uncensored", lo que puede implicar ausencia de filtros de seguridad y riesgo de generar contenido no apto; requiere controles adicionales en producción.
- Acceso gated: es necesario aceptar condiciones en Hugging Face para descargarlo.
- Formato EXL3: solo lo carga exllamav3; no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI sin reconversión.
- No hay benchmarks publicados: no se puede verificar la degradación de calidad introducida por la cuantización 8bpw ni por el proceso de uncensoring.
- Riesgo de alucinación inherente a modelos de 4B; mayor en tareas de razonamiento complejo.
- No se especifican los idiomas soportados en esta ficha; el modelo base Qwen3-4B soporta más de 100 idiomas, pero la versión uncensored no lo confirma.
- Sin información sobre sesgos del proceso de uncensoring ni sobre datos usados para ello.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento "uncensored" puede incumplir las políticas de uso del modelo base o de la plataforma de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Uncensored-EXL3-8.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Librería exllamav3: no disponible en la información proporcionada
- Paper Qwen3: no disponible en la información proporcionada
- Repositorio o demo: no disponible en la información proporcionada
