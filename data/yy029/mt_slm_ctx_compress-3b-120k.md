# YY029/mt_slm_ctx_compress-3b-120k

## Resumen

`mt_slm_ctx_compress-3b-120k` es un ajuste fino (fine-tune) del modelo `ibm-granite/granite-4.0-h-micro` publicado por el usuario YY029 en Hugging Face. Se trata de un modelo de 3.191.396.096 parámetros (aproximadamente 3,19 mil millones) orientado a tareas de compresión de contexto, según indica el sufijo `ctx_compress` de su identificador. El modelo se presenta como una participación especializada en la "arena" denominada `ctx_compress-3b-120k` de la plataforma Microtensor.

La relevancia de este modelo es limitada y muy específica: se trata de un artefacto de competición o evaluación dentro del ecosistema Microtensor, no de un modelo de propósito general con documentación exhaustiva. La model card es extremadamente escueta y remite a un fichero `training/recipe.json` para conocer el método de entrenamiento, sin detallar datos, hiperparámetros ni resultados. El repositorio ocupa 19,1 GB y contiene pesos en formato safetensors.

El modelo hereda la arquitectura del modelo base de IBM Granite 4.0, que emplea una arquitectura híbrida Mamba-2/Transformer (denominada `granitemoehybrid` en los tags), aunque al ser un modelo "micro" no es de tipo Mixture of Experts con parámetros activos reducidos, sino un modelo denso de aproximadamente 3 mil millones de parámetros. No se dispone de información pública sobre idiomas soportados, benchmarks ni detalles del dataset de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2/Transformer (tag `granitemoehybrid`), derivada de IBM Granite 4.0 |
| Parametros totales | 3.191.396.096 (aproximadamente 3,19 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el identificador sugiere 120k, sin confirmación en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | `microtensor-submission` (licencia "other", enlace a https://www.microtensor.cloud/terms) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en `ibm-granite/granite-4.0-h-micro`, un modelo de IBM con arquitectura híbrida que combina capas Mamba-2 con capas de atención Transformer. Esta combinación busca reducir el coste computacional en contextos largos manteniendo la calidad de la atención. El tag `granitemoehybrid` hace referencia a la familia Granite 4.0 Hybrid, aunque el modelo "micro" es de tipo denso.

El método de ajuste fino no está documentado en la model card: esta remite explícitamente a `training/recipe.json` dentro del repositorio para conocer la receta de entrenamiento. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o ajuste supervisado. El sufijo `ctx_compress` y el identificador de la arena `ctx_compress-3b-120k` sugieren que el ajuste está orientado a tareas de compresión o condensación de contexto, probablemente evaluadas con contextos de hasta 120 000 tokens.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Granite 4.0.
- Compresión de contexto: el ajuste específico apunta a tareas de condensación o resumen de contextos largos, aunque no se detalla el formato exacto de entrada/salida.
- Razonamiento y generación de código: capacidades potenciales heredadas del modelo base, no verificadas para este ajuste.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Compresión de documentos largos: el modelo podría emplearse para condensar contextos extensos (hasta 120k tokens según el identificador) en resúmenes manejables, adecuado por su orientación específica a `ctx_compress`.
- Preprocesamiento de contexto para RAG: reducir la longitud de los fragmentos recuperados antes de pasarlos a un modelo mayor, aprovechando su ventana de contexto potencialmente amplia.
- Evaluación comparativa en la arena Microtensor: uso principal previsto como participante en la arena `ctx_compress-3b-120k`, donde se mide su rendimiento frente a otros modelos.
- Investigación sobre ajuste fino de modelos híbridos: sirve como caso de estudio de fine-tuning de Granite 4.0 Hybrid para tareas específicas.
- Experimentación con contextos largos en hardware modesto: al ser un modelo de 3,19 mil millones de parámetros, puede ejecutarse en GPUs de consumo con cuantización, aunque esta no esté documentada.
- Prototipado de pipelines de resumen jerárquico: combinar el modelo con etapas de chunking para resumir documentos extensos en varias pasadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 12,8 GB solo para pesos, más overhead de activaciones.
- VRAM estimada en bf16/fp16: aproximadamente 6,4 GB para pesos.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,2 GB para pesos (estimación teórica, no confirmada).
- VRAM estimada en cuantización de 4 bits: aproximadamente 1,6 GB para pesos (estimación teórica, no confirmada).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en RTX 3090, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: probablemente sí en bf16 en GPUs con 8-12 GB o más, y en cuantización 4/8 bits en GPUs de 6-8 GB, aunque no hay confirmación oficial.
- Opciones de despliegue: `AutoModelForCausalLM` de Transformers (confirmado en la model card); vLLM, llama.cpp, Ollama o TGI no están confirmados para este ajuste.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19 mil millones | no disponible (sugerido 120k) | microtensor-submission | Hugging Face |
| ibm-granite/granite-4.0-h-micro (base) | aproximadamente 3 mil millones | no disponible en la información | Apache 2.0 | Hugging Face |
| Alternativas de ~3B para contexto largo | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card es mínima: no documenta datos de entrenamiento, hiperparámetros ni evaluación, lo que dificulta evaluar su calidad y reproducibilidad.
- Licencia `microtensor-submission` con términos enlazados a microtensor.cloud/terms: es imprescindible revisar dichos términos antes de cualquier uso comercial, ya que no es una licencia estándar de código abierto.
- Riesgo de alucinación: inherente a los modelos generativos de este tamaño, agravado por la falta de evaluación publicada.
- Sesgos conocidos: no documentados; se heredan potencialmente los del modelo base Granite 4.0.
- Limitaciones de idioma: no se especifican los idiomas soportados; no se garantiza un buen rendimiento en castellano.
- El identificador sugiere un contexto de 120k tokens, pero no hay confirmación oficial en la model card; conviene verificar la configuración real antes de usarlo con contextos largos.
- El directorio `training/` contiene validadores y archivos de archivo que no forman parte del modelo puntuable; no deben cargarse como pesos.
- Modelo con muy pocas descargas (52) y sin "likes": no cuenta con validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/YY029/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Términos de licencia Microtensor: https://www.microtensor.cloud/terms
