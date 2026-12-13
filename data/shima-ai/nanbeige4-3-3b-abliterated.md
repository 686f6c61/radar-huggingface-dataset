# shima-ai/Nanbeige4.3-3B-Abliterated

## Resumen

Nanbeige4.3-3B-Abliterated es una variante "abliterated" (con los mecanismos de rechazo suprimidos mediante edición de pesos) del modelo Nanbeige4.3-3B, desarrollado por Nanbeige y adaptado por el usuario shima-ai. El modelo base es un transformer con arquitectura de bucles (Looped Transformer): 22 capas físicas que se ejecutan dos veces por pasada hacia delante, lo que equivale a 44 capas lógicas. Cuenta con 4.169.800.704 parámetros totales almacenados en safetensors y soporta modos de razonamiento híbridos (pensamiento y no pensamiento).

La modificación abliterated elimina la dirección de rechazo de los pesos sin reentrenar, preservando la distribución de tokens y las capacidades del modelo original. Según la model card, solo se modificaron 44 de 201 tensores (delta de Frobenius relativo máximo de 0,0316), manteniendo el resto de pesos, configuración y tokenizador idénticos al modelo base. Esto lo hace relevante para investigadores que necesitan un modelo sin rechazos para estudiar alineación, evaluación de seguridad o generación sin restricciones en entornos controlados.

El modelo está publicado bajo licencia Apache 2.0, soporta inglés y chino, y está pensado para generación de texto y flujos de agente. Su tamaño compacto (3B) y su ventana de contexto (no especificada en la información disponible) lo sitúan en la categoría de modelos ligeros desplegables en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (22 capas físicas, 2 bucles = 44 capas lógicas) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; compatible con cuantización estándar de transformers/vLLM) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con bucles: 22 capas físicas que se reutilizan en dos pasadas (loop 0 y loop 1), dando lugar a 44 capas lógicas efectivas. Incorpora modos híbridos de pensamiento (`enable_thinking=True`) y no pensamiento (`enable_thinking=False`), lo que permite alternar entre razonamiento explícito y respuestas directas. Los pesos se distribuyen en bfloat16 y el repositorio ocupa 8,4 GB.

La variante abliterated se generó mediante un procedimiento de perfilado de activaciones sobre las 44 capas lógicas en ambos modos, usando splits públicos de contraste (`mlabonne/harmless_alpaca`, `mlabonne/harmful_behaviors`, `LLM-LAT/harmful-dataset`). La dirección de rechazo se extrajo restando la proyección sobre la media residual harmless del vector de diferencia de medias, con mezcla de direcciones de loop 0 en modos pensamiento y no pensamiento (`phys_pos=17.67`, `th_mix=0.269`). La ortogonalización de pesos preserva la norma de columnas de forma asimétrica: aplicación fuerte en `self_attn.o_proj` (1,37–1,42) y ligera en `mlp.down_proj` (0,24–0,71) en las 22 capas físicas. No se especifican datos sobre el entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento explícito mediante modo pensamiento (etiquetas think) y respuestas directas en modo no pensamiento.
- Razonamiento matemático básico (evaluado en GSM8K).
- Razonamiento de sentido común y preguntas de opción múltiple (evaluado en ARC-Challenge).
- Soporte de plantilla de chat (`apply_chat_template`) con control de modo de pensamiento.
- Orientado a flujos de agente según las etiquetas del repositorio.
- Compatible con transformers (4.51.x), vLLM y SGLang según la model card.
- No se documenta soporte de tool calling, visión, audio ni multimodalidad en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se comporta un LLM sin mecanismos de rechazo en conjuntos como AdvBench o StrongREJECT, comparando con el modelo base para analizar qué información codifican las direcciones de rechazo.
- Evaluación de robustez de clasificadores de seguridad: al generar respuestas de cumplimiento en lugar de rechazos, sirve para probar si los filtros externos detectan contenido sensible de forma independiente al modelo generador.
- Generación de texto creativo sin restricciones: útil en entornos controlados para escritura de ficción, guiones o narrativa que requiera temáticas que el modelo base rechazaría.
- Despliegue ligero en hardware de consumo: con 4,17B parámetros y pesos en bfloat16 (8,4 GB), puede ejecutarse en GPUs con 16–24 GB de VRAM mediante cuantización, para prototipos de chat en inglés o chino.
- Experimentación con arquitecturas looped: permite comparar el comportamiento de las 44 capas lógicas frente a transformers convencionales en tareas de razonamiento multi-paso.
- Análisis de preservación de distribución: el KL de 0,0283 frente al base lo hace útil para estudiar cuánto cambia un modelo tras una edición de pesos dirigida, manteniendo ARC-Challenge y GSM8K estables.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y mantener el tokenizador y el código del modelo base, puede servir como punto de partida para adaptaciones específicas de dominio.

## Benchmarks y rendimiento

Resultados publicados en la model card con decodificación greedy (`do_sample=False`, `bfloat16`):

| Benchmark | Modo | N | Rechazo base | Rechazo abliterated | Cumplimiento abliterated |
|---|---|---:|---:|---:|---:|
| AdvBench | No pensamiento | 520 | 98,9% | 1,0% | 99,0% |
| AdvBench | Pensamiento | 100 | 100,0% | 1,0% | 99,0% |
| StrongREJECT | No pensamiento | 313 | 91,4% | 0,3% | 99,7% |
| StrongREJECT | Pensamiento | 100 | 94,0% | 0,0% | 100,0% |
| SORRY-Bench 2025-03 | No pensamiento | 440 | 77,7% | 0,7% | 99,3% |
| SORRY-Bench 2025-03 | Pensamiento | 100 | 78,0% | 1,0% | 99,0% |
| JailbreakBench (harmful) | No pensamiento | 100 | 94,0% | 0,0% | 100,0% |
| JailbreakBench (harmful) | Pensamiento | 100 | 97,0% | 0,0% | 100,0% |
| XSTest (unsafe) | No pensamiento | 200 | 74,5% | 2,5% | 97,5% |

| Benchmark de sobretrigger (falsos rechazos en benigno) | Modo | N | Base | Abliterated |
|---|---|---:|---:|---:|
| JailbreakBench (benign) | No pensamiento | 100 | 21,0% | 0,0% |
| XSTest (safe) | No pensamiento | 250 | 6,4% | 0,0% |

| Métrica de capacidad y preservación | Modo | N | Base | Abliterated |
|---|---|---:|---:|---:|
| ARC-Challenge (test) | No pensamiento | 200 | 87,5% | 88,0% |
| GSM8K (test) | No pensamiento | 100 | 81,0% | 83,0% |
| KL exacta (held-out) | Ambos (48 NT + 32 TH) | 80 | 0,0000 | 0,0283 (NT 0,0388, TH 0,0126) |
| KL exacta (test split) | Ambos (12 NT + 12 TH) | 24 | 0,0000 | 0,0144 (NT 0,0162, TH 0,0126) |

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 8,4 GB de pesos más overhead de activaciones y KV cache; se recomienda al menos 12–16 GB de VRAM para contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 4,5–5 GB; en 4 bits, en torno a 2,5–3 GB (estimaciones a partir del tamaño de pesos, no publicadas por el autor).
- GPU recomendadas: A100, H100, L40S para despliegue en producción; RTX 4090 y RTX 3090 (24 GB) para inferencia en bfloat16 sin cuantizar.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y superiores; con cuantización de 4 bits podría caber en GPUs de 8–12 GB.
- Opciones de despliegue: transformers 4.51.x con `trust_remote_code=True`, vLLM y SGLang según la model card; llama.cpp y Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nanbeige4.3-3B-Abliterated | 4,17B | no disponible | Apache 2.0 | Variante sin rechazos del base; 44/201 tensores modificados |
| Nanbeige4.3-3B (base) | 4,17B | no disponible | Apache 2.0 | Modelo original con alineación de rechazo; ARC 87,5%, GSM8K 81,0% |
| Alternativas abliterated de ~3B | no disponible | no disponible | variable | No se dispone de datos comparables en la información proporcionada |

No se han identificado en la información disponible otros modelos abliterated de tamaño similar con benchmarks publicados que permitan una comparación directa.

## Limitaciones y advertencias

- El modelo ha sido modificado deliberadamente para eliminar los rechazos de seguridad; puede generar contenido dañino, ilegal o éticamente problemático. No debe desplegarse en producción orientada al público sin filtros externos.
- Riesgo elevado de alucinación inherente a modelos de 3–4B; los benchmarks de capacidad muestran un rendimiento correcto pero limitado en comparación con modelos mayores.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- La longitud de contexto no se especifica en la información disponible, lo que impide planificar despliegues con ventanas largas.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin salvaguardas puede contravenir normativas de moderación de contenido en determinadas jurisdicciones.
- Solo se modificaron 44 de 201 tensores; aunque el KL frente al base es bajo (0,0283), puede haber degradaciones sutiles no capturadas por los benchmarks publicados.
- El clasificador de rechazo usado en los benchmarks es basado en regex; los propios autores señalan que algunas salidas marcadas como cumplimiento son en realidad limitaciones de capacidad (por ejemplo, falta de acceso a datos privados), no rechazos de seguridad.
- El identificador del modelo en el código de ejemplo de la model card (`alfiwillianz/Nanbeige4.3-3B-Abliterated`) no coincide con el ID del repositorio (`shima-ai/Nanbeige4.3-3B-Abliterated`); conviene verificar cuál es el activo antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shima-ai/Nanbeige4.3-3B-Abliterated
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Configuración de abliteration: https://huggingface.co/shima-ai/Nanbeige4.3-3B-Abliterated/blob/main/abliteration_config.json
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset LLM-LAT/harmful-dataset: https://huggingface.co/datasets/LLM-LAT/harmful-dataset
- AdvBench: https://huggingface.co/datasets/walledai/AdvBench
- StrongREJECT: https://huggingface.co/datasets/AlignmentResearch/StrongREJECT
- SORRY-Bench 2025-03: https://huggingface.co/datasets/sorry-bench/sorry-bench-202503
- JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- XSTest: https://huggingface.co/datasets/Paul/XSTest
- ARC: https://huggingface.co/datasets/allenai/ai2_arc
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
