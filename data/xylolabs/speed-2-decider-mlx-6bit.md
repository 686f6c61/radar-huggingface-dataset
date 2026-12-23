# Xylolabs/Speed-2-Decider-MLX-6bit

## Resumen

Speed-2-Decider-MLX-6bit es una cuantización en formato MLX de 6 bits (group_size=64) del modelo Speed-2-Decider, desarrollado por Xylolabs a partir del modelo base de sKT-Ai-Labs. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) entrenado desde cero para una tarea muy concreta: la toma de decisiones tipadas. Dado un estado actual y un conjunto de opciones etiquetadas, el modelo selecciona la opción óptima y devuelve probabilidades calibradas sobre cada alternativa.

La relevancia de esta versión reside en que permite ejecutar el modelo en Apple Silicon mediante la librería MLX, con un tamaño de pesos de 0,642 GB en el repositorio. El modelo original ha sido mapeado de forma sin pérdidas desde la arquitectura `Speed2CausalLM` a la clase estándar `MixtralForCausalLM` (PCC = 1.000000), lo que facilita su integración en herramientas existentes de MLX. Los embeddings de atención y los embeddings enlazados se mantienen en 8 bits, mientras que los routers MoE permanecen en FP16.

La ficha se centra en la versión MLX-6bit, pero se mencionan otras cuantizaciones disponibles (3bit, 4bit, 8bit) y otros formatos (GGUF, NVFP4) publicados por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), mapeada a `MixtralForCausalLM` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit, group_size=64 (embeddings y atención en 8-bit; routers MoE en FP16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Speed-2-Decider es un Mixture-of-Experts entrenado desde cero específicamente para decisiones tipadas. La versión aquí descrita es una conversión cuantizada a MLX de 6 bits con `group_size=64`, realizada por Xylolabs. El mapeo desde `Speed2CausalLM` a `MixtralForCausalLM` es sin pérdidas (PCC = 1.000000), lo que garantiza equivalencia funcional con el modelo original en el formato destino.

Los detalles concretos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO y las innovaciones técnicas del entrenamiento no están disponibles en la información proporcionada. La model card del modelo base menciona que se trata de un modelo ligero entrenado para seleccionar la opción óptima con probabilidades calibradas, pero no detalla el proceso de entrenamiento.

## Capacidades

- Toma de decisiones tipadas: dado un estado y un conjunto de opciones con etiquetas, selecciona la opción óptima.
- Probabilidades calibradas: devuelve una distribución de probabilidad normalizada sobre las opciones candidatas mediante log-softmax sobre los logits de cada opción.
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Formato de prompt específico con secciones `### User:` y `### Assistant:` y bloque `Options:`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente y una lista de equipos (billing, shipping, technical) y devuelve la opción más probable con su probabilidad. El ejemplo de la model card muestra este uso con probabilidades calibradas.
- Decisión de reembolsos: con un estado que describe la solicitud y opciones `true`/`false`, el modelo selecciona si procede el reembolso, útil en flujos de atención al cliente automatizados.
- Clasificación de intenciones en chatbots: dado un mensaje y un conjunto cerrado de intenciones etiquetadas, el modelo asigna la intención más probable y permite umbralizar por confianza.
- Triage en pipelines de moderación: con opciones como `allow`, `review`, `block`, el modelo decide la acción sobre un contenido, aprovechando las probabilidades calibradas para derivar casos ambiguos a revisión humana.
- Selección de herramientas en agentes: dado un estado y un conjunto de herramientas disponibles, el modelo puede elegir la herramienta a invocar, siempre que las opciones se formateen como etiquetas y descripciones.
- Decisión en sistemas de recomendación con opciones discretas: por ejemplo, elegir entre planes, categorías o acciones predefinidas en función del contexto del usuario.
- Ejecución local en Apple Silicon: al estar en formato MLX 6-bit con 0,642 GB de pesos, puede integrarse en aplicaciones de escritorio en macOS para decisiones de baja latencia sin depender de la nube.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente al modelo base (no benchmarks estándar como MMLU o HumanEval). Se comparan las distintas builds MLX del mismo autor:

| Build | Pesos (GB) | Mean KL | Mean top-1 | Decision 64 prompts |
|---|---:|---:|---:|---:|
| MLX-3bit | 0.416 | 0.045838 | 81.67% | 53/64 (82.8%) |
| MLX-4bit | 0.491 | 0.024807 | 87.34% | 58/64 (90.6%) |
| MLX-6bit | 0.642 | 0.015532 | 90.19% | 59/64 (92.2%) |
| MLX-8bit | 0.793 | 0.014588 | 90.58% | 60/64 (93.8%) |

La build de 6 bits se sitúa muy cerca de la de 8 bits en top-1 (90,19% frente a 90,58%) y en decisión sobre 64 prompts (92,2% frente a 93,8%), con un tamaño de pesos un 19% menor. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 0,7 GB y los pesos de la build 6-bit son 0,642 GB, por lo que el modelo cabe holgadamente en memoria unificada de Apple Silicon.
- GPU recomendadas: orientado a Apple Silicon (MLX). No se especifican GPUs NVIDIA para esta build concreta; el autor publica una build NVFP4 para ese ecosistema.
- Cabe en consumer GPU: sí, en equipos Apple Silicon con memoria unificada; el tamaño reducido permite ejecutarlo en Mac con 8 GB o más de RAM unificada.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`), y las builds alternativas GGUF (para llama.cpp/Ollama) y NVFP4.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de la misma categoría (modelos MoE ligeros para decisiones tipadas) en la información proporcionada. La comparativa más directa disponible es entre las propias builds de cuantización del mismo modelo:

| Modelo | Formato | Pesos (GB) | Mean top-1 | Licencia |
|---|---|---:|---:|---|
| Speed-2-Decider MLX-3bit | MLX 3-bit | 0.416 | 81.67% | apache-2.0 |
| Speed-2-Decider MLX-4bit | MLX 4-bit | 0.491 | 87.34% | apache-2.0 |
| Speed-2-Decider MLX-6bit | MLX 6-bit | 0.642 | 90.19% | apache-2.0 |
| Speed-2-Decider MLX-8bit | MLX 8-bit | 0.793 | 90.58% | apache-2.0 |

## Limitaciones y advertencias

- El modelo está especializado en decisiones tipadas con un formato de prompt concreto (`### User:`, `Options:`, `### Assistant:`); su uso fuera de ese formato no está documentado.
- Las probabilidades calibradas requieren el procedimiento de cálculo descrito en la model card (log-softmax sobre los logits de cada opción y normalización); no se garantiza calibración si se usa generación libre.
- La cuantización de 6 bits introduce una degradación medible frente a 8 bits (Mean KL 0,015532 frente a 0,014588; top-1 90,19% frente a 90,58%).
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe.
- La licencia apache-2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base y del autor.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo está pensado para Apple Silicon (MLX); para otros entornos debe usarse la build GGUF o NVFP4.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-6bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- Build MLX-3bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-3bit
- Build MLX-4bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-4bit
- Build MLX-8bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-8bit
- Build GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-GGUF
- Build NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-NVFP4
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/speed-2-decider-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
