# Xylolabs/TML-d24-varloop-research-MLX

## Resumen

TML-d24-varloop-research MLX es la exportación cuantizada en formato MLX del modelo base thinkingmachines/TML-d24-varloop-research, publicada por Xylolabs. Se trata de una variante optimizada para ejecución en Apple Silicon mediante la librería `mlx-lm`, diseñada para inferencia local de un modelo multimodal (imagen y texto) con arquitectura de mezcla de expertos (MoE) y mecanismo de bucle recurrente identificado en el repositorio como `inkling2_loop`.

El modelo ocupa 18,09 GB en disco e incluye la torre de visión, lo que permite procesar entradas imagen-texto. Según la model card del autor, la versión cuantizada (NVFP4/MXFP8 más 8-bit) mantiene un acuerdo top-1 del 97,5% frente al modelo en BF16 en predicciones de siguiente token sobre textos no vistos, con una divergencia KL de 0,0029 en WikiText-2 respectivamente. Es relevante para desarrolladores que trabajan en equipos Apple y necesitan desplegar modelos MoE multimodales de escala grande sin depender de GPUs CUDA.

El modelo se distribuye bajo licencia Apache-2.0 con la política de uso aceptable de Thinking Machines como restricción adicional, y solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle recurrente (`inkling2_loop`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (NVFP4/MXFP8 + 8-bit en la exportación MLX) |
| Idiomas soportados | en |
| Licencia | Apache-2.0, sujeta a la Model Acceptable Use Policy de Thinking Machines |
| Formato de pesos | safetensors MLX (biblioteca `mlx`) |

El tamaño del repositorio es de 18,1 GB. El recuento de parámetros aparece marcado como no verificado en los metadatos de Hugging Face, por lo que no se infiere tamaño de pesos ni VRAM a partir de él.

## Arquitectura y entrenamiento

La información disponible indica que el modelo base emplea una arquitectura MoE con un componente denominado `inkling2_loop`, que corresponde a un mecanismo de bucle recurrente (iteración sobre capas o estados ocultos dentro del grafo de cómputo). La exportación mantiene esa topología intacta y añade la torre de visión para tareas de image-text-to-text. No se especifican en la documentación disponible el número total de parámetros, el número de expertos, el ratio de activación ni el número de capas o iteraciones del bucle.

Tampoco se detallan en la información proporcionada los datos de entrenamiento (número de tokens, composición del corpus, técnicas de alineación como RLHF o DPO). La única información técnica de rendimiento es la comparación de fidelidad de la cuantización frente al modelo BF16 de referencia, evaluada sobre WikiText-2, un conjunto de chat y un conjunto de texto reservado, midiendo divergencia KL y tasa de acuerdo top-1.

## Capacidades

- Generación de texto en inglés con arquitectura MoE recurrente.
- Entrada multimodal imagen-texto (pipeline declarado `image-text-to-text`).
- Conversación multi-turno (etiqueta `conversational`).
- Cuantización 4-bit funcional con fidelidad del 97,5% en top-1 frente a BF16.
- Integración con `mlx-lm` mediante soporte del bucle Inkling-2.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación.
- Capacidades multilingües: limitadas al inglés según los metadatos.

## Casos de uso

- Asistente local en macOS para desarrollo y pruebas: ejecución mediante `mlx_lm.generate` en equipos Apple Silicon con memoria unificada de 24 GB o superior, aprovechando la integración nativa de MLX con Apple Metal.
- Análisis de documentos con imágenes en pipelines offline: el modelo acepta entrada de imagen y texto, adecuado para clasificación o resumen de capturas, diagramas o documentos escaneados sin enviar datos a la nube.
- Prototipado de investigación sobre arquitecturas recurrentes MoE: al conservar el nombre `inkling2_loop` y la torre de visión, permite reproducir evaluación de fidelidad frente a BF16 con métricas KL y top-1 incluidas en el repositorio.
- Evaluación de cuantización en investigación: los archivos `accuracy-by-size.csv` y `BENCHMARKS.md` permiten comparar variantes de cuantización y servir de referencia para estudiar el impacto de NVFP4/MXFP8 + 8-bit en modelos MoE.
- Aplicaciones conversacionales internas en inglés: agentes de chat con hasta varios turnos sobre corpus internos, siempre que el hardware sea Apple Silicon y la latencia lo permita.
- Despliegue en entornos sin CUDA: alternativa cuando no hay acceso a GPUs NVIDIA y se requiere inferencia local de un modelo MoE multimodal bajo licencia permisiva.

## Benchmarks y rendimiento

La única tabla publicada corresponde a la comparación de fidelidad de la cuantización frente al modelo BF16 de referencia:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 Top-1 | Chat KL | Chat Top-1 | Held-out KL | Held-out Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX (NVFP4/MXFP8 + 8-bit) | 18,09 | 0,0033 | 97,4% | 0,0196 | 96,7% | 0,0029 | 97,5% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: al menos 18,09 GB de pesos más la caché KV y activaciones. Con memoria unificada de 24 GB el modelo entra justo; se recomienda 32 GB o más para margen.
- GPU recomendada: equipos Apple Silicon (M-series). No se distribuye en formato compatible con CUDA (no hay GGUF ni safetensors genéricos descritos).
- Compatibilidad con GPU de consumo: sí, en Apple Silicon con memoria unificada suficiente; no apto para GPUs NVIDIA de consumo sin conversión adicional.
- Opciones de despliegue: `mlx-lm` (versión con soporte de Inkling-2 loop, commit `0c4c99192230f1943dd468d297f0b8a64ae7b7c2`), según el ejemplo de la model card: `mlx_lm.generate --model Xylolabs/TML-d24-varloop-research-MLX --prompt '...'`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye conjuntos de referencia ni alternativas comparables de forma explícita.

## Limitaciones y advertencias

- Solo inglés: la etiqueta de idioma es exclusivamente `en`; no hay evidencia de capacidad multilingüe.
- Licencia Apache-2.0 condicionada por la Model Acceptable Use Policy de Thinking Machines, con `NOTICE` y `LICENSE` adicionales en el repositorio. Verificar los términos antes de uso comercial.
- El recuento de parámetros está marcado como no verificado en Hugging Face; no se debe inferir el tamaño del modelo a partir de los campos de metadatos ni del tamaño del archivo de pesos.
- La métrica de fidelidad frente a BF16 es del 97,5% en top-1, lo que implica hasta un 2,5% de divergencia en la siguiente elección de token frente al modelo no cuantizado; en tareas sensibles puede requerirse verificación contra el original.
- Riesgo de alucinación no cuantificado: no se publican evaluaciones de veracidad ni de sesgos.
- La longitud de contexto no está documentada; planificar aplicaciones sin asumir ventanas largas.
- Requiere Apple Silicon y `mlx-lm` con la versión específica del pull request 2086; no se ha validado en otros runtimes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/TML-d24-varloop-research-MLX
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/tml-d24-varloop-research-mlx/
- Pull request de soporte Inkling-2 en `mlx-lm`: https://github.com/ml-explore/mlx-lm/pull/2086
- Repositorio de herramientas de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Política de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
- Documentación de benchmarks del modelo: https://huggingface.co/Xylolabs/TML-d24-varloop-research-MLX/resolve/main/BENCHMARKS.md
