# SLM-Records/fromziro__ZeroS-Qana-5M

## Resumen

ZeroS-Qana-5M es un modelo de lenguaje causal de tipo base con 4,98 millones de parámetros (4.943.712 según la model card), desarrollado por fromziro y publicado en Hugging Face bajo el espacio SLM-Records. Se trata de un checkpoint de investigación arquitectónica, no de un modelo listo para producción: su objetivo es estudiar la mezcla dependiente del contenido (*content-dependent mixing*) entre los canales expandidos de un bloque feed-forward SwiGLU.

El modelo emplea una arquitectura Transformer causal personalizada de 10 capas con anchura oculta de 216, atención de grupo por consultas (6 cabezas de consulta y 2 de clave/valor), RoPE de mitad contigua y un tokenizador propio de 4.096 tokens heredado de AxiomicLabs/GPT-S-5M. La innovación principal es un grafo de mezcla por canales dentro del bloque SwiGLU: la expansión de 2x produce 432 canales divididos en 18 fragmentos de 24 canales que actúan como consultas, claves y valores de una matriz de mezcla de 18x18 dependiente de la entrada.

Es relevante ahora como punto de referencia reproducible para investigar alternativas a la interacción solo entre tokens: mantiene la atención causal estándar y traslada parte de la mezcla al espacio de canales, con una inicialización que preserva la identidad. El modelo se entrenó durante 40.000 actualizaciones sobre 20,97 mil millones de tokens y alcanza un BPB normalizado de 1,4241 en WikiText-103.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con atención GQA y bloque SwiGLU con mezcla de canales dependiente del contenido (*channel-mixing*) |
| Parámetros totales | 4.943.712 (4,98 M); los metadatos del Hub indican 4.980.576 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | No disponible (el checkpoint se distribuye en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `qana-open-attribution-1.0` (etiquetada como `other` en el Hub) |
| Formato de pesos | Safetensors en BF16 nativo |

Datos adicionales de configuración: 10 capas, anchura oculta 216, vocabulario de 4.096 tokens, 6 cabezas de consulta y 2 de clave/valor en la atención entre tokens, expansión SwiGLU de 2x (432 canales), 18 fragmentos de 24 canales, 3 cabezas de mezcla de canales y RoPE de mitad contigua.

## Arquitectura y entrenamiento

La atención entre tokens es una capa estándar de atención causal con consultas agrupadas (GQA) de 6 cabezas de consulta y 2 de clave/valor. El cambio arquitectónico reside dentro del SwiGLU: tras la expansión a 432 canales, las características de cada token se dividen en 18 fragmentos de 24 canales, cada uno repartido entre 3 cabezas, y cada cabeza calcula una matriz de mezcla de 18x18 dependiente del contenido. El operador centrado es `V_mix = [I + s(A(x) - A0)]V`, donde la distribución de referencia `A0` proporciona una inicialización que preserva la identidad, de modo que en el estado de referencia el bloque se comporta como un SwiGLU ordinario. La representación mezclada pasa después por la única proyección descendente del bloque, que la contrae de nuevo a la anchura del modelo antes de reincorporarse al flujo residual. Escalas diagonales Q/K compartidas mantienen ligero el mezclador.

El entrenamiento consta de 40.000 actualizaciones sobre 20,97 mil millones de tokens, con un lote efectivo de 524.288 tokens por actualización y longitud de secuencia de 1.024. La composición del corpus es: FineWeb-Edu 100BT (55 %), Cosmopedia v2 (25 %), FineWeb-HQ (10 %) y FineMath 4+ (10 %). Se usó cómputo nativo en BF16, AdamW para embeddings y parámetros escalares, Muon para las matrices ocultas, un calentamiento de 1.000 actualizaciones, una fase de tasa de aprendizaje plana hasta la actualización 30.000 y decaimiento coseno hasta cero en la actualización 40.000. No se documenta RLHF ni DPO. El checkpoint exportado no implementa caché KV, por lo que la generación autorregresiva recalcula el contexto visible en cada paso.

## Capacidades

- Generación de texto autoregresiva en inglés con un contexto máximo de 1.024 tokens.
- Modelado de lenguaje base: puntuación de secuencias y continuación de texto, sin ajuste de instrucciones.
- Razonamiento básico de sentido común, comprensión lectora y preguntas de ciencia a nivel de modelo pequeño (véanse los benchmarks).
- Aritmética elemental limitada (ArithMark-3 con 29,90 % en `acc_norm`).
- Tokenizador propio de 4.096 tokens con prefijo BOS nativo para indicaciones aisladas.
- No se documenta soporte de *tool calling*, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Investigación de arquitecturas de mezcla de canales: el modelo sirve como banco de pruebas controlado para comparar el operador `V_mix = [I + s(A(x) - A0)]V` frente a un SwiGLU estándar con el mismo presupuesto de parámetros y tokens, gracias a la inicialización que preserva la identidad.
- Experimentos de ablación reproducibles: con 40.000 actualizaciones, 20,97 mil millones de tokens y una receta de optimización documentada (AdamW + Muon, calentamiento y decaimiento coseno), permite reproducir curvas de entrenamiento en un solo acelerador de gama media.
- Evaluación de modelos de lenguaje extremadamente pequeños: útil para estudiar la relación entre tamaño, tokenizador de 4.096 tokens y métricas como BPB en WikiText-103 (1,4241) o BLiMP (70,13 %), sin la confusión de modelos más grandes.
- Docencia y prototipado de infraestructura: la ausencia de caché KV convierte al checkpoint en un caso didáctico para medir el coste real de la generación autoregresiva con recálculo completo del contexto frente a implementaciones con caché.
- Pruebas de integración de código personalizado en Transformers: requiere `trust_remote_code=True`, por lo que es un ejemplo práctico para validar pipelines de carga con `custom_code` y pesos BF16 en Safetensors.
- Explotación como componente de modelado de lenguaje en inglés para tareas de puntuación de continuaciones (PIQA, WinoGrande, BoolQ) dentro de bancos de evaluación con lm-eval 0.4.12, donde obtiene entre 52,64 % y 58,11 % en varias tareas.

## Benchmarks y rendimiento

Evaluación zero-shot con lm-eval 0.4.12 en la revisión `fa2cd38b2888846e350bf533dc7bd21fbcfc344f`, pesos en BF16, softmax de verosimilitud en FP32, tamaño de lote 8, BOS nativo añadido y contexto máximo de 1.024 tokens (los textos que excedían el contexto en BoolQ se truncaron por la izquierda). Resultados publicados en la model card:

| Tarea | acc | acc stderr | acc_norm | acc_norm stderr | Perplexity | PPL stderr |
|---|---:|---:|---:|---:|---:|---:|
| HellaSwag | 26,85 % | 0,44 % | 27,60 % | 0,45 % | n/a | n/a |
| ARC-Easy | 36,03 % | 0,99 % | 34,97 % | 0,98 % | n/a | n/a |
| ARC-Challenge | 16,21 % | 1,08 % | 23,21 % | 1,23 % | n/a | n/a |
| PIQA | 58,11 % | 1,15 % | 57,18 % | 1,15 % | n/a | n/a |
| LAMBADA OpenAI | 17,87 % | 0,53 % | n/a | n/a | 229,3926 | 10,0397 |
| BoolQ | 54,86 % | 0,87 % | n/a | n/a | n/a | n/a |
| WinoGrande | 52,64 % | 1,40 % | n/a | n/a | n/a | n/a |
| OpenBookQA | 14,80 % | 1,59 % | 26,80 % | 1,98 % | n/a | n/a |
| SciQ | 68,90 % | 1,46 % | 60,50 % | 1,55 % | n/a | n/a |
| SWAG | 31,67 % | 0,33 % | 36,92 % | 0,34 % | n/a | n/a |
| BLiMP | 70,13 % | 0,15 % | n/a | n/a | n/a | n/a |
| ArithMark-3 | n/a | n/a | 29,90 % | n/a | n/a | n/a |

BLiMP se evaluó sobre las 67 subtareas oficiales con selección automática de tamaño de lote. El checkpoint final se registró en el paso 40.000 con un BPB normalizado de 1,4241 en WikiText-103. No se publican comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 ocupa aproximadamente 10 MB de pesos (4,98 M de parámetros a 2 bytes). Con estado de activación mínimo y generación corta cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte BF16, desde RTX 3090/4090 hasta A100 y H100; también funciona en CPU con `torch.float32`, según el ejemplo de la model card (`bfloat16` en CUDA, `float32` en CPU).
- Cabida en GPU de consumo: sí, en cualquier GPU de consumo con al menos 1 GB de VRAM; incluso en tarjetas integradas o CPU por el tamaño reducido.
- Opciones de despliegue: Transformers ≥ 4.50 con `trust_remote_code=True`, `torch>=2.5` y `safetensors`. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI; al no implementarse caché KV, la decodificación autoregresiva recomputa el contexto completo en cada paso.
- Latencia y throughput: no disponibles. Consecuencia estructural a considerar: el coste por token crece de forma cuadrática con la longitud visible del contexto porque no hay caché KV.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| ZeroS-Qana-5M | 4,98 M | 1.024 | `qana-open-attribution-1.0` | Safetensors BF16 | Mezcla de canales en SwiGLU, sin caché KV |
| AxiomicLabs/GPT-S-5M | No disponible | No disponible | No disponible | No disponible | Origen del tokenizador de 4.096 tokens empleado por ZeroS-Qana-5M |
| Alternativas de 5 M en inglés | No disponible | No disponible | No disponible | No disponible | No se han identificado comparables directos en la información proporcionada |

La única referencia explícita en la documentación es el modelo del que se hereda el tokenizador (AxiomicLabs/GPT-S-5M, revisión `275b9c3ca78736bf6aeb154c7e2d5f5764fe9035`), del que no se aportan parámetros, contexto ni licencia.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no está diseñado para seguir órdenes ni para diálogo; su uso esperado es la continuación de texto y la investigación.
- Solo inglés; no hay datos de capacidades multilingües.
- Contexto limitado a 1.024 tokens; en BoolQ los textos más largos se truncaron por la izquierda.
- Sin caché KV: cada paso autorregresivo recalcula el contexto visible, con coste cuadrático en longitud y mayor latencia que una implementación con caché.
- Riesgo de alucinación alto en el sentido habitual de un LM tan pequeño: HellaSwag 26,85 %, ARC-Challenge 16,21 % y OpenBookQA 14,80 % indican capacidad de razonamiento muy limitada; la perplejidad en LAMBADA OpenAI es 229,3926.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene revisar el código antes de desplegarlo.
- El tokenizador de 4.096 tokens impone una granularidad gruesa que penaliza tareas con vocabulario técnico o multilingüe.
- Licencia `qana-open-attribution-1.0` (etiquetada como `other` en el Hub): exige atribución según su nombre, pero los términos exactos no están disponibles en la información proporcionada; debe consultarse el enlace de licencia antes de cualquier uso comercial.
- Repo con tamaño declarado de 0,0 GB, 0 descargas y 0 likes: disponibilidad y mantenimiento no verificados.
- Sesgos conocidos: no documentados en la información disponible; el corpus (FineWeb-Edu, Cosmopedia v2, FineWeb-HQ, FineMath) está sesgado hacia contenido educativo y matemático en inglés.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/fromziro__ZeroS-Qana-5M
- Repositorio original del autor: https://huggingface.co/fromziro/ZeroS-Qana-5M
- Licencia: https://huggingface.co/fromziro/ZeroS-Qana-5M/blob/main/LICENSE
- Tokenizador de origen (AxiomicLabs/GPT-S-5M): https://huggingface.co/AxiomicLabs/GPT-S-5M
- Dataset FineWeb-Edu 100BT: https://huggingface.co/datasets/HuggingFaceFW/fineweb_edu_100BT-shuffled
- Dataset SmolLM Corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset FineWeb-HQ: https://huggingface.co/datasets/epfml/FineWeb-HQ
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
