# TensorFold/Inkling-2-Small-TFQ-Compact

## Resumen

Inkling-2-Small-TFQ-Compact es una cuantización del modelo multimodal Inkling 2 Small desarrollado por Thinking Machines Lab, publicada por TensorFold bajo licencia Apache 2.0. Se trata de un checkpoint que acepta texto e imágenes como entrada y genera texto, y que conserva la torre de visión, la cabeza MTP de cinco capas y los pesos originales no-MoE del modelo base. Su propósito es reducir drásticamente el espacio en disco y los requisitos de memoria del modelo original para facilitar su despliegue en entornos con recursos limitados, en particular Apple Silicon.

El checkpoint resultante ocupa 190 GiB frente a los 367 GiB del original, un ahorro de 177 GiB (aproximadamente el 48%). La cuantización aplica una densidad efectiva de 2,5429 bits por peso sobre los pesos MoE, con cobertura de checksum sobre las 48 capas MoE (55.296 tensores). El modelo base cuenta con 6.982.299.648 parámetros totales según los safetensors publicados.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de casi 7.000 millones de parámetros con calidad cercana al original (97,986% de acuerdo top-1 y KL de 0,004314 en texto de modelo) en hardware de consumo con memoria unificada, algo inviable con el checkpoint sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE) en 48 capas y torre de visión; cabeza MTP de cinco capas |
| Parametros totales | 6.982.299.648 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ5 (densidad efectiva de 2,5429 bits por peso en MoE; precisiones por capa de 2,0 a 5,0 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, shards `.tffp5` y codebook (runtime TensorFold) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con mezcla de expertos: 48 capas MoE, una torre de visión para procesar imágenes y una cabeza MTP (multi-token prediction) de cinco capas. La cuantización de TensorFold se aplica exclusivamente sobre los pesos MoE mediante un esquema de codebook con precisiones por capa que van de 2,0 a 5,0 bits, manteniendo intactos los pesos no-MoE, la torre de visión y la cabeza MTP. El resultado es una densidad efectiva de 2,5429 bits por peso sobre el conjunto de los pesos MoE.

La revisión del 1 de diciembre de 2026 sustituye al checkpoint inicial y mejora sustancialmente la fidelidad respecto al modelo original: la divergencia KL de texto de modelo baja de 0,024670 a 0,004314 (reducción del 82,5%) y el acuerdo top-1 sube de 94,928% a 97,986%. La validación incluye checksum sobre las 48 capas MoE y validación del codebook. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto a partir de entradas de texto e imagen (pipeline image-text-to-text).
- Procesamiento de imágenes mediante torre de visión conservada en el checkpoint cuantizado.
- Razonamiento de código: la evaluación reporta KL de 0,003269 sobre 9.639 tokens de razonamiento de código.
- Razonamiento matemático: KL de 0,001402 sobre 16.561 tokens de razonamiento matemático.
- Tool calling / function calling: KL de 0,002220 sobre 5.495 tokens de llamadas a herramientas.
- Conversación multi-turno: KL de 0,008298 sobre 17.516 tokens de chat.
- Predicción multi-token mediante la cabeza MTP de cinco capas.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue local en Apple Silicon: el checkpoint de 190 GiB con densidad de 2,5429 bits por peso está pensado para ejecutarse en equipos con memoria unificada grande, permitiendo usar un modelo multimodal de casi 7.000 millones de parámetros sin infraestructura de centro de datos.
- Asistentes conversacionales con contexto visual: gracias a la torre de visión conservada, el modelo puede responder preguntas sobre imágenes en conversaciones multi-turno, con una fidelidad de chat medida en KL de 0,008298.
- Automatización de soporte técnico con herramientas: el soporte de tool calling (KL de 0,002220) permite integrar el modelo en flujos que consultan APIs o bases de datos para resolver incidencias.
- Generación y revisión de código en local: el bajo KL en razonamiento de código (0,003269) lo hace adecuado para asistentes de programación que operan sin conexión a servicios en la nube.
- Tutoría matemática interactiva: el KL de 0,001402 en razonamiento matemático respalda su uso en explicaciones paso a paso de problemas.
- Prototipado de pipelines multimodales: al mantener el formato safetensors junto con los shards `.tffp5` y el codebook, permite experimentar con entradas imagen-texto en entornos de investigación con recursos acotados.
- Evaluación de técnicas de cuantización: el propio checkpoint sirve como referencia para estudiar el impacto de esquemas de 2 a 5 bits sobre un modelo MoE multimodal, con métricas de KL y acuerdo top-1 publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de fidelidad de la cuantización frente al checkpoint original:

| Metrica | Compact inicial | Compact v2 |
|---|---:|---:|
| Bits efectivos por peso (MoE) | 2,536 | 2,5429 |
| KL texto de modelo | 0,024670 | 0,004314 |
| KL chat (17.516 tokens) | 0,036802 | 0,008298 |
| KL tool-call (5.495 tokens) | 0,007375 | 0,002220 |
| KL razonamiento de código (9.639 tokens) | 0,029266 | 0,003269 |
| KL razonamiento matemático (16.561 tokens) | 0,014903 | 0,001402 |
| Acuerdo top-1 texto de modelo | 94,928% | 97,986% |
| Stop flips / stop flips confiados | 9 / 6 | 2 / 0 |
| KL todos los tokens (97.715 tokens) | 0,053753 | 0,018895 |

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 190 GiB en disco; se requiere memoria unificada o VRAM adicional para el runtime, la caché KV y las entradas de imagen.
- GPU recomendadas: no disponible de forma explícita; el modelo está etiquetado para Apple Silicon y requiere un build de TensorFold con soporte de Inkling 2 Small y TFQ5.
- Cabe en GPU de consumo: no en GPUs convencionales de 24 GB; requiere equipos con memoria unificada muy grande (Apple Silicon de gama alta) o aceleradores con suficiente VRAM.
- Opciones de despliegue: runtime TensorFold con soporte TFQ5; deben mantenerse juntos los shards `.tffp5`, el codebook, los archivos safetensors y los assets de tokenizer y configuración.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Small-TFQ-Compact | 6.982.299.648 | no disponible | Apache 2.0 | safetensors + `.tffp5` | 190 GiB, 2,5429 bits/peso MoE |
| Inkling-2-Small (base) | no disponible | no disponible | no disponible | safetensors | 367 GiB, sin cuantizar |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad: aunque el acuerdo top-1 es del 97,986%, persiste una divergencia KL de 0,004314 en texto de modelo y de 0,018895 sobre todos los tokens.
- El checkpoint requiere un runtime específico (TensorFold con soporte Inkling 2 Small y TFQ5); no es directamente compatible con vLLM, llama.cpp u Ollama sin conversión.
- La revisión del 1 de diciembre de 2026 sustituye al checkpoint inicial; mezclar shards de revisiones distintas puede producir corrupción, por lo que debe usarse un directorio limpio.
- El tamaño de 190 GiB limita el despliegue a equipos con memoria unificada o VRAM muy elevada; no cabe en GPUs de consumo convencionales.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base fue desarrollado por Thinking Machines Lab y conviene verificar sus términos adicionales.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que la calidad absoluta del modelo no puede contrastarse con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/Inkling-2-Small-TFQ-Compact
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Licencia: https://huggingface.co/TensorFold/Inkling-2-Small-TFQ-Compact/blob/main/LICENSE
