# Xylolabs/Qwen3.5-9B-Base-Tensix-BFP4

## Resumen

Qwen3.5-9B-Base-Tensix-BFP4 es una cuantización del modelo base Qwen3.5-9B-Base de Alibaba Qwen, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una conversión de los pesos originales a formatos de bloque de coma flotante (block floating point, BFP) que el hardware Tensix puede ejecutar de forma nativa, empaquetados como tiles TT-NN. El objetivo es permitir la inferencia del modelo Qwen3.5-9B en aceleradores Tenstorrent con una pérdida de calidad controlada.

El modelo base Qwen3.5-9B-Base es un transformer multimodal (pipeline image-text-to-text) de la familia Qwen3.5, orientado a fine-tuning, aprendizaje en contexto e investigación más que a interacción directa. Incorpora una arquitectura híbrida que combina atención con capas DeltaNet, y un vocabulario ampliado con tokens de control entrenados para facilitar PEFT tipo LoRA.

La relevancia de esta ficha radica en que demuestra un flujo de cuantización BFP para hardware no-GPU: los pesos se almacenan como bytes de tile Tensix y se cargan con `tensix-runner` o se desempaquetan a bf16 para Transformers. El repositorio incluye dos variantes (BFP4 y BFP8) con métricas de divergencia KL frente a BF16 y cifras de rendimiento medidas en un chip Blackhole.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capas de atención y DeltaNet (modelo base Qwen3.5-9B-Base); pesos empaquetados como tiles Tensix TT-NN |
| Parametros totales | 9B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atención/MLP/DeltaNet, bfloat8_b en a/b de DeltaNet, resto bf16/float32); BFP8 (bfloat8_b en atención, DeltaNet y MLP, resto bf16/float32) |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); desempaquetables a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base es un transformer multimodal de la familia Qwen3.5 que, según la model card upstream, integra avances en aprendizaje multimodal, eficiencia arquitectónica y escala de reinforcement learning. La arquitectura concreta incluye capas de atención estándar junto con capas DeltaNet, un mecanismo de atención lineal recurrente que reduce el coste computacional en secuencias largas. El repositorio no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información corresponde a la model card del modelo base, que no se incluye completa en la información disponible.

La contribución de Xylolabs es puramente de cuantización y empaquetado. Los pesos se convierten a formatos de bloque de coma flotante (bfloat4_b y bfloat8_b) mediante una herramienta propia (`tensix-bfp-gptq`) y se almacenan como bytes de tile Tensix. La variante BFP4 alcanza una KL media de 0,02453 frente a BF16 sobre 8.188 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), mientras que BFP8 logra 0,00064. El límite de aceptación fijado es 1,5 veces la KL de referencia de Q4_K_M. Los pesos empaquetados son idénticos a la rejilla desempaquetada salvo por el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generación de texto y razonamiento: el modelo base es un modelo preentrenado (no instruct) orientado a fine-tuning e investigación, no a interacción directa.
- Procesamiento multimodal image-text-to-text: el pipeline declarado incluye entrada de imagen y texto, aunque la torre de visión no se ejecuta todavía en el dispositivo Tensix (solo se admiten prompts de texto en Blackhole).
- Capacidades multilingües: la evaluación de cuantización cubre inglés y coreano; el conjunto completo de idiomas soportados no está disponible.
- Tokens de control entrenados (`<|im_start|>`, `<|im_end|>`) que facilitan PEFT tipo LoRA con la plantilla de chat oficial, reduciendo la necesidad de reentrenar embeddings.
- Compatibilidad con Transformers, vLLM y SGLang tras desempaquetar a bf16.
- No se documentan tool calling, function calling ni capacidades de agente en la información disponible.

## Casos de uso

- Fine-tuning con LoRA sobre Qwen3.5-9B en infraestructura convencional: tras desempaquetar BFP4 o BFP8 a un checkpoint bf16 con `tensix_bfp.packed`, el modelo puede adaptarse con PEFT usando los tokens de control entrenados, lo que evita reentrenar embeddings pese al vocabulario ampliado.
- Investigación en cuantización de bloque: la pareja BFP4/BFP8 con métricas KL publicadas permite estudiar el compromiso entre compresión y fidelidad en un modelo de 9B, comparando la KL media de 0,02453 (BFP4) frente a 0,00064 (BFP8).
- Despliegue en aceleradores Tenstorrent: con `tensix-runner` sobre un chip Blackhole de una placa p300c se obtienen 3.265 tok/s de prefill (pp512) y 19,1 tok/s de decodificación (tg128) en BFP4, con 56 W de consumo, lo que encaja en entornos de borde o centros de datos con restricciones energéticas.
- Evaluación de hardware Tensix: las cifras de latencia del primer token (156,8 ms para un prompt de 512 tokens en BFP4) permiten comparar Wormhole y Blackhole en cargas de inferencia reales.
- Generación de texto en inglés y coreano: la validación KL sobre WikiText-2 y Wikipedia coreana respalda el uso en estas dos lenguas con pérdida controlada.
- Prototipado de pipelines multimodales: el pipeline image-text-to-text del modelo base sirve para experimentar con entrada de imagen en Transformers, aunque en dispositivo Tensix solo se admite texto por ahora.
- Base para destilación o evaluación de modelos preentrenados: al ser un modelo base, es adecuado para experimentos de aprendizaje en contexto y evaluación de representaciones, no para atención al cliente directa.

## Benchmarks y rendimiento

Calidad de cuantización (KL media frente a BF16, 8.188 posiciones de inglés y coreano):

| Variante | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| BFP4 (`bfp4-packed/`) | 9,377 | 0,02453 |
| BFP8 (`bfp8-packed/`) | 12,833 | 0,00064 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip de placa p300c, batch 1, decodificación eager sin MTP, relojes de fábrica, media de 3 ejecuciones, TT-NN 0.83.0):

| Variante | Prefill pp512 (tok/s) | Primer token, prompt de 512 (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia de decode (W) |
|---|---:|---:|---:|---:|---:|
| BFP4 | 3.265 | 156,8 | 19,1 | 19,0 | 56,0 |
| BFP8 | 3.253 | 157,4 | 20,7 | 20,5 | 62,1 |

En dispositivo, 32 tokens greedy coinciden con Transformers sobre los mismos pesos (donde uno difiere, los dos logits superiores de Transformers quedan dentro de un paso de bfloat16), y las capas 0, 16 y 31 coinciden con PCC de al menos 0,99999. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, arquitecturas Wormhole y Blackhole. No es un formato para GPU convencional sin desempaquetar.
- VRAM estimada: no aplica directamente; el modelo corre en memoria de la NPU. Los tamaños empaquetados son 9,377 GB (BFP4) y 12,833 GB (BFP8).
- GPU recomendadas: no disponible para ejecución nativa; para uso en GPU es necesario desempaquetar a bf16 y contar con memoria suficiente para un modelo de 9B en bf16 (estimación no verificada, fuera del alcance de la información proporcionada).
- Cabe en consumer GPU: no aplica al formato Tensix; tras desempaquetar a bf16, un modelo de 9B requiere hardware de gama alta, pero no se ofrecen cifras verificadas.
- Opciones de despliegue: `tensix-runner` (versión e4361257 o posterior) para Tensix; Transformers, vLLM y SGLang tras desempaquetar con `tensix_bfp.packed` de `tensix-bfp-gptq`.
- Latencia y throughput: medidos en Blackhole con BFP4 a 3.265 tok/s de prefill, 19,1 tok/s de decode y 56 W; BFP8 a 3.253 tok/s de prefill, 20,7 tok/s de decode y 62,1 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-9B-Base-Tensix-BFP4 | 9B (no verificado) | no disponible | Tiles Tensix BFP4/BFP8 | Apache 2.0 | Hugging Face, requiere tensix-runner |
| Qwen/Qwen3.5-9B-Base (original) | 9B (no verificado) | no disponible | safetensors bf16 | Apache 2.0 | Hugging Face, Transformers/vLLM/SGLang |
| Otras cuantizaciones Qwen3.5-9B (p. ej. Q4_K_M) | 9B | no disponible | GGUF | Apache 2.0 (heredada) | Hugging Face, llama.cpp |

La comparativa se limita a variantes del mismo modelo base, ya que la información disponible no incluye modelos alternativos de otros desarrolladores con los que contrastar parámetros, contexto o rendimiento. No se dispone de datos de benchmarks estándar para comparar calidad entre estas variantes más allá de la KL frente a BF16.

## Limitaciones y advertencias

- Modelo preentrenado (base), no ajustado para instrucciones: no está pensado para interacción directa ni para atención al cliente sin fine-tuning previo.
- La torre de visión no se ejecuta en el dispositivo Tensix; en Blackhole solo se admiten prompts de texto, pese al pipeline image-text-to-text declarado.
- El formato de pesos es específico de Tensix: no se puede cargar directamente en GPU sin desempaquetar a bf16 con las herramientas de `tensix-bfp-gptq`.
- La evaluación de cuantización cubre solo inglés y coreano; el comportamiento en otros idiomas no está validado.
- Riesgo de alucinación inherente a un modelo base de 9B; no se documentan mitigaciones.
- Sesgos conocidos: no disponible en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse el NOTICE con los cambios respecto al modelo base.
- Longitud de contexto no documentada; conviene verificarla en la model card del modelo base antes de desplegar cargas con secuencias largas.
- El recuento de parámetros (9B) procede del nombre del modelo y no está verificado; no debe inferirse VRAM ni tamaño de pesos a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- README upstream del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base/blob/68c46c4b3498877f3ef123c856ecfde50c39f404/README.md
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tensix-BFP4/blob/main/BENCHMARKS.md
- Qwen Chat: https://chat.qwen.ai
