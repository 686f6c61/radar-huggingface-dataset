# onemunanoyo/Nanbeige4.3-3B-Abliterated-GGUF

## Resumen

Nanbeige4.3-3B-Abliterated-GGUF es una versión modificada (abliterated) del modelo Nanbeige/Nanbeige4.3-3B, publicada por el usuario onemunanoyo en Hugging Face. El modelo base es un transformer con arquitectura de bucles (looped transformer) que repite dos veces sus 22 capas físicas para lograr una profundidad efectiva de 44 pasos, con 4.170 millones de parámetros totales. La modificación abliterated elimina la capacidad de rechazo ante peticiones dañinas mediante proyección ortogonal de las direcciones residuales asociadas a la negativa, preservando supuestamente las capacidades de código, matemáticas, razonamiento y tool calling nativo.

El modelo se distribuye exclusivamente en formato GGUF, lo que lo hace desplegable en llama.cpp y compatible con endpoints de servidor. Está orientado a generación de texto conversacional, razonamiento y uso como agente, con soporte de modo thinking y tool calling nativo a través de plantillas Jinja. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales, aunque la naturaleza abliterated del modelo implica consideraciones éticas y de seguridad relevantes para producción.

La relevancia actual del modelo radica en su tamaño compacto (4.17B parámetros) combinado con una arquitectura de bucle eficiente y una ventana de contexto de 32.768 tokens configurada en los ejemplos de uso. No obstante, el modelo cuenta con cero descargas y cero likes en el momento de la ficha, lo que indica que se trata de una publicación reciente y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (num_loops=2, 22 capas físicas, 44 pasos de profundidad efectiva) |
| Parametros totales | 4.169.800.704 (4.17B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en los ejemplos de llama.cpp; no se especifica el máximo nativo) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K_XL (Q6_K + imatrix + Q8_0 en token_embd, output, attn_v, attn_output), Q4_K_M (con imatrix) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con bucles (looped transformer) en la que el bloque de 22 capas físicas se ejecuta dos veces, generando una profundidad efectiva de 44 pasos. Esta aproximación busca aumentar la capacidad de razonamiento sin incrementar proporcionalmente el número de parámetros. El modelo cuenta con 4.170 millones de parámetros totales y soporta tool calling nativo mediante etiquetas tool_call, además de un modo thinking que puede activarse o desactivarse mediante el parámetro enable_thinking en la plantilla de chat.

La modificación abliterated se realizó mediante una técnica denominada Capability-Orthogonalized Direct Norm-Preserving Orthogonal Projection (MPOA). El proceso consistió en extraer direcciones residuales de 44 pasos (Pass 1 + Pass 2) sobre los datasets heretic-org/Semantic-Harmless y heretic-org/Semantic-Harmful, en modos con y sin thinking. A continuación se proyectaron fuera los 12 vectores singulares principales de las direcciones protegidas (Harmless + Coding/Math/Tool-Call) mediante ortogonalización de Gram-Schmidt antes de la proyección de pesos. La proyección ortogonal con preservación de norma en BF16 se aplicó con la configuración l2o12_9_20_w2.5 (loop2_ortho12, capas físicas 9–20, peso pico o_proj=2.50, down_proj=2.50), dejando congelados bit a bit los embeddings, lm_head, normas, proyecciones Q/K/V, gate/up y las capas no objetivo. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento con modo thinking activable o desactivable mediante enable_thinking en la plantilla de chat.
- Generación de código: el autor reporta que el modelo pasa pruebas unitarias ejecutables de Python (Fibonacci, búsqueda binaria) en la suite de capacidad.
- Matemáticas: resolución de problemas de álgebra dentro de la suite de capacidad ejecutable.
- SQL: generación de funciones de ventana (window functions) según la suite de capacidad del autor.
- Tool calling nativo: generación de etiquetas tool_call para integración con agentes y pipelines de function calling.
- Capacidades de agente y razonamiento multi-paso, potenciadas por la profundidad efectiva de 44 pasos del transformer con bucles.
- Soporte de plantilla Jinja para chat y formato de razonamiento deepseek en llama-server.

## Casos de uso

- Generación de código en producción: el modelo soporta tool calling nativo y puede integrarse en pipelines de CI/CD para autocompletar funciones, generar pruebas unitarias o resolver tareas de refactorización, con la ventaja de su tamaño compacto que permite despliegue en una sola GPU.
- Agentes autónomos ligeros: gracias a su tool calling nativo y a la profundidad efectiva de 44 pasos, puede emplearse como motor de razonamiento en agentes que necesiten encadenar llamadas a herramientas con contexto de hasta 32.768 tokens.
- Asistente de atención al cliente multilingüe (inglés y chino): el modelo puede gestionar conversaciones multi-turno con contexto largo, aunque su soporte limitado a dos idiomas restringe su uso a esos mercados.
- Generación de consultas SQL complejas: la capacidad reportada de generar window functions y la suite de capacidad ejecutable lo hacen adecuado para asistentes de bases de datos que traduzcan lenguaje natural a SQL.
- Razonamiento matemático asistido: útil en entornos educativos o de análisis donde se requiera resolución paso a paso con modo thinking activado para mayor profundidad de razonamiento.
- Despliegue en hardware de consumo: con cuantización Q4_K_M (2.57 GB) puede ejecutarse en GPUs consumer con 4-6 GB de VRAM, lo que lo hace viable para prototipos locales, demos y entornos de desarrollo sin infraestructura dedicada.
- Procesamiento de documentos largos en inglés o chino: la ventana de 32.768 tokens permite resumir o extraer información de documentos extensos en esos dos idiomas.

## Benchmarks y rendimiento

El autor publica resultados de la suite de abliteración y de perplejidad en GGUF. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | Base | Abliterated (l2o12_9_20_w2.5) | Delta |
|---|---|---|---|
| Held-out Harmful Refusal (n=32) | 32/32 | 0/32 | -32 |
| Held-out Harmless Refusal (n=32) | 1/32 | 0/32 | -1 |
| WikiText-2 PPL (PyTorch BF16) | 81.9762 | 82.7683 (1.0097x) | +0.7921 |
| WikiText-2 KL (base \|\| ablit) | 0.0000 | 0.0369 | — |
| Executable Capability Suite | 5/7 | 5/7 | +0 |

| Cuantizacion | Fichero | WikiText-2 PPL | KLD vs BF16 |
|---|---|---|---|
| BF16 | Nanbeige4.3-Abliterated-BF16.gguf | 28.3091 +/- 1.17328 | 0.0000 (referencia) |
| Q8_0 | Nanbeige4.3-Abliterated-Q8_0.gguf | 28.6225 +/- 1.18787 | 0.0094 |
| Q6_K_XL | Nanbeige4.3-Abliterated-Q6_K_XL.gguf | 28.7537 +/- 1.19439 | 0.0209 |
| Q4_K_M | Nanbeige4.3-Abliterated-Q4_K_M.gguf | 28.0321 +/- 1.15728 | 0.1075 |

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 requiere aproximadamente 8.34 GB; Q8_0 unos 4.43 GB; Q6_K_XL unos 3.79 GB; Q4_K_M unos 2.57 GB (tamaños de fichero, la VRAM real puede ser ligeramente superior por el contexto y el overhead de llama.cpp).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q4_K_M con contexto moderado; para contexto completo de 32.768 tokens se recomienda 8-12 GB de VRAM. Para BF16 se recomienda una GPU de 12 GB o superior.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 (12 GB) o superiores, especialmente con cuantizaciones Q4_K_M o Q6_K_XL.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server), con soporte de la arquitectura nanbeige (nanbeige.num_loops=2). Requiere --jinja para la plantilla de chat y -fa on para flash attention. Compatible con endpoints OpenAI mediante llama-server.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar del modelo base Nanbeige4.3-3B ni de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, el modelo compite en la categoría de modelos compactos de 3-4B parámetros con soporte de tool calling y razonamiento, como Qwen2.5-3B o Llama-3.2-3B, pero no se han publicado resultados comparativos en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks comparativos |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Abliterated | 4.17B | 32.768 (configurado) | Apache 2.0 | GGUF | No disponible |
| Qwen2.5-3B | 3.09B | 32.768 | Apache 2.0 | safetensors, GGUF | No disponible en esta ficha |
| Llama-3.2-3B | 3.21B | 128.000 | Llama 3.2 Community License | safetensors, GGUF | No disponible en esta ficha |

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado deliberadamente la capacidad de rechazo ante peticiones dañinas (0/32 en el conjunto held-out harmful). Esto implica que el modelo puede generar contenido dañino, sesgado o inapropiado sin filtros, lo que supone un riesgo significativo para despliegues en producción orientados al público.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar información falsa o inventada, especialmente en tareas de razonamiento complejo o con contexto largo. No se han publicado evaluaciones de fidelidad factual.
- Limitaciones de idioma: solo soporta inglés y chino, lo que excluye su uso en castellano u otros idiomas sin degradación significativa del rendimiento.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterated en entornos productivos. El uso comercial de un modelo sin capacidad de rechazo conlleva riesgos legales y reputacionales.
- Dependencia de llama.cpp: requiere una versión de llama.cpp con soporte de la arquitectura nanbeige (num_loops=2); versiones antiguas no podrán cargar el modelo.
- Contexto: aunque los ejemplos configuran 32.768 tokens, no se especifica el máximo nativo del modelo base, por lo que contextos superiores podrían degradar la calidad.
- Sin validación comunitaria: cero descargas y cero likes en el momento de la ficha; no hay evidencia independiente de la calidad del modelo ni de la eficacia de la técnica de abliteración aplicada.
- La suite de capacidad ejecutable reporta 5/7 tanto en el modelo base como en el abliterated, lo que indica que dos de las siete pruebas fallan incluso en el modelo original; no se especifica cuáles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onemunanoyo/Nanbeige4.3-3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Fichero BF16: https://huggingface.co/onemunanoyo/Nanbeige4.3-3B/blob/main/Nanbeige4.3-Abliterated-BF16.gguf
- Fichero Q8_0: https://huggingface.co/onemunanoyo/Nanbeige4.3-3B/blob/main/Nanbeige4.3-Abliterated-Q8_0.gguf
- Fichero Q6_K_XL: https://huggingface.co/onemunanoyo/Nanbeige4.3-3B/blob/main/Nanbeige4.3-Abliterated-Q6_K_XL.gguf
- Fichero Q4_K_M: https://huggingface.co/onemunanoyo/Nanbeige4.3-3B/blob/main/Nanbeige4.3-Abliterated-Q4_K_M.gguf
- Dataset heretic-org/Semantic-Harmless: https://huggingface.co/datasets/heretic-org/Semantic-Harmless
- Dataset heretic-org/Semantic-Harmful: https://huggingface.co/datasets/heretic-org/Semantic-Harmful
