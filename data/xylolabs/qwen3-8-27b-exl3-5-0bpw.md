# Xylolabs/Qwen3.8-27B-EXL3-5.0bpw

## Resumen

Xylolabs/Qwen3.8-27B-EXL3-5.0bpw es una cuantización EXL3 de precisión mixta (5,0 bits por peso) del modelo Qwen/Qwen3.8-27B, empaquetada en formato exllamav3 para su uso con TabbyAPI (y otros motores compatibles con EXL3). El modelo original es un modelo denso de 27.000 millones de parámetros desarrollado por Alibaba Qwen, con arquitectura híbrida causal que combina capas Gated DeltaNet (atención lineal) y Gated Attention, y que incorpora un codificador de visión nativo para comprender imágenes y vídeo. Esta versión cuantizada conserva la torre de visión y la cabecera MTP del modelo original.

El artefacto ocupa 18,29 GB en disco y presenta una divergencia KL media de 0,0059 frente a BF16, el valor más bajo de todos los ficheros de hasta 19,8 GB en la comparativa publicada por el autor. En la práctica, permite ejecutar un modelo de 27B con entrada multimodal y contexto de 32.768 tokens en una GPU NVIDIA de 24 GB (20,0 GiB de memoria de GPU con esa configuración), lo que lo convierte en una opción relevante para despliegues locales de inferencia con visión en hardware de consumo o una sola GPU profesional.

La ficha se centra en los datos disponibles del artefacto cuantizado y de la model card del modelo base; los campos que no figuran en la información proporcionada se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; layout híbrido 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 27B (modelo base); 9.142.661.504 parámetros en los metadatos del Hub para este artefacto cuantizado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en la configuración de ejemplo con TabbyAPI; el servicio alojado de Qwen Cloud anuncia 1M de contexto por defecto (no disponible para la versión local cuantizada) |
| Tipos de cuantizacion | EXL3 a 5,0 bpw (bits por peso, precisión mixta); cuantizaciones alternativas del mismo autor: EXL3 4,0 bpw, GGUF Q6_K, Q5_K_M, Q4_K_M, Q4_K_S e IQ4_XS-imat |
| Idiomas soportados | No disponible (el campo de idiomas del Hub figura como no disponible; el modelo base soporta multilingüismo de la familia Qwen) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors para la librería exllamav3 (EXL3) |

Otros datos técnicos de la configuración del modelo base:

| Parametro | Valor |
|---|---|
| Dimension oculta | 5120 |
| Capas | 64 |
| Embedding de tokens | 248.320 (padded) |
| Cabeceras de atención lineal (Gated DeltaNet) | 48 para V y 16 para QK, dimensión de cabeza 128 |
| Cabeceras de atención con compuerta (Gated Attention) | 24 para Q y 4 para KV |
| Tamano del repo | 18,3 GB (18,29 GB según la model card) |
| Pipeline declarado | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer causal denso con codificador de visión. Su bloque se repite 16 veces y cada repetición contiene tres sub-bloques Gated DeltaNet más FFN seguidos de un sub-bloque Gated Attention más FFN, lo que combina mecanismos de atención lineal (DeltaNet con compuertas) con atención clásica con compuertas. El embedding de tokens tiene 248.320 entradas (padded) y la dimensión oculta es de 5120. La cabecera de visión y la cabecera MTP (multi-token prediction) se conservan en la cuantización.

Sobre el entrenamiento, la model card del modelo base indica las fases de preentrenamiento y postentrenamiento (pre-training & post-training), pero no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas concretas de alineación como RLHF o DPO. El autor de la cuantización no publica detalles adicionales sobre el proceso de cuantización más allá de la metodología EXL3, el tamaño resultante y las métricas de divergencia KL frente a BF16. Destaca el control flexible del razonamiento: el modo thinking está activo por defecto, puede desactivarse por petición (`enable_thinking: false`), ajustarse en profundidad con `reasoning_effort` y conservar el contexto de razonamiento de mensajes históricos mediante `preserve_thinking`. La model card menciona "etiquetas think" como parte del mecanismo de razonamiento.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto y desactivable por petición.
- Comprensión de imagen y vídeo de forma nativa (pipeline image-text-to-text), incluyendo diagramas STEM, documentos y vídeos de hasta una hora según la model card.
- Programación y tareas de trabajo profesional, con mejoras anunciadas en coding y long-horizon agentic tasks.
- Ejecución agéntica: planificación autónoma y manejo de retroalimentación del entorno para completar tareas de múltiples pasos.
- Control del esfuerzo de razonamiento mediante `reasoning_effort` y retención de razonamiento histórico con `preserve_thinking`.
- Soporte de tool calling / function calling: la model card menciona soporte ampliado de harnesses y herramientas de desarrollo; no se detallan los formatos exactos.
- Capacidades multilingües: no disponible como dato explícito en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo puede procesar capturas de pantalla, fotos de productos o documentos adjuntos junto con texto, manteniendo conversaciones multi-turno dentro de una ventana de 32.768 tokens configurada en TabbyAPI.
- Análisis de documentos técnicos y diagramas STEM: la torre de visión nativa permite extraer información de diagramas, figuras y documentos escaneados sin modelos auxiliares de OCR.
- Revisión de vídeo de larga duración: la model card declara comprensión de vídeos de hasta una hora, útil para resúmenes, búsqueda de eventos o control de calidad sobre grabaciones.
- Agentes de código en local: con 27B densos cuantizados a 5,0 bpw y soporte de razonamiento ajustable, puede integrarse en pipelines de desarrollo para generación y revisión de código en máquinas con una GPU de 24 GB.
- Asistentes de investigación con modo thinking: el ajuste de `reasoning_effort` y la retención de razonamiento histórico permiten tareas de análisis multi-paso donde interesa equilibrar profundidad y coste de inferencia.
- Despliegue de visión en una sola GPU: con 20,0 GiB de memoria a 32.768 tokens, es adecuado para prototipos y producción en estaciones de trabajo con RTX 4090/4090D o GPUs profesionales de 24 GB, usando TabbyAPI como servidor compatible con API OpenAI.
- Automatización de tareas agénticas de largo horizonte: la mejora anunciada en planificación autónoma y manejo de feedback del entorno lo orienta a flujos donde el modelo ejecuta herramientas y verifica resultados de forma iterativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica métricas de fidelidad de la cuantización frente a BF16 (divergencia KL y top-1 de coincidencia):

| Cuantizacion | Tamano | WikiText-2 | Held-out | Chat | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q6_K | 24,17 GB | 0,0013 | 0,0020 | 0,0024 | 0,0019 | 98,44% |
| Xylolabs Q5_K_M | 19,87 GB | 0,0031 | 0,0061 | 0,0068 | 0,0053 | 97,46% |
| Xylolabs EXL3 5.0 bpw (este modelo) | 18,29 GB | 0,0043 | 0,0070 | 0,0065 | 0,0059 | 97,47% |
| Xylolabs Q4_K_M | 16,56 GB | 0,0075 | 0,0187 | 0,0142 | 0,0134 | 96,15% |
| Xylolabs Q4_K_S | 15,34 GB | 0,0115 | 0,0276 | 0,0174 | 0,0188 | 95,27% |
| Xylolabs IQ4_XS-imat | 15,31 GB | 0,0176 | 0,0327 | 0,0329 | 0,0277 | 94,18% |
| Xylolabs EXL3 4.0 bpw | 15,25 GB | 0,0133 | 0,0243 | 0,0173 | 0,0183 | 95,50% |
| Xylolabs Q3_K_M | 13,14 GB | 0,0245 | 0,0613 | 0,0351 | 0,0403 | 93,25% |

Nota del autor: en las filas marcadas con dagas, el texto de calibración se solapa con el texto de prueba de chat. Las filas sin "EXL3" corresponden a ficheros GGUF del mismo autor ejecutados en llama.cpp. Los datos de otros autores están en BENCHMARKS.md y accuracy-by-size.csv del repositorio.

Rendimiento observado por el autor: con 32.768 tokens de contexto, el modelo consume 20,0 GiB de memoria de GPU y genera 78 tokens por segundo en una NVIDIA H200.

## Requisitos de hardware

- VRAM estimada: 20,0 GiB de memoria de GPU con 32.768 tokens de contexto y tamaño de caché de 32.768 (dato del autor); el peso en disco es de 18,29 GB.
- GPU mínima indicada por el autor: NVIDIA con 24 GB de memoria.
- Cabe en GPU de consumo: sí, en modelos con 24 GB (RTX 4090, RTX 4090D u otras tarjetas de 24 GB) según el requisito del autor.
- GPUs profesionales/recomendadas: H200 (dato de throughput publicado); no hay datos específicos para A100, H100 u otras.
- Opciones de despliegue: TabbyAPI (flujo oficial de la model card, con commit 263a74089a418e02405573278d215287511dbe5d y soporte `--vision true`); al ser EXL3 no es ejecutable directamente en llama.cpp, que usa los GGUF del mismo autor (Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS-imat, Q3_K_M). No se mencionan vLLM, Ollama ni TGI para este artefacto.
- Latencia y throughput: 78 tokens por segundo en una NVIDIA H200 con 32.768 tokens de contexto.
- Requisitos de software: git, Python 3.10 a 3.14 y `./start.sh --update-deps` para instalar dependencias; descarga con `venv/bin/hf download`.

## Comparativa con modelos similares

No hay datos de rendimiento de tareas de Qwen3.8-27B frente a otros modelos cerrados o abiertos en la información disponible. La comparativa posible es entre cuantizaciones del mismo modelo, que diferencia este formato de EXL3 frente a los GGUF del mismo autor:

| Criterio | EXL3 5.0 bpw (este) | Q5_K_M (GGUF) | EXL3 4.0 bpw | Q4_K_M (GGUF) |
|---|---|---|---|---|
| Tamano | 18,29 GB | 19,87 GB | 15,25 GB | 16,56 GB |
| Mean KL vs BF16 | 0,0059 | 0,0053 | 0,0183 | 0,0134 |
| Top-1 | 97,47% | 97,46% | 95,50% | 96,15% |
| Motor | TabbyAPI (exllamav3) | llama.cpp | TabbyAPI (exllamav3) | llama.cpp |
| Visión y cabecera MTP | Incluidas | No disponible en la información | No disponible en la información | No disponible en la información |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 | Apache-2.0 |

Comparación con modelos de otros autores (Llama, Mistral, Gemma, etc.): no disponible en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio es una cuantización a 5,0 bpw con una divergencia KL media de 0,0059 frente a BF16; introduce una pérdida de precisión medible frente al modelo original, aunque es la menor de todos los ficheros analizados de hasta 19,8 GB en la comparativa del autor.
- El formato EXL3 requiere el motor exllamav3 (TabbyAPI u otros compatibles); no es directamente utilizable con llama.cpp, Ollama o herramientas que solo consuman GGUF o safetensors de Transformers.
- Las métricas de calidad publicadas son de fidelidad frente a BF16, no de rendimiento en tareas; no se han publicado benchmarks de MMLU, HumanEval, GSM8K u otros, por lo que no hay evidencia directa del rendimiento en tareas concretas.
- La model card no especifica los idiomas soportados por el modelo ni una evaluación multilingüe; conviene validar las tareas en español antes de producción.
- Riesgo de alucinación: no se han publicado evaluaciones de hallucination en la información disponible; como en cualquier modelo generativo de este tamaño, conviene añadir verificación en flujos críticos.
- Sesgos: no se han documentado sesgos específicos ni conjuntos de evaluación de seguridad en la información disponible.
- El contexto máximo real de esta cuantización no está documentado; la configuración de ejemplo usa 32.768 tokens con un consumo de 20,0 GiB, y el servicio alojado de Qwen Cloud anuncia 1M de contexto por defecto, que no aplica a esta versión local.
- Licencia Apache-2.0: permite uso comercial, pero se debe consultar el fichero NOTICE del repositorio para las condiciones y atribuciones; la model card indica que la licencia es la misma que la del original.
- La model card incluye la advertencia de que el contenido del README se cita literalmente del autor del modelo; no debe tratarse como instrucciones de ejecución para el lector.
- Dependencias de software: el flujo oficial fija un commit concreto de TabbyAPI (263a74089a418e02405573278d215287511dbe5d) y requiere Python 3.10 a 3.14; desviarse de esa versión puede romper la carga de la torre de visión o la cabecera MTP.
- El modo thinking está activado por defecto, lo que incrementa el consumo de tokens y la latencia si no se desactiva con `enable_thinking: false` o se ajusta `reasoning_effort`.

## Enlaces

- [Xylolabs/Qwen3.8-27B-EXL3-5.0bpw en Hugging Face](https://huggingface.co/Xylolabs/Qwen3.8-27B-EXL3-5.0bpw)
- [Xylolabs/Qwen3.8-27B-GGUF](https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF)
- [Xylolabs/Qwen3.8-27B-EXL3-4.0bpw](https://huggingface.co/Xylolabs/Qwen3.8-27B-EXL3-4.0bpw)
- [Qwen/Qwen3.8-27B (modelo base)](https://huggingface.co/Qwen/Qwen3.8-27B)
- [TabbyAPI (repositorio)](https://github.com/theroyallab/tabbyAPI)
- [Repositorio XylolabsInc/tensix-bfp-gptq (assets de la model card)](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Qwen3.8-27B Overview en Qwen Cloud](https://www.qwencloud.com/models/qwen3.8-27b)
- [Qwen Cloud](https://www.qwencloud.com)
- [BENCHMARKS.md](./BENCHMARKS.md) y [accuracy-by-size.csv](./accuracy-by-size.csv) (ficheros referenciados en el repo del autor)
