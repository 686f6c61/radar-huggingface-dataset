# Xylolabs/Qwen3.5-2B-MLX-6bit

## Resumen
`Xylolabs/Qwen3.5-2B-MLX-6bit` es una versión cuantizada a 6 bits en formato MLX del modelo `Qwen/Qwen3.5-2B`, preparada por Xylolabs para ejecución en Apple Silicon (framework MLX). El modelo base es un transformer causal multimodal de 2B de parámetros desarrollado por el equipo Qwen (Alibaba), con arquitectura híbrida que combina Gated DeltaNet (atención lineal) y atención de tipo Gated Attention, además de un codificador de visión y entrenamiento mediante aprendizaje por refuerzo escalado.

La contribución específica de esta ficha es la cuantización de los pesos a 6 bits en formato afín MLX con grupos de tamaño 64, aplicando OBS/GPTQ para minimizar la pérdida de precisión: el checkpoint ocupa 1,602 GB con una media de 6,48 bpw. El resultado es un modelo ligero, desplegable en portátiles y estaciones con chip de Apple, con una divergencia KL de 0,0034 frente a la versión BF16 en WikiText-2 y una tasa de acuerdo top-1 del 95,65%. La licencia Apache 2.0 del modelo base permite uso comercial y modificación sin restricciones relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal language model con codificador de visión; capas híbridas Gated DeltaNet (atención lineal) + Gated Attention, más FFN |
| Parametros totales | 2B (dato del modelo base; el recuento de parámetros del checkpoint cuantizado no está verificado) |
| Parametros activos | No disponible (la model card del base no detalla si se trata de un MoE y, en caso afirmativo, el número de activos para esta variante de 2B) |
| Longitud de contexto | No disponible (la model card del modelo base aparece truncada justo en "Context Leng…") |
| Tipos de cuantizacion | MLX afin 6 bits (6,48 bpw) con OBS/GPTQ; embeddings y LM head en 8 bits, RMSNorms en BF16 |
| Idiomas soportados | Segmento no disponible para este checkpoint; el modelo base Qwen3.5 declara soporte de 201 lenguas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`model.safetensors`); repo de 1,6 GB |

## Arquitectura y entrenamiento
El modelo base Qwen3.5-2B sigue una arquitectura híbrida de 24 capas con dimensión oculta 2048 y un patrón de bloques 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)). Las capas Gated DeltaNet usan 16 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; las capas Gated Attention usan 8 cabezas para Q y 2 para KV con dimensión 256 y RoPE de 64 dimensiones. El FFN tiene dimensión intermedia 6144, y el vocabulario (embedding y LM head atados) es de 248 320 tokens. El modelo incorpora además un codificador de visión mediante fusión temprana de tokens multimodales y se entrenó con multi-step MTP (multi-token prediction), que permite decodificación especulativa en oMLX ≥ 0.8.6rc1 activando `mtp_enabled = true`.

El entrenamiento del modelo base combina pre-entrenamiento y post-entrenamiento, con aprendizaje por refuerzo escalado a entornos multimillonarios de agentes, según la documentación de Qwen. Xylolabs no reentrena el modelo, sino que cuantiza los pesos del checkpoint `Qwen/Qwen3.5-2B` (commit fijado `15852e8c1636`) aplicando OBS/GPTQ con cuantización afín de grupo 64 en las proyecciones de atención, Gated DeltaNet y MLP, manteniendo los embeddings/LM head a 8 bits y las RMSNorm en BF16. El repo ofrece variantes de 8, 6, 4 y 3 bits para distintos presupuestos de memoria.

## Capacidades
- Generación de texto y conversación multi-turno en el modelo base; el checkpoint cuantizado mantiene la pipeline `text-generation`.
- Razonamiento, código y matemáticas heredados del modelo base Qwen3.5-2B (no se publican benchmarks específicos en la ficha).
- Comprensión visual en el modelo base (codificador de visión); en esta versión MLX la model card no detalla si el codificador de visión se conserva en el checkpoint cuantizado.
- Soporte para decodificación especulativa mediante MTP en `oMLX >= 0.8.6rc1`.
- Etiquetas `think` mencionadas en la familia Qwen3.5 para modo de razonamiento del modelo base (no confirmado explícitamente para este checkpoint cuantizado).
- Soporte multilingüe amplio a nivel de modelo base (201 lenguas según Qwen); no disponible el detalle para el checkpoint.
- Capacidad de tool calling y de agentes multi-paso en el modelo base según documentación de Qwen; no consta validación específica en esta cuantización.

## Casos de uso
- Asistente local en Apple Silicon: despliegue en un MacBook con chip M-series usando `mlx-lm` u `oMLX`, aprovechando el formato MLX y el tamaño de 1,6 GB para ejecución en memoria unificada sin GPU dedicada.
- Prototipado de aplicaciones conversacionales: usar `mlx_lm.generate` o el servidor `omlx serve` para iterar rápidamente con un modelo ligero y sin coste de API, adecuado para demos y pruebas de prompts.
- Generación de código asistida en el portátil: si el equipo del desarrollador es Apple Silicon, integrar el modelo en editores o scripts CLI mediante MLX para autocompletado y explicación de fragmentos con latencia baja.
- Investigación en cuantización: el checkpoint 6-bit con OBS/GPTQ permite comparar curvas KL/top-1 frente a 4 y 8 bits en el mismo hardware, útil para estudiar técnicas de compresión en el rango 4-8 bpw.
- Procesamiento de documentos y resúmenes en local: al ejecutarse completamente en el dispositivo, es apto para textos sensibles que no deben salir del entorno (con las limitaciones de contexto que se indican en la sección de limitaciones).
- Base para fine-tuning ligero: al ser Apache 2.0 y de 2B, puede servir como punto de partida para adaptaciones específicas (o para QLoRA) antes de cuantizar; también como referencia de evaluación frente a la versión 4-bit de menor huella.
- Inferencia de bajo consumo en entornos MDM/gestionados de Apple: al no requerir CUDA, simplifica el despliegue en flotas de Mac corporativos con modelo empaquetado localmente mediante `hf download`.

## Benchmarks y rendimiento
Los únicos datos publicados en la información disponible son las métricas de fidelidad de la cuantización de Xylolabs frente al modelo base BF16 (`step=1024`). No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información proporcionada.

| Cuantización | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 2,073 | 0,000400 | 98,77 | 0,000457 | 98,88 | 0,000563 | 98,22 | 5/7 |
| **Xylolabs MLX 6-bit** | **1,602** | **0,003406** | **95,65** | **0,003778** | **96,65** | **0,004244** | **95,57** | **6/7** |
| Xylolabs MLX 4-bit | 1,151 | 0,044418 | 87,91 | 0,044917 | 88,22 | 0,056776 | 86,12 | 6/7 |
| Xylolabs MLX 3-bit | 0,897 | 0,202989 | 75,69 | 0,234034 | 75,14 | 0,286883 | 69,39 | 6/7 |

## Requisitos de hardware
- VRAM/memoria unificada estimada: el checkpoint 6-bit ocupa 1,602 GB en disco; con KV cache y buffers de ejecución, un presupuesto de entre 2,5 y 4 GB de memoria unificada resulta razonable para contexto moderado (estimación habitual para 2B en 6 bpw; no publicada por el autor).
- GPU soportadas: el formato MLX es específico de Apple Silicon (M1, M2, M3 y M4, en variantes estándar, Pro, Max y Ultra). No está pensado para GPU NVIDIA.
- GPU de consumo: cabe con holgura en MacBook Air/Pro con 8 GB de memoria unificada, y con margen amplio en equipos de 16 GB o más.
- Opciones de despliegue: `mlx-lm` (CLI y librería Python) y `oMLX >= 0.8.6rc1` (servidor local con opción de decodificación especulativa MTP). Para entornos con Transformers, vLLM o SGLang sobre NVIDIA, sería necesario usar el modelo base `Qwen/Qwen3.5-2B` en BF16 o una cuantización GGUF/AWQ.
- Latencia y throughput: no publicados en la información disponible; la decodificación especulativa vía MTP en oMLX puede incrementar el throughput en Apple Silicon según el autor, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en fidelidad cuantizada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-MLX-6bit (este) | 2B | No disponible | Top-1 95,65 en WikiText-2 frente a BF16 | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-2B-MLX-8bit | 2B | No disponible | Top-1 98,77 (mayor fidelidad, +0,47 GB) | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-2B-MLX-4bit | 2B | No disponible | Top-1 87,91 (-0,45 GB, caída notable) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base BF16) | 2B | No disponible (truncado) | Referencia (KL 0) | Apache 2.0 | Hugging Face |

Alternativas como Llama-3.2-1B o Gemma-3-1B cuantizadas en MLX no aparecen en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias
- La cuantización de 6 bits introduce una divergencia apreciable respecto al BF16 (KL 0,0034 en WikiText-2, top-1 95,65%), mayor que la de 8 bits; puede degradar respuestas largas o tareas sensibles a precisión.
- El modelo base tiene 2B de parámetros: el autor del upstream lo recomienda explícitamente para prototipado, fine-tuning específico e investigación, no como modelo de producción de alta exigencia.
- Riesgo de alucinación propio de modelos pequeños, amplificado por la cuantización; se recomienda validación en producción.
- La model card del upstream está truncada en el campo de longitud de contexto; no se puede confirmar la ventana efectiva de este checkpoint.
- Idiomas: el modelo base declara 201 lenguas, pero la versión cuantizada no publica evaluación por idioma; el castellano no está verificado específicamente.
- Capacidades multimodales: la ficha base menciona visión, pero la cuantización MLX no documenta si el codificador de visión está incluido en el checkpoint; no asuma visión sin probarla.
- Soporte exclusivo MLX: no es usable directamente con Transformers, vLLM o llama.cpp sobre NVIDIA; requiere Apple Silicon.
- Licencia Apache 2.0: permite uso comercial y modificación; mantener atribución y avisos de licencia. El modelo base también es Apache 2.0.
- El MTP para decodificación especulativa requiere `oMLX >= 0.8.6rc1` y activar el flag manualmente; sin esa versión no hay ganancia de throughput documentada.

## Enlaces
- Hugging Face (checkpoint 6-bit): https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-6bit
- Variantes MLX de Xylolabs:
  - https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit
  - https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-4bit
  - https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-3bit
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio de assets/herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Otras referencias (BENCHMARKS.md, accuracy-kl-*.png, accuracy-top1-*.png) están enlazadas desde el repo del checkpoint, pero no se han encontrado URLs absolutas en la información proporcionada.
