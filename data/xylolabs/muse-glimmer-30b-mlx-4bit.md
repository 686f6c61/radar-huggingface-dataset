# Xylolabs/Muse-Glimmer-30B-MLX-4bit

## Resumen

Muse-Glimmer-30B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo base meta-models/Muse-Glimmer-30B, publicada por Xylolabs el 4 de diciembre de 2026 y actualizada el 30 de diciembre de 2026. Su propósito es permitir la ejecución del modelo de 30 000 millones de parámetros en Apple Silicon mediante mlx-lm, reduciendo el tamaño del repositorio a 16,1 GB frente a los 29,6 GB de la variante de 8 bits del mismo autor.

La cuantización emplea una mezcla de precisión de 4, 6 y 8 bits con cuantización afín y grupo de tamaño 64, manteniendo normas, escalas y sesgos en BF16. El modelo resuelve el problema de desplegar un modelo conversacional de gran tamaño en hardware de consumo de Apple con pérdida de calidad controlada: la divergencia KL media frente a la referencia BF16 es de 0,01938 en WikiText-2 y la coincidencia top-1 del 94,56 %. No se dispone de datos sobre arquitectura, contexto, idiomas ni composición del entrenamiento más allá de lo indicado en la ficha.

El modelo es relevante ahora porque combina licencia Apache 2.0, pesos en safetensors y soporte nativo en mlx-lm, lo que facilita su integración en flujos de trabajo locales en macOS sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base meta-models/Muse-Glimmer-30B) |
| Parametros totales | 30B nominales segun el nombre del modelo; recuento sin verificar |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit, 6-bit y 8-bit mixtos (cuantizacion afín, grupo g=64, normas/escalas/sesgos en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Muse-Glimmer-30B (tipo de transformer, si es MoE o denso, número de capas, mecanismos de atención) ni sobre los datos de entrenamiento (tokens, composición del dataset, RLHF o DPO). La model card de esta cuantización no aporta estos datos.

La innovación técnica documentada se limita al proceso de cuantización: Xylolabs aplica una cuantización mixta de 4, 6 y 8 bits con cuantización afín y grupo de tamaño 64, preservando normas, escalas y sesgos en BF16 para reducir la degradación. La model card reporta métricas de fidelidad frente a la referencia BF16: divergencia KL media de 0,01938 y coincidencia top-1 del 94,56 % en WikiText-2, y 0,01977 y 94,45 % respectivamente en prosa reservada. Para comparar, la variante de 8 bits obtiene 0,00115 y 98,63 % en WikiText-2.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Integración con mlx-lm para inferencia local en Apple Silicon mediante el comando `mlx_lm.generate`.
- Compatibilidad con flujos de agentes de codificación, según el "slowstart" incluido en la model card.
- No se documentan capacidades específicas de razonamiento, matemáticas, tool calling, visión, audio ni multilingüismo; el modelo base es de tipo text-generation.

## Casos de uso

- Ejecución local de un modelo de 30B en un Mac con Apple Silicon: la cuantización de 4 bits permite cargar el modelo en 16,1 GB de memoria unificada, lo que lo hace viable en equipos con 32 GB o más mediante mlx-lm.
- Prototipado de asistentes conversacionales sin conexión: el modelo se ejecuta con `mlx_lm.generate` y no requiere enviar datos a servicios externos, adecuado para entornos con requisitos de privacidad.
- Integración en agentes de codificación locales: la model card incluye instrucciones para que un agente de codificación ejecute el modelo en mlx-lm, por lo que puede servir como motor en flujos de desarrollo asistido en macOS.
- Evaluación comparativa de cuantizaciones: la disponibilidad de una variante de 8 bits del mismo autor permite medir el compromiso entre tamaño (16,07 GB frente a 29,6 GB) y calidad (KL 0,01938 frente a 0,00115) antes de elegir una para producción.
- Generación de texto en lote sobre corpus: con 718 descargas y soporte de mlx-lm, puede emplearse para tareas de continuación o resumen de texto en local, aunque no se documentan capacidades específicas.
- Despliegue en investigación académica: el formato safetensors y la licencia Apache 2.0 facilitan el uso en experimentos reproducibles sobre hardware de consumo Apple.

## Benchmarks y rendimiento

| Modelo | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 16,07 GB | 0,01938 | 94,56 % | 0,01977 | 94,45 % |
| Xylolabs MLX 8-bit | 29,6 GB | 0,00115 | 98,63 % | 0,00116 | 98,68 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores miden únicamente la fidelidad de la cuantización frente a la referencia BF16.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 16,07 GB de pesos según la model card; se requiere memoria adicional para caché de contexto y activaciones, por lo que se recomienda al menos 24-32 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: exclusivamente Apple Silicon con soporte MLX (series M1 a M4 y equivalentes); no se documenta soporte para GPU NVIDIA.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`) y el repositorio ml-explore/mlx-lm; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Formato GGUF: no disponible; los pesos son safetensors para MLX, no compatibles directamente con llama.cpp.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (KL WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Muse-Glimmer-30B-MLX-4bit | 30B nominales | no disponible | 0,01938 | apache-2.0 | Hugging Face, 718 descargas |
| Xylolabs/Muse-Glimmer-30B-MLX-8bit | 30B nominales | no disponible | 0,00115 | apache-2.0 | Hugging Face |
| meta-models/Muse-Glimmer-30B | 30B nominales | no disponible | referencia BF16 | no disponible | Hugging Face |

No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 4 bits introduce una degradación medible: la coincidencia top-1 cae al 94,56 % frente al 98,63 % de la variante de 8 bits, y la KL aumenta unas 17 veces.
- El recuento de parámetros de 30B es nominal y no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- No se dispone de información sobre sesgos, riesgo de alucinación, longitud de contexto efectiva ni idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero se aplica al artefacto de cuantización; las condiciones del modelo base meta-models/Muse-Glimmer-30B no están documentadas en la información disponible.
- El formato MLX y safetensors limita el despliegue a entornos Apple Silicon con mlx-lm; no es directamente utilizable en infraestructura NVIDIA ni con llama.cpp.
- No se documentan métodos de alineación (RLHF, DPO) ni evaluación de seguridad en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Variante de 8 bits: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-8bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-30b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
