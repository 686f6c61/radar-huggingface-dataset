# Xylolabs/gemma-4-12B-it-MLX-6bit

## Resumen

Gemma-4-12B-it-MLX-6bit es una cuantización de 6 bits del modelo instructivo google/gemma-4-12B-it, publicada por Xylolabs y empaquetada en formato MLX para su uso con la librería `mlx-lm` en hardware Apple Silicon. El modelo base es un transformer de la familia Gemma 4 de Google, ajustado para instrucciones, con 12.000 millones de parámetros según la nomenclatura del repositorio. La cuantización se ha realizado con el método OBS (Optimal Brain Surgeon), una técnica de cuantización post-entrenamiento que minimiza el error de reconstrucción capa a capa.

El interés de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de 12B en equipos con memoria unificada de 16 GB, un segmento de hardware muy extendido entre desarrolladores que trabajan en macOS. El repositorio ocupa 9,7 GB y el autor reporta una retención de top-1 del 81,55% en WikiText-2 y del 87,77% en datos de chat frente al modelo en BF16, con una verificación de respuestas correctas de 7/7 en su conjunto de prueba.

La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque conviene verificar las condiciones del modelo base original de Google. No se dispone de información sobre idiomas soportados ni sobre la composición del dataset de entrenamiento en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, según el identificador `gemma4_unified`); detalles internos no disponibles |
| Parametros totales | 12B (según nomenclatura del modelo base, no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits (esta variante); el autor publica también 8 bits y 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (`mlx`, cuantizado) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-12B-it, un transformer de la familia Gemma 4 de Google ajustado para seguir instrucciones. La información disponible no detalla el número de capas, la dimensión oculta, el mecanismo de atención ni la composición del dataset de preentrenamiento o del ajuste por instrucciones. Tampoco se especifica si se emplearon técnicas de RLHF, DPO u otras etapas de alineación posteriores al preentrenamiento.

La innovación técnica de esta publicación concreta es la cuantización con OBS (Optimal Brain Surgeon) aplicada sobre los pesos del modelo base para producir pesos MLX de 6 bits. El autor reporta métricas de fidelidad frente a BF16 medidas en un NVIDIA H200 con `mlx-lm`: divergencia KL media de 0,366525, KL en WikiText-2 de 0,345125 con top-1 del 81,55%, KL en chat de 0,354841 con top-1 del 87,77% y KL en texto reservado de 0,399610 con top-1 del 80,80%. La verificación de respuestas fue de 7/7. El repositorio incluye los archivos BENCHMARKS.md y accuracy-by-size.csv con el detalle completo.

## Capacidades

- Generación de texto conversacional y respuesta a instrucciones, al ser una variante instructiva del modelo base.
- Razonamiento y conocimiento general, heredados del modelo Gemma 4 de 12B, aunque sin datos específicos publicados en esta ficha.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.
- Ejecución nativa en Apple Silicon mediante `mlx-lm` versión 0.32.2 o superior.

## Casos de uso

- Asistente conversacional local en Mac: con 9,676 GB de pesos, el modelo cabe en equipos con 16 GB de memoria unificada, lo que permite desplegar un asistente de chat privado sin conexión a servicios externos.
- Prototipado rápido en macOS: desarrolladores que trabajan en MacBook Pro o Mac mini pueden iterar sobre prompts y flujos conversacionales usando `mlx_lm.generate` sin necesidad de GPU dedicada.
- Generación de texto y redacción asistida en local: adecuado para tareas de resumen, reescritura y generación de borradores donde la privacidad de los datos es prioritaria.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de KL y top-1 frente a BF16, lo que lo convierte en un punto de partida útil para estudiar el impacto de la cuantización de 6 bits en la calidad de salida.
- Docencia e investigación en eficiencia de modelos: permite reproducir experimentos de cuantización OBS sobre un modelo de 12B en hardware de consumo.
- Integración en pipelines de generación de texto en entornos Apple: mediante la librería `mlx-lm` se puede invocar el modelo desde scripts Python para tareas batch de generación.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente al modelo en BF16, medidas en un NVIDIA H200 con `mlx-lm`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Variante | Tamano | KL media | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Verificacion |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 12,652 GB | 0,259865 | 0,275856 | 83,87% | 0,252771 | 90,18% | 0,250968 | 84,63% | 7/7 |
| MLX 6-bit | 9,676 GB | 0,366525 | 0,345125 | 81,55% | 0,354841 | 87,77% | 0,399610 | 80,80% | 7/7 |
| MLX 4-bit | 6,896 GB | 0,877634 | 0,993346 | 64,79% | 0,832602 | 74,72% | 0,806955 | 66,82% | 6/7 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9,676 GB de pesos en 6 bits; el autor recomienda 16 GB de memoria unificada para esta variante.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (MacBook Pro, Mac mini, Mac Studio). Las métricas del autor se midieron en un NVIDIA H200, pero el formato MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: sí, en equipos Apple con 16 GB de memoria unificada; para 8 bits se recomiendan 24 GB o más.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2), con el comando `mlx_lm.generate`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-MLX-6bit | 12B (no verificado) | No disponible | 6 bits (MLX) | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-12B-it-MLX-8bit | 12B (no verificado) | No disponible | 8 bits (MLX) | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-12B-it-MLX-4bit | 12B (no verificado) | No disponible | 4 bits (MLX) | Apache 2.0 | Hugging Face |
| google/gemma-4-12B-it (BF16) | 12B (no verificado) | No disponible | BF16 | Apache 2.0 (según autor) | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización de 6 bits introduce pérdida de fidelidad frente a BF16: KL media de 0,366525 y top-1 del 81,55% en WikiText-2, lo que puede afectar a tareas sensibles a la precisión.
- El recuento de parámetros (12B) no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él; el tamaño real del repositorio es de 9,7 GB.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas específicas del modelo base ni de esta cuantización.
- La licencia declarada es Apache 2.0, pero conviene verificar las condiciones del modelo base google/gemma-4-12B-it antes de uso comercial, ya que el autor remite a la licencia upstream.
- El formato MLX está orientado a Apple Silicon; no es directamente compatible con vLLM, TGI o llama.cpp sin conversión.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.
- El modelo tiene 80 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-4bit
- Repositorio del método de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
