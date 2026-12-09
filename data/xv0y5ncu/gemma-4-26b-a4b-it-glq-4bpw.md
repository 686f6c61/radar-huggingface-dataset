# xv0y5ncu/gemma-4-26B-A4B-it-GLQ-4bpw

## Resumen

GLQ 4bpw es una cuantización de 4 bits por peso del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, publicada por el usuario `xv0y5ncu`. Emplea una metodología propia denominada GLQ, que combina un codebook basado en el retículo E8, una transformada de Hadamard aleatorizada (RHT) y cuantización LDLQ, con kernels CUDA fusionados que descomprimen los pesos al vuelo. El resultado es un checkpoint de aproximadamente 15 GB frente a los ~50 GB del modelo base en bfloat16, es decir, un tercio del tamaño.

El modelo base es un transformer multimodal de tipo mixture-of-experts (el sufijo A4B indica aproximadamente 4 mil millones de parámetros activos por token), orientado a tareas de image-text-to-text y con modo de razonamiento (thinking). La cuantización solo afecta al decodificador de texto: las torres de visión y audio se mantienen en su precisión nativa. La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo multimodal de gran tamaño en hardware mucho más modesto; por otro, la propia model card documenta con detalle las diferencias de fidelidad frente al base en bf16, incluyendo una caída medible en problemas de matemáticas más difíciles.

El autor marca este checkpoint como reemplazado por una versión posterior basada en codebook trellis (TCQ), recomendada desde la versión 0.7 de la herramienta por ofrecer el mismo régimen de bits con decodificación más rápida y mejor calidad. Los pesos de esta ficha siguen disponibles sin cambios para no romper referencias existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (base gemma-4-26B-A4B-it), decodificador de texto cuantizado con GLQ |
| Parametros totales | 7.485.075.406 (safetensors del checkpoint cuantizado); el modelo base se denomina 26B-A4B |
| Parametros activos | Aproximadamente 4B por token (según nomenclatura A4B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de vLLM usa max_model_len=4096) |
| Tipos de cuantizacion | GLQ a 4.0 bits/peso uniforme (E8 shell codebook + RHT + LDLQ); torres de visión y audio en precisión nativa |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors, compatible con transformers y vLLM (plugin `glq`) |

## Arquitectura y entrenamiento

El checkpoint no entrena un modelo nuevo: cuantiza el decodificador de texto del gemma-4-26B-A4B-it, un transformer multimodal con mezcla de expertos. La técnica GLQ usa un codebook de retículo E8 (shell codebook), una transformada de Hadamard aleatorizada para redistribuir la energía de los pesos y cuantización LDLQ, con 4.0 bits por peso uniformes sobre 7885 capas cuantizadas. La calibración se realizó con 128 muestras de 2048 tokens de WikiText-2. El SQNR medio de los pesos es de 18.89 dB. Los pesos permanecen comprimidos en memoria y se descomprimen mediante kernels CUDA fusionados durante la inferencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base en la información proporcionada. La innovación destacable de esta ficha es la propia metodología de cuantización: el autor señala que GLQ ofrece su mejor relación tamaño-precisión en el rango de 2 a 4 bits por peso, y que puede combinarse con una caché KV también basada en E8, aproximadamente 4 veces más pequeña, para ampliar el contexto efectivo en la misma VRAM.

## Capacidades

- Generación de texto y razonamiento en modo thinking, que es el modo de uso previsto según la model card.
- Procesamiento de imagen y texto (pipeline image-text-to-text); el checkpoint conserva las torres de visión y audio en su precisión nativa.
- Razonamiento matemático: evaluado en MMLU-Pro y AIME-2024/2025/2026 en la model card.
- Conversación multi-turno mediante plantilla de chat de gemma-4 con `enable_thinking=True`.
- Servido en vLLM con el plugin `glq` registrado automáticamente, y en transformers mediante `glq.hf_integration`.
- Soporte de tool calling, function calling y flujos de agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de razonamiento matemático en local: el checkpoint permite reproducir pruebas tipo AIME en una sola GPU de 24 GB, con presupuesto de pensamiento amplio (64k tokens) para compensar la mayor longitud de las cadenas del modelo cuantizado.
- Servicio de chat multimodal con vLLM: el ejemplo de la model card arranca el modelo con `quantization="glq"` y `max_model_len=4096`, adecuado para prototipos de asistente texto-imagen en un único nodo.
- Investigación sobre cuantización: la ficha incluye comparaciones pareadas bf16 frente a 4 bits con semillas fijas, útil como referencia para estudiar la degradación por precisión en modelos MoE multimodales.
- Despliegue en hardware de gama alta de consumo: con ~15 GB de pesos, el modelo cabe en GPUs de 24 GB junto con caché KV y activaciones para contextos moderados.
- Integración en pipelines de transformers: mediante `glq.hf_integration` y `AutoModelForImageTextToText`, se puede incorporar a scripts de evaluación existentes sin cambiar la API.
- Pruebas de regresión de calidad: comparar las respuestas del checkpoint cuantizado con el base bf16 en el mismo conjunto de preguntas permite detectar si la cuantización afecta a una tarea concreta antes de pasar a producción.

## Benchmarks y rendimiento

Resultados de fidelidad pareados publicados en la model card (mismas preguntas por precisión, modo thinking, pass@1 de una sola muestra; no son puntuaciones de leaderboard):

| Benchmark | bf16 base | GLQ 4bpw |
|---|---|---|
| MMLU-Pro (n=60, pareado) | 91.7% (55/60) | 93.3% (56/60) |
| AIME-2024 (n=30, pareado) | 93.3% (28/30) | 93.3% (28/30) |
| AIME-2024, presupuesto 32k | 93.3% (28/30) | 86.7% (26/30) |
| AIME-2024, presupuesto 64k | 93.3% (28/30) | 93.3% (28/30) |
| AIME 2025+2026 (n=60) | 93.3% (56/60) | 85.0% (51/60) |
| AIME 2025+2026, truncados a 64k | 7 | 14 |

El autor advierte que el modelo de 4 bits razona más tiempo (media de 12.5k frente a 10.5k tokens en AIME-2024; 24k frente a 18k en AIME 2025+2026), por lo que un límite de pensamiento ajustado penaliza sus cadenas y no sus respuestas. La diferencia de unos 5 problemas en el conjunto más difícil queda sin resolver: podría ser ineficiencia de tokens recuperable con más presupuesto o degradación real del razonamiento. Los intervalos de confianza son amplios (aproximadamente ±8% en MMLU-Pro y ±15% en AIME). La tarea `mmlu_pro` por defecto de lm-eval, sin plantilla de chat y con thinking desactivado, puntúa en torno al 31% en ambas precisiones por un artefacto de extracción de respuesta.

## Requisitos de hardware

- VRAM estimada: aproximadamente 15 GB de pesos; con caché KV y activaciones para 4096 tokens de contexto, un despliegue texto se ajusta en GPUs de 24 GB.
- GPUs recomendadas: A100, H100 o L40S para producción; RTX 4090 (24 GB) para desarrollo y pruebas.
- Cabe en GPU de consumo: sí, en RTX 4090 y modelos con 24 GB o más, siempre que se limite la longitud de contexto y se sirva solo texto.
- Opciones de despliegue: vLLM 0.27.1 con el plugin `glq` (recomendado por el autor) y transformers con `glq.hf_integration`. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Dependencias: `pip install 'glq[vllm]'` y `transformers>=5.13.1,<5.15`; la versión 5.15.0 rompe la carga de gemma-4 en vLLM por un cambio de configuración por capa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLQ 4bpw (esta ficha) | ~7.5B en safetensors (base 26B-A4B) | No disponible | Apache 2.0 | Hugging Face, vLLM, transformers | Cuantización de 4 bits; ~15 GB |
| google/gemma-4-26B-A4B-it (bf16) | 26B-A4B | No disponible | Apache 2.0 | Hugging Face | Referencia de calidad; ~50 GB |
| GLQ trellis-3inst-4bpw (mismo autor) | No disponible | No disponible | Apache 2.0 | Hugging Face | Versión recomendada desde v0.7: mismo régimen de bits, decodificación más rápida y mejor calidad a bajo bpw |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint marcado como reemplazado por la variante trellis; para nuevos despliegues el autor recomienda esta última.
- Degradación medible en el conjunto AIME 2025+2026 (85.0% frente a 93.3%) y mayor tasa de truncamiento con presupuesto de 64k; la causa no está resuelta.
- Mayor consumo de tokens en modo thinking, lo que encarece la inferencia y exige presupuestos de razonamiento más generosos.
- Solo se cuantiza el decodificador de texto; el comportamiento de las torres de visión y audio bajo esta herramienta no se detalla.
- La licencia del modelo base enlaza a la licencia de Gemma 4 de Google, aunque la etiqueta del repositorio es Apache 2.0; conviene revisar los términos de uso comercial del modelo base antes de producción.
- Las evaluaciones publicadas son de muestra pequeña (n=30 a n=60) con intervalos de confianza amplios; no deben interpretarse como puntuaciones de leaderboard.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específica de este checkpoint.
- Requiere versiones concretas de transformers y vLLM; fuera de ese rango la carga falla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xv0y5ncu/gemma-4-26B-A4B-it-GLQ-4bpw
- Versión recomendada (trellis): https://huggingface.co/xv0y5ncu/gemma-4-26B-A4B-it-GLQ-trellis-3inst-4bpw
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
