# staccs/Qwen3-32B-lecore-mlx

## Resumen

Qwen3-32B-lecore-mlx es una cuantización de precisión mixta del modelo Qwen3-32B de Alibaba Qwen, publicada por el usuario staccs bajo el paraguas de su conjunto de herramientas "leCore". No se trata de un modelo nuevo ni de un fine-tuning: los pesos base no se han reentrenado, solo se han cuantizado con una asignación de bits por tensor elegida de forma empírica. El resultado es un checkpoint de 13,00 GB de pesos (frente a los 16,0 GB del repositorio completo) que ocupa aproximadamente 3,173 bits por peso (bpw) de media, con un histograma de 177 tensores lineales a 2 bits, 190 a 3 bits y 81 a 4 bits, además de embeddings a 4 bits y `lm_head` a 6 bits.

El modelo hereda la arquitectura transformer densa de Qwen3-32B, con 32.762.123.264 parámetros totales y una ventana de contexto nativa de 32.768 tokens (extensible hasta 131.072 según la configuración de Qwen3). Está empaquetado en formato MLX, la librería de Apple para ejecución en silicio de Apple, lo que lo orienta a Macs con memoria unificada suficiente. La licencia es Apache 2.0, la misma del modelo base.

Su relevancia práctica es doble: por un lado, demuestra una metodología de cuantización basada en medición de daño (KL entre la distribución fp16 y la cuantizada) en lugar de una elección uniforme de bits; por otro, ofrece un punto de despliegue viable para Qwen3-32B en hardware de consumo Apple. El precio a pagar es una degradación medible de perplejidad y una documentación de benchmarks incompleta, con solo MMLU parcial reportado y sin resultados de tareas de código o matemáticas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), adaptado a MLX |
| Parámetros totales | 32.762.123.264 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos (hasta 131.072 en la configuración de Qwen3) |
| Tipos de cuantización | Precisión mixta MLX affine, grupo 64: 2, 3 y 4 bits en lineales; embeddings 4 bits; `lm_head` 6 bits |
| Idiomas soportados | Inglés (etiqueta declarada); el modelo base Qwen3 soporta multilingüe, pero la model card solo declara `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 3 shards |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-32B: un transformer decoder-only denso con atención completa y mecanismos de atención de consulta agrupada (GQA), entrenado por el equipo Qwen con un pipeline que incluye preentrenamiento masivo, SFT y etapas de alineación con preferencias. Este repositorio no añade entrenamiento: es una conversión pura con `mlx_lm.convert` y un `quant_predicate` por capa.

La innovación del autor está en la selección de bits. Cada tensor lineal del decoder se cuantizó de forma aislada a 2, 3 y 4 bits (MLX affine, grupo 64) y se midió el daño como divergencia KL entre la distribución fp16 y la cuantizada sobre una mezcla de calibración de 3066 tokens de WikiText-2 train, 1022 tokens de código Python y sondas estructuradas de prosa, código, SQL y markdown. Partiendo de 4 bits en todas las capas, se aplicó un descenso greedy: en cada paso se elige la degradación de bits con menor daño medido por byte ahorrado hasta encajar en el presupuesto de tamaño. El resultado es un reparto no uniforme que concentra los 2 bits en las capas donde la cuantización agresiva causa menos perjuicio.

El autor añade además capas de "circuitos" residentes en pesos (`model-qwencoin-circuits.safetensors` y `model-leanify-circuits.safetensors`) asociadas a su ecosistema Qwencoin/Leanify. Se trata de artefactos auxiliares del autor, no de pesos del modelo, y no afectan a la inferencia estándar con MLX.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento multi-paso y matemáticas, heredados de Qwen3-32B (con el modo de pensamiento del modelo base, gestionado mediante etiquetas think en la plantilla).
- Generación de código y comprensión de lenguajes de programación, con perplejidad medida sobre código Python.
- Soporte de tool calling y function calling, siempre que la plantilla de chat y el runtime lo habiliten.
- Capacidad de agente y razonamiento multi-paso, supeditada al contexto de 32.768 tokens.
- Multilingüismo limitado: la model card solo declara inglés, aunque el modelo base Qwen3 es multilingüe; el rendimiento fuera del inglés no está verificado en esta cuantización.
- No incluye visión ni audio: es un modelo exclusivamente de texto.

## Casos de uso

- Asistente de código en local sobre Apple Silicon: con 13,00 GB de pesos, un Mac con 32 GB o más de memoria unificada puede ejecutar el modelo con `mlx_lm.generate` para autocompletado, revisión y generación de parches en un flujo de trabajo sin conexión.
- Chat conversacional de contexto medio: la ventana de 32.768 tokens permite gestionar conversaciones multi-turno con documentos adjuntos de decenas de páginas, adecuado para resúmenes y preguntas sobre contratos o informes.
- Prototipado de agentes con tool calling: el modelo puede integrarse en un bucle de agente que llame a APIs y ejecute comandos, usando el servidor OpenAI-compatible que ofrece el ecosistema del autor (`/v1`).
- Generación de SQL y consultas estructuradas: la calibración incluyó sondas de SQL y la perplejidad en código se mantiene razonable (4,5586 frente a 3,5031 en bf16), lo que lo hace utilizable para traducir lenguaje natural a consultas.
- Evaluación de metodologías de cuantización: investigadores que comparen estrategias de precisión mixta pueden usar este checkpoint como referencia reproducible, con histograma de bits y métricas de perplejidad publicadas.
- Despliegue de bajo coste en estaciones de trabajo Mac: para equipos que ya tienen hardware Apple y quieren un modelo de 32B sin GPU dedicada, esta es una de las pocas opciones de ese tamaño en formato MLX con licencia Apache 2.0.
- Filtrado y clasificación de texto por lotes: con throughput moderado y contexto largo, sirve para tareas de etiquetado y extracción sobre corpus en inglés.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos sobre los pesos enviados desquantizados a bf16 en GPU. La perplejidad se calcula en WikiText-2 test (32.704 tokens) y en un slice de código Python (8.176 tokens), secuencia 512.

| Modelo | Tamaño (GB) | bpw | WikiText-2 ppl | Python ppl |
|---|---|---|---|---|
| Referencia bf16 | – | 16 | 9,7287 | 3,5031 |
| Este repo (leCore mix) | 13,00 | 3,173 | 13,4162 | 4,5586 |
| MLX 3-bit estándar, grupo 64 | 14,33 | 3,500 | 39,0780 | 7,4644 |

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 80,0% | no disponible | no disponible |

El MMLU se evaluó con `lm-eval-harness` 0.4.9 sobre las primeras 10 preguntas de cada una de las 57 materias, por lo que el autor advierte de un ruido de muestreo de ±2 a 4 puntos. No se reportan resultados de HumanEval, GSM8K ni otras tareas downstream. La comparación con el MLX 3-bit estándar es favorable en perplejidad (13,42 frente a 39,08 en WikiText-2) con un tamaño menor, lo que respalda la metodología de reparto no uniforme de bits.

## Requisitos de hardware

- VRAM/RAM estimada: 13,00 GB de pesos; el autor indica un mínimo de 18 GiB de RAM/VRAM para el formato safetensors. En la práctica, con caché KV para 8.192 tokens hay que sumar varios GB adicionales.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o más (M1/M2/M3/M4 Pro, Max o Ultra). No está pensado para GPU NVIDIA; el formato MLX no se ejecuta en CUDA.
- Cabe en GPU de consumo: sí, en Macs de consumo con 32 GB o más. En un Mac de 36 GB el autor recomienda elevar el límite de memoria cableada de la GPU con `sudo sysctl iogpu.wired_limit_mb=30000`.
- Opciones de despliegue: `mlx-lm` (recomendado), `mlx_lm.generate` con `--max-kv-size` para controlar la caché; el ecosistema del autor ofrece `uvx qwencoin run` y un servidor OpenAI `/v1`. `vLLM` y `SGLang` se mencionan en la model card, pero no está verificado que carguen pesos MLX de forma nativa.
- Latencia y throughput: no disponibles. El autor no publica cifras de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-32B-lecore-mlx (este) | 32,76B | 32.768 | MLX mixta 2/3/4 bits, 13,00 GB | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3-32B (base) | 32,76B | 32.768 | bf16, ~65 GB | Apache 2.0 | Hugging Face, todos los runtimes |
| Qwen3-32B-lecore-GGUF | 32,76B | 32.768 | GGUF, 32,88 GB | Apache 2.0 | llama.cpp |
| Qwen3-32B-lecore-19g-mlx | 32,76B | 32.768 | MLX, 18,64 GB | Apache 2.0 | MLX |

La comparación relevante es con el propio modelo base y con las otras builds del mismo autor: la versión GGUF permite ejecución en llama.cpp y hardware más variado, mientras que esta build MLX es la más compacta del conjunto (13,00 GB frente a 18,64 GB y 32,88 GB). Frente a otras familias de 32B (por ejemplo, Llama 3.3 70B no es comparable por tamaño; Mistral Large no es abierto), no se dispone de datos de benchmarks en la información proporcionada para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Degradación medible de calidad: la perplejidad en WikiText-2 sube de 9,7287 (bf16) a 13,4162, un incremento del 38%; en código Python pasa de 3,5031 a 4,5586. Para tareas sensibles a la precisión, conviene validar contra el modelo base.
- Benchmarks incompletos: solo hay MMLU parcial (10 preguntas por materia) y no hay resultados de GSM8K, HumanEval ni otras tareas; el ruido de muestreo es de ±2 a 4 puntos.
- Idiomas: la model card solo declara inglés; el multilingüismo del modelo base no está verificado en esta cuantización y puede degradarse de forma desigual.
- Riesgo de alucinación: inherente al modelo base y potencialmente amplificado por la cuantización agresiva a 2 bits en 177 tensores lineales.
- Contexto: la ventana nativa es de 32.768 tokens; la extensión a 131.072 del modelo base no está garantizada con estos pesos y requiere configuración adicional.
- Licencia: Apache 2.0 permite uso comercial, pero el ecosistema Qwencoin/Leanify del autor añade artefactos auxiliares cuya licencia y propósito no están detallados; conviene revisarlos antes de usarlos en producción.
- Dependencia de hardware: el formato MLX limita el despliegue a Apple Silicon; no hay soporte CUDA verificado.
- Madurez: el repositorio tiene 32 descargas y 0 likes, lo que sugiere poca validación por parte de la comunidad; tratar como experimental.
- El aviso de la model card sobre "circuitos residentes en pesos" y verificación criptográfica es material promocional del autor y no forma parte del modelo estándar; no debe interpretarse como una garantía de calidad o seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3-32B-lecore-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-32B/blob/main/LICENSE
- Build GGUF del mismo autor: https://huggingface.co/staccs/Qwen3-32B-lecore-GGUF
- Build GGUF 19g: https://huggingface.co/staccs/Qwen3-32B-lecore-19g-GGUF
- Build MLX 19g: https://huggingface.co/staccs/Qwen3-32B-lecore-19g-mlx
- Build HRR: https://huggingface.co/staccs/Qwen3-32B-lecore-hrr
- Chat alojado del autor: https://aichat.fyi/?model=staccs/Qwen3-32B-lecore-mlx
- Colección Qwencoin: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Colección Leanify: https://huggingface.co/collections/staccs/leanify-6b14afe133d79537dcc10c04
