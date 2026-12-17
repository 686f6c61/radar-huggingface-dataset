# Xylolabs/Ministral-3-14B-Instruct-2512-GGUF

## Resumen

Ministral-3-14B-Instruct-2512-GGUF es la versión cuantizada en formato GGUF del modelo Mistral-3-14B-Instruct-2512-BF16, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. Se trata de un modelo de lenguaje de tipo texto únicamente, orientado a generación de texto conversacional, con 13.506.073.600 parámetros de pesos completos y un tamaño de repositorio de 7,4 GB, lo que permite ejecutarlo en GPUs de 24 GB o superiores y en Macs con Apple Silicon.

La relevancia de esta ficha radica en que ofrece una alternativa práctica de despliegue local del modelo base de Mistral AI, con cuantización IQ4_XS generada mediante imatrix y métricas de fidelidad respecto al BF16 original (KL de WikiText-2 de 0,011683 y top-1 del 94,529 %). El modelo está licenciado bajo Apache 2.0 y soporta los idiomas inglés y coreano, según los metadatos de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Mistral, familia Ministral 3) |
| Parametros totales | 13.506.073.600 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | hasta 64K según la model card (con IQ4_XS-imat en 24 GB+) |
| Tipos de cuantizacion | IQ4_XS-imat (y otros quants GGUF listados en BENCHMARKS.md) |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la información proporcionada. Los metadatos indican que pertenece a la familia Ministral 3 y que el modelo base es mistralai/Ministral-3-14B-Instruct-2512-BF16, pero no se especifican detalles como tipo de atención, número de capas, datos de entrenamiento, número de tokens ni si hubo RLHF o DPO.

La innovación destacable de esta publicación es el proceso de cuantización: Xylolabs convirtió los pesos BF16 a GGUF y aplicó cuantización con matriz de importancia (imatrix), con un sidecar `Ministral-3-14B-Instruct-2512.imatrix` de 14,84 MB. La model card reporta métricas de fidelidad frente al BF16 original para el quant IQ4_XS-imat: KL de 0,011683 y top-1 del 94,529 % en WikiText-2, y KL de 0,011220 y top-1 del 94,784 % en held-out.

## Capacidades

- Generación de texto conversacional en inglés y coreano.
- Modelo text-only: no incluye visión, audio ni otras modalidades.
- Compatible con llama.cpp (`llama-cli` y `llama-server`) con flag `--jinja` para plantillas de chat.
- Soporte de contexto extendido hasta 64K tokens en configuraciones de 24 GB o más.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes o modo de razonamiento explícito.

## Casos de uso

- Asistencia conversacional local en inglés: el modelo puede gestionar diálogos multi-turno mediante `llama-server` con la plantilla Jinja activada, adecuado para entornos donde no se quiere depender de APIs externas.
- Despliegue en estaciones de trabajo con GPU de 24 GB: con el quant IQ4_XS-imat (7,4 GB) se puede servir el modelo con contexto de hasta 64K, útil para resúmenes y análisis de documentos largos.
- Ejecución en Macs con Apple Silicon: el formato GGUF con soporte Metal permite inferencia local en portátiles y equipos de sobremesa Apple sin GPU dedicada.
- Procesamiento de texto en coreano: el soporte declarado de `ko` permite tareas de generación y conversación en ese idioma, aunque no se detalla el nivel de calidad.
- Integración en pipelines de CI/CD para generación de texto: al ser un GGUF ligero y con licencia Apache 2.0, puede empaquetarse en contenedores y ejecutarse en CPU para tareas de generación de documentación o resúmenes.
- Evaluación comparativa de cuantizaciones: el repositorio incluye BENCHMARKS.md con métricas KL y top-1 frente a BF16, útil para investigadores que quieran medir el impacto de la cuantización en sus propias tareas.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad de la cuantización frente al BF16 original, no benchmarks de tareas:

| Quant | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs IQ4_XS-imat | 7,411 GB | 0,011683 | 94,529 % | 0,011220 | 94,784 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7,4 GB para el quant IQ4_XS-imat, más overhead de contexto KV; la model card indica que cabe en GPUs de 24 GB o más con contexto de hasta 64K.
- GPU recomendadas: cualquier GPU con 24 GB o más (por ejemplo, RTX 4090, A100, H100) según la indicación de la model card; también Macs con Apple Silicon.
- Cabe en GPU consumer: sí, en GPUs de 24 GB como la RTX 4090; no se especifica comportamiento en GPUs de 8-16 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) en CUDA, Metal o CPU; requiere la versión `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas (parámetros, contexto, rendimiento o licencia de modelos comparables). La model card menciona "rivals" en BENCHMARKS.md, pero no se incluyen sus datos en la información disponible.

## Limitaciones y advertencias

- Modelo text-only: no soporta entrada de imágenes, audio ni otras modalidades.
- Idiomas limitados a inglés y coreano según los metadatos; no se declara soporte de español.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento; no asumir su disponibilidad en producción.
- Riesgo de alucinación: no se reportan evaluaciones de fiabilidad factual en la información disponible.
- La cuantización IQ4_XS introduce una pérdida de fidelidad frente al BF16 (KL de ~0,0117 en WikiText-2); para tareas sensibles a precisión conviene validar con el modelo base.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar el LICENSE incluido y las condiciones del modelo base de Mistral AI.
- Requiere una versión específica o posterior de llama.cpp (`cd959bae99ff4bed22bef2604f45241c09bbb8c8`); versiones antiguas pueden no cargar correctamente el GGUF o la plantilla Jinja.
- El repositorio tiene 0 likes y 3177 descargas en el momento de la consulta; es una publicación de terceros, no oficial de Mistral AI.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-GGUF/blob/main/BENCHMARKS.md
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
