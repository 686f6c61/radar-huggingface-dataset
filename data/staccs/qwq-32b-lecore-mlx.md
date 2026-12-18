# staccs/QwQ-32B-lecore-mlx

## Resumen

staccs/QwQ-32B-lecore-mlx es una compilación cuantizada (denominada "open bake" por su autor) del modelo Qwen/QwQ-32B, publicada por el usuario staccs. Se distribuye en formato MLX safetensors con cuantización de 3 bits por defecto y está pensada para ejecutarse en Apple Silicon mediante la librería mlx-lm. El repositorio ocupa 16,0 GB en disco y los pesos cuantizados suman aproximadamente 12,99 GB repartidos en tres ficheros safetensors.

El modelo base Qwen/QwQ-32B es un transformer denso de la familia Qwen2 (Qwen2ForCausalLM) orientado a razonamiento y generación de texto conversacional. Esta variante aplica una asignación de bits no uniforme por tensor ("leCore Unicron mix"): la mayoría de las capas lineales se cuantizan a 2 o 3 bits, con los embeddings a 4 bits y el lm_head a 6 bits, buscando un equilibrio entre tamaño y perplejidad.

Su relevancia es limitada y experimental: la propia model card reconoce que el repositorio está en estado "pending bake", que no se ha ejecutado una carga completa con from_pretrained y que varias comprobaciones de conformidad (SHA-256, Leanify, node-invariant) están pendientes o fallidas. Es, por tanto, un artefacto de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen2 (Qwen2ForCausalLM, model_type: qwen2) |
| Parametros totales | No disponible (el recuento del repositorio no está verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | MLX affine 3-bit (grupo 64); mezcla leCore con tensores a 2, 3, 4 y 6 bits; histograma lineal: 157 tensores a 2 bits, 218 a 3 bits, 73 a 4 bits, 0 a 8 bits |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 3 ficheros, ~12,99 GB de pesos |

## Arquitectura y entrenamiento

El modelo base Qwen/QwQ-32B emplea una arquitectura transformer densa de la familia Qwen2, con atención estándar y sin mezcla de expertos. El repositorio no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos no están disponibles en la información proporcionada.

La innovación técnica de esta variante reside en el esquema de cuantización. Cada tensor lineal del decodificador se cuantizó de forma individual (MLX affine, grupo 64) a 2, 3 y 4 bits, midiendo el daño como KL(fp16 || cuantizado) sobre una mezcla de calibración (3066 tokens de WikiText-2 train, 1022 tokens de código Python y una sonda estructurada de prosa, código, SQL y markdown). Los bits se asignaron de forma voraz: se parte de 4 bits en todas las capas y se aplica repetidamente la degradación con menor daño por byte ahorrado hasta ajustar el presupuesto de tamaño. La conversión se realizó con mlx_lm.convert y un quant_predicate por capa. El resultado es una mezcla heterogénea de precisión que reduce el tamaño a ~12,99 GB (3,172 bpw) frente a los 14,34 GB (3,500 bpw) de una cuantización MLX 3-bit estándar.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen/QwQ-32B.
- Razonamiento de múltiples pasos y modo de pensamiento (etiquetas think), característico de la familia QwQ.
- Generación de código y matemáticas, coherente con el perfil del modelo base.
- Soporte de plantilla de chat (chat_template.jinja incluida en el repositorio).
- Ejecución local en Apple Silicon mediante mlx-lm.
- Capacidades multilingües: limitadas al inglés según la metadata del repositorio.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Experimentación con cuantización extrema en Apple Silicon: el modelo permite evaluar el impacto de una mezcla de 2/3/4 bits sobre la perplejidad y la calidad de generación en un Mac con 24-36 GB de memoria unificada, usando mlx_lm.generate.
- Investigación sobre asignación de bits por tensor: sirve como caso de estudio reproducible para comparar el esquema leCore frente a la cuantización MLX 3-bit estándar, con métricas de perplejidad ya publicadas (WikiText-2 y código Python).
- Prototipado local de asistentes conversacionales en inglés: con 12,99 GB de pesos cabe en equipos Apple Silicon de 24 GB o más, permitiendo pruebas de chat y razonamiento sin GPU dedicada.
- Evaluación de robustez de cuantizaciones agresivas: útil para medir la degradación en tareas de razonamiento (MMLU 5-shot reportado en 77,2 % sobre subconjunto) antes de decidir si una cuantización de 3 bits es aceptable para un despliegue.
- Docencia y demostraciones de inferencia local: el flujo de instalación con mlx-lm y el ajuste de iogpu.wired_limit_mb permiten ilustrar cómo gestionar memoria unificada en macOS.
- Banco de pruebas para pipelines de conversión: el repositorio documenta el proceso de conversión con quant_predicate, útil como referencia para construir cuantizaciones personalizadas de otros modelos Qwen2.

No se recomienda su uso en producción sin validar antes la carga completa con from_pretrained, dado el estado "pending bake" declarado por el autor.

## Benchmarks y rendimiento

Los datos publicados por el autor se midieron sobre los pesos exactos distribuidos, dequantizados a bf16 en GPU. La perplejidad se calculó sobre WikiText-2 test (32704 tokens) y una porción distinta de código Python (8176 tokens), con secuencia 512.

| Modelo | Tamano (GB, pesos) | bpw | WikiText-2 ppl | Python-code ppl |
|---|---|---|---|---|
| Referencia bf16 | – | 16 | 7,6332 | 3,4185 |
| Este repositorio (leCore Unicron mix) | 12,99 | 3,172 | 12,9810 | 4,7021 |
| MLX 3-bit estándar, grupo 64 | 14,34 | 3,500 | 11,3413 | 4,3705 |

Benchmarks con lm-eval-harness 0.4.9 sobre los pesos distribuidos dequantizados a bf16:

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repositorio) | 77,2 % | – | – |

Notas del autor: MMLU se evaluó sobre las primeras 10 preguntas de cada una de las 57 materias, y GSM8K sobre los primeros 100 problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). Al ser subconjuntos, el autor advierte de un ruido de muestreo de ±2-4 puntos. No se ejecutaron benchmarks de tareas downstream adicionales.

## Requisitos de hardware

- VRAM/memoria estimada: ~12,99 GB de pesos; ~14,10 GB totales según la tabla del autor. Cabe en 24 GB, 36 GB y 128 GB (Strix Halo) según el propio repositorio.
- GPU recomendadas: Apple Silicon con memoria unificada de 24 GB o superior (Mac con 36 GB puede requerir elevar el límite de memoria cableada de la GPU con `sudo sysctl iogpu.wired_limit_mb=30000`).
- Compatibilidad con GPU consumer NVIDIA: no disponible; el formato es MLX safetensors y solo se documenta ejecución con mlx-lm en Apple Silicon. El autor menciona soporte futuro vía TensorFold (ROCm, MLX, MPS) en PRs abiertos, sin tokens generados todavía desde ningún checkpoint.
- Opciones de despliegue: mlx-lm (documentado). vLLM, llama.cpp, Ollama o TGI no están soportados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/QwQ-32B-lecore-mlx | No disponible (base QwQ-32B, ~32B nominales) | No disponible | MMLU 5-shot 77,2 % (subconjunto); ppl WikiText-2 12,98 | Apache 2.0 | MLX safetensors, solo Apple Silicon |
| Qwen/QwQ-32B (base) | ~32B (nominal) | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | safetensors estándar, multiplataforma |
| MLX 3-bit estándar de QwQ-32B | ~32B (nominal) | No disponible | ppl WikiText-2 11,34; Python 4,37 | Apache 2.0 | MLX safetensors |

La comparativa se limita al modelo base y a la cuantización MLX 3-bit estándar, únicos datos presentes en la información proporcionada. No se dispone de datos de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Estado experimental: la model card declara "pending bake" y el autor retira afirmaciones previas sobre circuitos SHA-256, QWork/1 o Leanify/1 en los pesos. La comprobación forward-reads-circuit figura como fallida y varias conformidades están pendientes.
- Carga no verificada: no se ha ejecutado una carga completa con from_pretrained (no existe STOCK-LOAD.json) y el checkpoint no tiene mapa de pesos.
- Cuantización agresiva: la mezcla incluye 157 tensores lineales a 2 bits, lo que degrada la perplejidad (12,98 frente a 11,34 de la cuantización MLX 3-bit estándar) y puede afectar a tareas de razonamiento y código.
- Riesgo de alucinación: inherente al modelo base Qwen/QwQ-32B y acentuado por la cuantización; el autor recomienda comprobar las salidas en el caso de uso propio.
- Idiomas: solo inglés según la metadata; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el estado experimental y la falta de validación desaconsejan su uso en producción sin pruebas propias.
- Plataforma: solo mlx-lm en Apple Silicon; no hay soporte documentado para CUDA, ROCm ni otros backends.
- Benchmarks parciales: MMLU se midió sobre subconjuntos (10 preguntas por materia), con ruido de ±2-4 puntos; GSM8K no tiene resultados publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/QwQ-32B-lecore-mlx
- Modelo base: https://huggingface.co/Qwen/QwQ-32B
- PRs de TensorFold mencionados en la model card: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Sitio del autor citado en la model card: https://fullstacc.fun
- Los resultados de búsqueda web sobre "STACCS" corresponden a un juego de cartas homónimo y no guardan relación con este modelo.
