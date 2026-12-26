# PGRG/Qwen3-8B-FinQA-AttnGr-FFNBase-step150

## Resumen

Qwen3-8B-FinQA-AttnGr-FFNBase-step150 es un checkpoint de análisis publicado por el usuario PGRG, no un modelo entrenado de forma autónoma. Consiste en un ensamblaje literal de tensores en BF16 procedentes de dos checkpoints públicos: las proyecciones de atención (Q, K, V, O y las normas de Q/K) provienen de PGRG/Qwen3-8B-FinQA-Gr-step150 (commit 49dbc911) y las proyecciones FFN (gate, up y down) provienen del Qwen/Qwen3-8B original (commit b968826d). El resto de parámetros (embeddings, layer norms y LM head), el tokenizador y la configuración se toman también del Qwen3-8B base.

Su propósito declarado es el estudio de atribución de módulos (*module attribution studies*), es decir, aislar el efecto de la atención ajustada frente a un FFN sin ajustar sobre el comportamiento del modelo. Tiene 8.190.735.360 parámetros en pesos completos (8,19 mil millones), un repositorio de 16,4 GB y licencia Apache 2.0. Para desarrolladores e investigadores resulta relevante únicamente como artefacto de análisis experimental de Qwen3-8B, no como modelo de producción: no ha recibido entrenamiento propio y su rendimiento depende enteramente de la combinación de pesos heredados.

La ficha se completa con los datos disponibles en el Hub y en la model card; la información sobre arquitectura detallada, contexto, cuantizaciones, idiomas y benchmarks no figura en las fuentes proporcionadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia Qwen3 (transformer denso, según modelo base Qwen/Qwen3-8B); detalles concretos no disponibles en la información proporcionada |
| Parametros totales | 8.190.735.360 (8,19 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible; los pesos se publican en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-8B (transformer denso de 8,19 mil millones de parámetros), pero su proceso de creación no es un entrenamiento: la model card indica explícitamente que se trata de un *analysis model* ensamblado copiando tensores completos en BF16 desde checkpoints públicos. En concreto, las proyecciones de atención Q, K, V y O junto con las normas de Q y K provienen de PGRG/Qwen3-8B-FinQA-Gr-step150 en el commit 49dbc911821e3878ca258674559ccf9c12214eff, mientras que las proyecciones FFN gate, up y down provienen de Qwen/Qwen3-8B en el commit b968826d9c46dd6066d109eabc6255188de91218. Embeddings, layer norms, LM head, tokenizador y configuración se mantienen del Qwen3-8B original.

No se dispone de datos sobre tokens de entrenamiento, composición del dataset, fases de RLHF o DPO ni innovaciones técnicas de decodificación. La única señal relativa al ajuste es el nombre del checkpoint y del origen de la atención ("FinQA", "step150", "Gr"), que sugiere un ajuste parcial orientado a FinQA, si bien la model card no documenta el procedimiento ni los hiperparámetros.

## Capacidades

- Generación de texto en formato conversacional, heredada de las capacidades del Qwen3-8B base.
- Capacidades de razonamiento y código heredadas del modelo base (no verificadas específicamente para este ensamblaje).
- Soporte de plantilla de conversación compatible con text-generation-inference y endpoints-compatible, según las etiquetas del Hub.
- Capacidad de análisis experimental: permite comparar la contribución de la atención ajustada (de FinQA-Gr-step150) frente a un FFN sin ajustar del Qwen3-8B original.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento (*thinking*), visión, audio o tool calling: no se documentan en la model card; deben asumirse como los del modelo base y no verificados.

## Casos de uso

- Estudio de atribución de módulos: el modelo sirve para aislar el papel de las proyecciones de atención ajustadas frente al FFN base en una tarea concreta (presumiblemente FinQA), comparando salidas con el checkpoint original de FinQA-Gr-step150 y con Qwen3-8B.
- Análisis de transferencia de componentes: permite evaluar si el ajuste de atención es suficiente para reproducir comportamientos del checkpoint ajustado completo, útil en investigaciones de mecánica interpretativa o edición de modelos.
- Experimentos de ablación controlada: al mantener constantes embeddings, layer norms y LM head, elimina variables de confusión en estudios comparativos de checkpoints.
- Reproducción de análisis: fijando los commits referenciados (49dbc911 y b968826d) se obtiene un artefacto determinista para replicar resultados de investigación.
- Base para estudios de fusión de modelos: como combinación explícita de módulos de dos checkpoints, puede usarse como línea base en experimentos de *model merging* por capas o módulos.
- Validación de pipelines de análisis en CI: su tamaño (16,4 GB en BF16) y licencia Apache 2.0 permiten incluirlo en flujos internos de evaluación de checkpoints sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no reporta métricas de MMLU, HumanEval, GSM8K, FinQA ni de ninguna otra tarea, y no hay datos de comparación con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,4 GB en BF16 para pesos, más overhead de activaciones y caché KV; en cuantizaciones de 8 bits rondaría los 8-9 GB y en 4 bits unos 4-5 GB (estimaciones genéricas para un modelo de 8,19 mil millones de parámetros, no aportadas por el autor).
- GPU recomendadas: una GPU de 24 GB (RTX 3090/4090) es suficiente para BF16 con contexto moderado; A100 40/80 GB o H100 para contextos largos y mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB en BF16 y en tarjetas de 12-16 GB con cuantización.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference`), endpoints-compatible; llama.cpp/Ollama y vLLM serían viables si se dispone de conversión a GGUF o de la arquitectura estándar Qwen3, aunque no están documentados en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PGRG/Qwen3-8B-FinQA-AttnGr-FFNBase-step150 | 8,19 mil millones | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (modelo base) | 8,19 mil millones | No disponible en las fuentes | No disponible en las fuentes | Apache 2.0 (según el checkpoint) | Hugging Face |
| PGRG/Qwen3-8B-FinQA-Gr-step150 | No disponible | No disponible | No disponible | No disponible | Hugging Face |

Las métricas comparativas no están disponibles: no se han publicado resultados de benchmarks para este ensamblaje ni para los checkpoints de referencia en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: la model card advierte que fue ensamblado copiando tensores y no tiene entrenamiento propio; su calidad es emergente del mezclado y puede degradarse respecto a los checkpoints originales.
- Riesgo de alucinación: desconocido y no evaluado; al no existir benchmarks, no hay evidencia de fiabilidad en generación.
- Sesgos: no documentados; hereda potencialmente los del Qwen3-8B base y del ajuste FinQA, pero sin análisis publicado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar del Qwen3-8B es recomendable revisar las condiciones de licencia del modelo base y de FinQA-Gr-step150, no documentadas aquí.
- Lingüística: los idiomas soportados no están declarados.
- Contexto y cuantizaciones: no disponibles en la información proporcionada; cualquier uso en producción requeriría validación previa.
- Uso previsto: exclusivamente investigación y análisis de atribución módulos; no se recomienda su despliegue en aplicaciones reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-FinQA-AttnGr-FFNBase-step150
- Checkpoint de atención de origen: https://huggingface.co/PGRG/Qwen3-8B-FinQA-Gr-step150/tree/49dbc911821e3878ca258674559ccf9c12214eff
- Modelo base Qwen3-8B (commit usado): https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
