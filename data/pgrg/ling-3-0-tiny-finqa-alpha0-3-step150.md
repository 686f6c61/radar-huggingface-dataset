# PGRG/Ling-3.0-tiny-FinQA-Alpha0.3-step150

## Resumen
Ling-3.0-tiny-FinQA-Alpha0.3-step150 es un ajuste fino (fine-tuning) del modelo base inclusionAI/Ling-3.0-tiny, publicado por el usuario PGRG en Hugging Face. Se trata de un checkpoint experimental orientado a tareas de preguntas y respuestas sobre datos financieros (FinQA), entrenado durante 150 pasos con una tasa de aprendizaje de 1e-6 y semilla 42. El modelo pertenece a la familia Ling-3.0 de inclusionAI y emplea la arquitectura híbrida bailing_hybrid, con pesos distribuidos en shards safetensors.

El checkpoint está pensado exclusivamente para inferencia en precisión BF16, preservando 59 tensores en FP32. Su relevancia es limitada: se trata de un experimento de ajuste con 0 descargas y 0 likes en el momento de la consulta, por lo que debe considerarse un artefacto de investigación más que un modelo listo para producción. La licencia MIT facilita su reutilización, pero la ausencia de documentación sobre idiomas, benchmarks y datos de entrenamiento detallados limita su evaluación rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (familia Ling-3.0, transformer híbrido) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 con 59 tensores en FP32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (shards en `rank_shards/rank-{0..3}.safetensors`) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura bailing_hybrid del base inclusionAI/Ling-3.0-tiny, una familia de transformers híbridos de inclusionAI. No se dispone de detalles sobre el número de capas, dimensión de atención ni mecanismos híbridos concretos (atención lineal, SSM u otros) en la información proporcionada.

El ajuste se realizó sobre el dataset MMOPD Finance, evaluado con FinQA, durante 150 pasos con learning rate 1e-6 y semilla 42. La model card indica que las direcciones Adam de prompt y respuesta se mezclan con un peso de prompt de 0.3 (Alpha0.3). Los pesos se publican para inferencia en BF16, con 59 tensores preservados en FP32, y se incluyen digests SHA256 en `checksums.json`. No se documenta si hubo RLHF, DPO u otras fases de alineamiento.

## Capacidades
- Generación de texto conversacional (pipeline tag: text-generation, conversational).
- Ajuste específico para preguntas y respuestas sobre datos financieros (FinQA).
- Capacidad de razonamiento sobre tablas y contextos financieros derivada del dataset de entrenamiento, aunque no documentada explícitamente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso
- Extracción de respuestas numéricas en informes financieros: el ajuste sobre FinQA permite responder preguntas sobre tablas y estados contables, aunque la falta de benchmarks impide garantizar precisión en producción.
- Prototipado de asistentes de análisis financiero: útil como base experimental para validar pipelines de QA sobre documentos contables antes de escalar a modelos mayores.
- Evaluación comparativa de estrategias de ajuste: el checkpoint sirve como referencia para estudiar el efecto de mezclar direcciones Adam de prompt y respuesta con peso 0.3 en tareas de dominio específico.
- Investigación sobre arquitecturas híbridas: al derivar de bailing_hybrid, permite analizar el comportamiento de modelos híbridos tras un ajuste corto (150 pasos) en un dominio vertical.
- Reproducción de experimentos: la semilla 42, el learning rate y los checksums SHA256 facilitan la replicación del ajuste en entornos de investigación.
- Integración en pipelines de inferencia con Transformers: el código de carga proporcionado permite desplegar el modelo en BF16 usando `AutoModelForCausalLM` y `safetensors`, aunque requiere revisar el código remoto del base antes de habilitarlo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio ocupa 15.8 GB en safetensors BF16, por lo que se requiere al menos ~16 GB de VRAM para cargar los pesos completos en BF16; con cuantización a 8 bits podría reducirse a ~8 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100 40GB, H100, o GPUs consumer con 24 GB (RTX 3090/4090) para BF16; GPUs con 16 GB (RTX 4080, A4000) podrían ser justas.
- Cabe en consumer GPU: sí, en RTX 3090/4090 con 24 GB en BF16; en GPUs de 16 GB solo con cuantización no oficial.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y carga manual de shards safetensors (según la model card); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-FinQA-Alpha0.3-step150 | no disponible | no disponible | no disponible | MIT | Hugging Face (0 descargas) |
| inclusionAI/Ling-3.0-tiny (base) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Alternativas de QA financiero de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; al ser un ajuste sobre datos financieros (MMOPD Finance), puede heredar sesgos del dataset y del modelo base.
- Riesgo de alucinación: no evaluado; en tareas FinQA el modelo podría generar cifras incorrectas sin advertencia.
- Limitaciones de contexto o idioma: no documentadas; se desconoce la ventana de contexto efectiva y los idiomas soportados.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base inclusionAI/Ling-3.0-tiny debe revisarse por si impone condiciones adicionales.
- Caveats para producción: checkpoint experimental con 0 descargas y 0 likes; requiere `trust_remote_code=True` y revisión del código remoto del base antes de habilitarlo; los pesos están distribuidos en shards con tensores disjuntos que deben cargarse manualmente; no se documentan cuantizaciones oficiales ni soporte en motores de inferencia habituales.
- La model card advierte explícitamente de revisar la implementación oficial en la revisión fijada del base antes de habilitar código remoto.

## Enlaces
- Hugging Face: https://huggingface.co/PGRG/Ling-3.0-tiny-FinQA-Alpha0.3-step150
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Revisión fijada del base: https://huggingface.co/inclusionAI/Ling-3.0-tiny/tree/9a98e35fe1c9ee255f78dd64771c7ae15a799481
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
