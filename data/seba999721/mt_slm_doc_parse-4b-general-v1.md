# seba999721/mt_slm_doc_parse-4b-general-v1

## Resumen
`seba999721/mt_slm_doc_parse-4b-general-v1` es un fine-tune publicado por el usuario `seba999721` sobre el modelo base `Qwen/Qwen3.5-4B-Base`. Se distribuye en formato Hugging Face Transformers con pesos `safetensors`, pipeline `image-text-to-text` y licencia Apache 2.0. El repositorio ocupa 9,3 GB y declara 4.659.865.088 parámetros en los metadatos del Hub. El nombre sugiere un ajuste orientado al parseo de documentos, pero la model card no documenta el proceso de fine-tuning ni el dataset empleado.

El modelo hereda la arquitectura de Qwen3.5-4B: un transformer causal con encoder de visión, combinación de Gated DeltaNet (atención lineal) y Gated Attention en un layout híbrido de 32 capas, y una ventana de contexto nativa de 262.144 tokens extensible hasta 1.010.000. La model card del autor reproduce íntegramente la documentación de Qwen3.5-4B sin añadir detalles específicos del ajuste.

Es relevante para desarrolladores que necesitan un modelo multimodal pequeño (4B) con contexto muy largo y licencia permisiva, aunque la ausencia de documentación sobre el fine-tune y de métricas propias obliga a validarlo antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con encoder de visión; híbrido Gated DeltaNet + Gated Attention (layout 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN))) |
| Parametros totales | 4.659.865.088 (metadatos del Hub); 4B según model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en el repo) |
| Idiomas soportados | no disponible en la ficha del fine-tune; la model card base menciona 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Hugging Face Transformers) |

Otros datos de la model card base: dimensión oculta 2560, embedding de tokens 248.320 (padded), 32 capas, FFN con dimensión intermedia 9216, Gated DeltaNet con 32 cabezas lineales para V y 16 para QK (head dim 128), Gated Attention con 16 cabezas Q y 4 KV (head dim 256, RoPE dim 64), LM output atado al embedding, MTP entrenado con multi-steps.

## Arquitectura y entrenamiento
La arquitectura es un transformer causal multimodal con fusión temprana de tokens de visión y lenguaje. Combina capas de Gated DeltaNet (atención lineal con estado recurrente) y capas de Gated Attention clásica en proporción 3:1, lo que reduce el coste de atención en contextos largos. Incluye Multi-Token Prediction (MTP) entrenado con multi-steps, lo que habilita decodificación especulativa nativa.

Según la model card base, Qwen3.5 se entrenó con fusión temprana multimodal, RL a escala en entornos multi-agente y una infraestructura de entrenamiento asíncrona. No se especifica el número de tokens de preentrenamiento ni la composición del dataset. Respecto al fine-tune `mt_slm_doc_parse-4b-general-v1`, no hay información sobre dataset, método (SFT, DPO, RLHF) ni hiperparámetros; la model card es una copia de la del modelo base.

## Capacidades
- Generación de texto y razonamiento multimodal (texto e imagen) gracias al encoder de visión.
- Comprensión de documentos e imágenes (pipeline `image-text-to-text`).
- Razonamiento, código y matemáticas heredados de Qwen3.5-4B.
- Soporte de contexto largo: 262.144 tokens nativos, extensible a ~1M.
- Capacidades multilingües amplias según la model card base (201 idiomas y dialectos).
- Compatibilidad con vLLM, SGLang, KTransformers y Transformers.
- Soporte de tool calling / function calling y flujos de agentes: no documentado explícitamente en la información disponible, aunque la familia Qwen3.5 lo declara a nivel general.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso
- Parseo de documentos escaneados: extracción de campos estructurados (facturas, contratos, formularios) combinando OCR visual y comprensión de texto en un único modelo de 4B.
- Procesamiento de PDFs largos: con 262.144 tokens de contexto se pueden ingerir documentos extensos sin trocear, útil para resúmenes y Q&A sobre contratos o informes.
- Atención al cliente multimodal: gestión de conversaciones multi-turno con imágenes adjuntas (capturas, tickets) gracias al pipeline image-text-to-text.
- Extracción de información en pipelines ETL: integración vía vLLM o Transformers para convertir documentos heterogéneos en JSON estructurado.
- Asistente de análisis de informes financieros: lectura de tablas e imágenes con contexto largo para responder preguntas sobre series de datos.
- Clasificación y enrutado de documentos: modelo pequeño (4B) desplegable en una sola GPU consumer para preprocesar grandes volúmenes antes de pasar a modelos mayores.
- Generación asistida de código para tareas de parseo: escribir scripts de extracción o validación a partir de ejemplos de documentos.

## Benchmarks y rendimiento
Los únicos datos disponibles provienen de la model card del modelo base Qwen3.5-4B (no del fine-tune). Se muestran a continuación los valores parciales publicados:

| Benchmark | Qwen3.5-4B | Qwen3.5-9B | Qwen3-30BA3B-Thinking-2507 | GPT-OSS-20B |
|---|---|---|---|---|
| MMLU-Pro | 79,1 | 82,5 | 80,9 | 74,8 |
| MMLU-Redux | no disponible (tabla truncada) | no disponible | 91,4 | 87,8 |

No se han publicado resultados de benchmarks específicos del fine-tune `mt_slm_doc_parse-4b-general-v1` en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: ~9,3 GB de pesos, por lo que se recomienda GPU con 16 GB o más (RTX 4090, RTX 4080, A10, L4).
- En cuantización 8 bits: ~5 GB; en 4 bits: ~3 GB, apto para GPUs consumer de 8 GB (RTX 3070, RTX 4060 Ti).
- Contexto largo (262K tokens) incrementa notablemente el consumo de KV cache; en atención híbrida con Gated DeltaNet el coste es menor que en atención completa, pero sigue siendo significativo.
- GPUs recomendadas para producción: A100 40/80 GB, H100, L40S para contextos extensos y alto throughput.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, KTransformers (según la model card base).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Pipeline | Notas |
|---|---|---|---|---|---|
| `seba999721/mt_slm_doc_parse-4b-general-v1` | 4,66B | 262K (ext. 1M) | Apache 2.0 | image-text-to-text | Fine-tune sin documentar |
| Qwen3.5-4B (base) | 4B | 262K (ext. 1M) | Apache 2.0 | image-text-to-text | Modelo oficial con benchmarks publicados |
| Qwen3.5-9B | 9B | 262K (ext. 1M) | Apache 2.0 | image-text-to-text | Mismo family, mayor tamaño y MMLU-Pro 82,5 |
| GPT-OSS-20B | 20B | no disponible | no disponible | texto | MMLU-Pro 74,8, MMLU-Redux 87,8 |

La comparativa con alternativas específicas de parseo de documentos no está disponible en la información proporcionada.

## Limitaciones y advertencias
- La model card del fine-tune es una copia literal de la del modelo base: no documenta dataset, método de ajuste ni evaluación propia, por lo que el rendimiento real en parseo de documentos es desconocido.
- Riesgo de alucinación en extracción de campos estructurados: sin benchmarks propios no se puede cuantificar la precisión.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas: la ficha del fine-tune no declara idiomas; la cobertura multilingüe (201 idiomas) aplica al modelo base y puede degradarse tras el ajuste.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el fine-tune no incluye aviso de cambios ni atribución explícita al autor original Qwen.
- Repositorio con 0 descargas y 0 likes: sin evidencia de uso en producción ni validación comunitaria.
- El contexto extensible a 1M tokens requiere técnicas adicionales (RoPE scaling, etc.) no detalladas en la información disponible.
- En contextos muy largos el throughput puede degradarse; conviene medir en el hardware objetivo antes de desplegar.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/seba999721/mt_slm_doc_parse-4b-general-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia Apache 2.0: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
