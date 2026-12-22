# Xylolabs/Nemotron-3-Nano-4B-MLX-3bit

## Resumen

Nemotron-3-Nano-4B-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo NVIDIA-Nemotron-3-Nano-4B-BF16, publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería `mlx-lm`. El modelo base es un SLM (small language model) de 4.000 millones de parámetros entrenado desde cero por NVIDIA, diseñado como modelo unificado para tareas de razonamiento y no razonamiento: primero genera una traza de razonamiento y después la respuesta final, con la posibilidad de desactivar esa traza mediante system prompt.

El modelo base emplea una arquitectura híbrida `nemotron_h` compuesta principalmente por capas Mamba-2 y MLP, más solo cuatro capas de atención. Se obtuvo comprimiendo NVIDIA-Nemotron-Nano-9B-v2 con el framework Nemotron Elastic. Esta variante de 3 bits ocupa 1,741 GB en disco (por debajo de 4,5 bits por peso), lo que la hace adecuada para entornos con memoria muy limitada, a costa de una degradación medible frente al BF16 de referencia.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento de NVIDIA en Macs y equipos con poca memoria, con métricas de fidelidad publicadas (KL y top-1 frente al BF16) que permiten evaluar el compromiso entre tamaño y precisión antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida `nemotron_h`: Mamba-2 + MLP + 4 capas de atención |
| Parametros totales | 4B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (MLX, OBS/GPTQ); el autor publica también 4, 6 y 8 bits |
| Idiomas soportados | Inglés (según model card del modelo base) |
| Licencia | NVIDIA Nemotron Open Model License (código `configuration_nemotron_h.py` y `modeling_nemotron_h.py` bajo Apache-2.0) |
| Formato de pesos | safetensors (MLX), repo de 1,8 GB |

## Arquitectura y entrenamiento

El modelo base NVIDIA-Nemotron-3-Nano-4B-BF16 fue entrenado desde cero por NVIDIA (fechas del modelo: diciembre de 2025 a enero de 2026) con datos de preentrenamiento con fecha de corte en septiembre de 2024. Su arquitectura es híbrida: predominan capas Mamba-2 y MLP, con solo cuatro capas de atención, lo que reduce el coste de atención en contextos largos frente a un transformer denso convencional. El modelo se comprimió desde NVIDIA-Nemotron-Nano-9B-v2 mediante el framework Nemotron Elastic (arXiv:2511.16664). El informe técnico de la familia Nemotron-H es arXiv:2504.03624.

Esta variante concreta es una cuantización de 3 bits realizada por Xylolabs con el método OBS/GPTQ sobre los pesos BF16 del modelo base (commit `dfaf35de3e30`), en formato MLX. El autor publica métricas de fidelidad frente al BF16 de referencia en `mlx-lm` sobre WikiText-2 (80x512), chat (37x512) y held-out (40x512), además de una comprobación greedy de 7 preguntas de chat (BF16 obtiene 6/7). No se dispone de información sobre el proceso de RLHF/DPO ni sobre la composición detallada del dataset de entrenamiento en la información proporcionada.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento controlable: genera una traza de razonamiento antes de la respuesta final, desactivable mediante system prompt (con ligera pérdida de precisión en prompts difíciles).
- Modo unificado de razonamiento y no razonamiento en un mismo modelo.
- Capacidad multilingüe limitada al inglés según la model card del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo puede ejecutarse con `mlx_lm.generate` en un Mac con memoria unificada limitada gracias a sus 1,741 GB de pesos en 3 bits, gestionando conversaciones multi-turno sin depender de la nube.
- Razonamiento ligero en dispositivos con poca memoria: para prompts que requieren trazas de razonamiento, el modelo puede activar su modo de razonamiento mediante system prompt y desactivarlo en consultas simples para reducir latencia.
- Prototipado y evaluación de pipelines de generación de texto en MLX: sirve como modelo de referencia de bajo coste para validar integraciones con `mlx-lm` antes de pasar a cuantizaciones de mayor precisión (4, 6 u 8 bits).
- Aplicaciones de chat en inglés en entornos con restricciones de memoria: al estar entrenado y evaluado principalmente en inglés, es adecuado para asistentes y generadores de texto en ese idioma.
- Despliegue en portátiles y equipos de desarrollo: al caber en memoria unificada reducida, permite ejecutar inferencia local para tareas de resumen, reescritura y preguntas y respuestas sin GPU dedicada.
- Generación de texto por lotes en entornos de investigación: el formato MLX y el tamaño reducido facilitan experimentos reproducibles con métricas de fidelidad publicadas frente al BF16.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente al BF16 de referencia en `mlx-lm` (no son benchmarks de tareas estándar como MMLU o HumanEval):

| Cuantización | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 1,741 | 0,092511 | 83,89% | 0,102855 | 85,31% | 0,092186 | 84,03% | 6/7 |
| Xylolabs MLX 4-bit | 2,237 | 0,020118 | 91,87% | 0,021866 | 92,60% | 0,019649 | 91,97% | 6/7 |
| Xylolabs MLX 6-bit | 3,230 | 0,001872 | 97,41% | 0,001837 | 97,96% | 0,001803 | 97,65% | 6/7 |
| Xylolabs MLX 8-bit | 4,223 | 0,000697 | 98,41% | 0,000639 | 98,88% | 0,000662 | 98,55% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos en 3 bits ocupan 1,741 GB; el repo completo mide 1,8 GB. La memoria total necesaria para inferencia (incluida la caché KV y buffers) no está disponible en la información proporcionada.
- GPU recomendadas: el formato es MLX, orientado a Apple Silicon (memoria unificada); no se especifican GPU NVIDIA recomendadas para esta variante.
- Cabe en consumer GPU: no aplica directamente al formato MLX; en Apple Silicon cabe en equipos con memoria unificada reducida, aunque no se detallan modelos concretos.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate --model Xylolabs/Nemotron-3-Nano-4B-MLX-3bit --prompt "Hello"`); vLLM, llama.cpp, Ollama o TGI no están indicados para este formato en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Nemotron-3-Nano-4B MLX 3-bit | 4B | no disponible | MLX safetensors, 1,741 GB | NVIDIA Nemotron Open Model License | Hugging Face (328 descargas) |
| Xylolabs Nemotron-3-Nano-4B MLX 4-bit | 4B | no disponible | MLX safetensors, 2,237 GB | NVIDIA Nemotron Open Model License | Hugging Face |
| Xylolabs Nemotron-3-Nano-4B MLX 8-bit | 4B | no disponible | MLX safetensors, 4,223 GB | NVIDIA Nemotron Open Model License | Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B | no disponible | BF16 safetensors | NVIDIA Nemotron Open Model License | Hugging Face |

La comparativa con modelos de otras familias no está disponible en la información proporcionada. Frente a las otras cuantizaciones del mismo autor, la variante 3-bit reduce el tamaño a 1,741 GB pero con una KL de 0,092511 en WikiText-2 frente a 0,020118 en 4-bit y 0,000697 en 8-bit, y un top-1 de 83,89% frente a 91,87% y 98,41% respectivamente.

## Limitaciones y advertencias

- La cuantización de 3 bits degrada notablemente la fidelidad frente al BF16: top-1 de 83,89% en WikiText-2 y KL de 0,092511, muy superior a la de las variantes 4-bit (0,020118) y 8-bit (0,000697). Está pensada para uso con memoria limitada, no como reemplazo por defecto.
- El modelo base solo soporta inglés según su model card; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación: no hay datos específicos en la información proporcionada, pero es un modelo de 4B con razonamiento opcional; desactivar la traza de razonamiento reduce la precisión en prompts difíciles.
- Licencia NVIDIA Nemotron Open Model License: es necesario revisar sus términos antes de uso comercial; el código de configuración y modelado está bajo Apache-2.0, pero los pesos no.
- El formato MLX limita el despliegue a entornos Apple Silicon con `mlx-lm`; no es directamente compatible con vLLM, llama.cpp u Ollama.
- La longitud de contexto no está disponible en la información proporcionada, por lo que no se puede garantizar el comportamiento en contextos largos.
- El recuento de parámetros de 4B proviene del nombre del modelo base y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-3bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Cuantización MLX 4-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit
- Cuantización MLX 6-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit
- Cuantización MLX 8-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/nemotron-3-nano-4b-mlx-3bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Página de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Nemotron Elastic (arXiv:2511.16664): https://arxiv.org/abs/2511.16664
- Nemotron-H tech report (arXiv:2504.03624): https://arxiv.org/abs/2504.03624
- Datasets de preentrenamiento: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Datasets de postentrenamiento v3: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
