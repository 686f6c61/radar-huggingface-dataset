# Xylolabs/Qwen3.5-4B-Base-GGUF

## Resumen

Xylolabs/Qwen3.5-4B-Base-GGUF es una cuantización en formato GGUF del modelo Qwen/Qwen3.5-4B-Base, publicada por Xylolabs para su uso con llama.cpp. El modelo subyacente es un modelo base (pre-entrenado, sin ajuste conversacional completo) de 4.326.350.848 parámetros desarrollado por el equipo Qwen, con una arquitectura híbrida que combina Gated DeltaNet (atención lineal) con atención completa y capas de mezcla dispersa (MoE), además de un codificador de visión.

La relevancia principal de esta publicación es práctica: ofrece pesos cuantizados en GGUF (incluido Q4_K_M de 2,719 GB) junto con proyectores multimodales cuantizados en Q8_0 y BF16, lo que permite ejecutar un modelo de 4B con ventana de contexto nativa de 262.144 tokens (extensible hasta 1.010.000) en GPUs de 6 GB o más y en Macs con Apple Silicon, con hasta 32K de contexto según la model card.

La cuantización se presenta con métricas de fidelidad respecto a los pesos BF16 originales (KL divergencia y acuerdo top-1 sobre WikiText-2), lo que facilita evaluar la pérdida de calidad antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de visión; híbrido Gated DeltaNet + Gated Attention con FFN y capas MoE dispersas |
| Parametros totales | 4.326.350.848 (~4B) |
| Parametros activos | No disponible (la model card indica MoE disperso, sin cifra de parámetros activos) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | GGUF: Q4_K_M (2,719 GB); proyectores de visión en Q8_0 y BF16 |
| Idiomas soportados | Inglés y coreano según metadatos del repo; la model card upstream declara cobertura de 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales en safetensors/Transformers en el repo base |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B-Base emplea una arquitectura híbrida: un layout de 8 bloques de la forma 3 × (Gated DeltaNet → FFN) seguido de 1 × (Gated Attention → FFN), con dimensión oculta de 2560, 32 capas, dimensión intermedia de 9216 y embedding de tokens de 248.320 (con LM head atado al embedding). Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; Gated Attention usa 16 cabezas para Q y 4 para KV con dimensión de cabeza 256 y RoPE de dimensión 64. Incluye Multi-Token Prediction (MTP) entrenado en múltiples pasos.

El entrenamiento combina pre-entrenamiento y post-entrenamiento con fusión temprana de tokens multimodales (visión-lenguaje unificada) y aprendizaje por refuerzo escalado a entornos con millones de agentes. La model card upstream indica que la etapa de pre-entrenamiento y post-entrenamiento alcanza una eficiencia multimodal cercana al 100 % respecto al entrenamiento solo de texto. No se especifican el número de tokens de entrenamiento ni la composición exacta del dataset. La cuantización de Xylolabs se reconstruyó con OBS/GPTQ por bloques (changelog de 2026-12-06).

## Capacidades

- Generación de texto autoregresiva en modo continuación (modelo base, no ajustado para chat directo).
- Razonamiento, código, matemáticas y comprensión visual según las capacidades declaradas del modelo base Qwen3.5.
- Entrada multimodal: el repo incluye proyectores de visión (mmproj Q8_0 y BF16) para usar con `llama-mtmd-cli`.
- Soporte de tokens de control (`<|im_start|>`, `<|im_end|>`) entrenados para facilitar LoRA/PEFT con la plantilla oficial de chat.
- Capacidades multilingües: la model card upstream declara 201 idiomas y dialectos; los metadatos del repo GGUF listan inglés y coreano.
- Multi-Token Prediction (MTP) entrenado en el modelo base.
- No se declara soporte explícito de tool calling ni de modo thinking en la información disponible.

## Casos de uso

- Continuación de texto y experimentos de in-context learning: el modelo es base, por lo que su uso natural es completar prefijos (`llama-completion -f prompt.txt -no-cnv`) para investigación y prototipado.
- Fine-tuning con LoRA/PEFT: los tokens de control entrenados permiten adaptar el modelo a tareas de chat sin reentrenar embeddings, útil para dominios específicos con presupuesto reducido.
- Procesamiento de documentos largos: con 262.144 tokens de contexto nativo, puede analizar contratos, informes o bases de código extensas en una sola pasada.
- Descripción y análisis de imágenes: usando el proyector mmproj con `llama-mtmd-cli`, se puede integrar en pipelines de etiquetado de imágenes o extracción de información visual.
- Despliegue en hardware modesto: el Q4_K_M de 2,7 GB cabe en GPUs de 6 GB y Macs Apple Silicon, lo que permite servir el modelo en estaciones de trabajo o edge para prototipos internos.
- Evaluación de cuantizaciones: las métricas KL y top-1 frente a BF16 permiten decidir si Q4_K_M es suficiente para una tarea concreta antes de invertir en hardware mayor.
- Generación de código asistida en local: el modelo base puede completar código en editores o scripts de generación por lotes sin depender de APIs externas.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización publicadas por Xylolabs (WikiText-2 frente a pesos GGUF BF16 del modelo):

| Cuantización | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M | 2.719 GB | 0.013224 | 94.353% | 0.014679 | 93.912% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~2,7 GB para Q4_K_M más ~0,37 GB del proyector Q8_0; en torno a 3,1 GB en total para multimodal.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM; también Macs con Apple Silicon.
- Cabe en GPU de consumo: sí, en tarjetas de 6 GB o superiores (por ejemplo, RTX 3060 6 GB y modelos superiores).
- Opciones de despliegue: llama.cpp (versión b12343 o posterior), `llama-completion` para texto, `llama-mtmd-cli` para multimodal; el repo base es compatible con Transformers, vLLM y SGLang.
- Contexto práctico: hasta 32K tokens según la model card de Xylolabs; el modelo base soporta 262.144 nativos y hasta 1.010.000 extendidos, pero el consumo de memoria crece con el contexto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-GGUF | ~4,3B | 262.144 nativos (extensible a 1.010.000) | Apache 2.0 | GGUF en HF, llama.cpp |
| Qwen/Qwen3.5-4B-Base | ~4,3B | 262.144 nativos (extensible a 1.010.000) | Apache 2.0 | Transformers, vLLM, SGLang |
| Qwen3-VL (versiones previas) | No disponible | No disponible | No disponible | No disponible |

La model card upstream indica que Qwen3.5 supera a Qwen3-VL en benchmarks de razonamiento, código, agentes y comprensión visual, pero no se ofrecen cifras concretas en la información disponible. No se dispone de datos de otros modelos comparables de 4B en el mismo formato GGUF.

## Limitaciones y advertencias

- Es un modelo base: no está ajustado para interacción directa en chat; su uso previsto es fine-tuning, in-context learning e investigación.
- Riesgo de alucinación inherente a modelos pre-entrenados sin post-entrenamiento conversacional completo.
- Los metadatos del repo GGUF solo listan inglés y coreano, aunque la model card upstream declara 201 idiomas; la cobertura real en castellano no está verificada en esta publicación.
- La cuantización Q4_K_M introduce una pérdida medible (KL 0.013224, top-1 94.353% en WikiText-2); para tareas sensibles conviene evaluar variantes de mayor precisión.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base original.
- El contexto práctico en esta cuantización se limita a 32K según la model card de Xylolabs; usar contextos mayores exige más memoria y puede degradar la calidad.
- No se declara soporte de tool calling ni de modo thinking en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Model card upstream (commit): https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/1001bb4d826a52d1f399e183466143f4da7b741b/README.md
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-gguf/
- llama.cpp (release b12343): https://github.com/ggml-org/llama.cpp/releases/tag/b12343
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
