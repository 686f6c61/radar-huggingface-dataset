# Xylolabs/Qwen3.5-9B-MLX-3bit

## Resumen

Qwen3.5-9B-MLX-3bit es una cuantización de 3 bits en formato MLX affine del modelo Qwen/Qwen3.5-9B, publicada por Xylolabs para su ejecución en Apple Silicon con memoria limitada. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un modelo causal de lenguaje con codificador de visión que combina atención lineal Gated DeltaNet con atención con compuertas (Gated Attention) en una arquitectura híbrida de 32 capas y 8.953.803.264 parámetros. Esta versión cuantizada reduce el peso a 4,69 GB (4,65 bits por peso), lo que permite desplegar un modelo de 9B en equipos Mac con 8-16 GB de memoria unificada.

La relevancia de esta ficha radica en que la cuantización a 3 bits es un compromiso agresivo: mantiene una divergencia KL de 0,062546 frente al BF16 en WikiText-2 y un 88,67 % de acuerdo top-1, pero degrada ligeramente la coherencia en comparación con las variantes de 4, 6 y 8 bits del mismo autor. El modelo base Qwen3.5-9B destaca por su fusión temprana visión-lenguaje, su soporte para 201 idiomas y dialectos y un entrenamiento con RL escalado a entornos multiagente.

Esta ficha describe tanto la versión cuantizada MLX como las capacidades heredadas del modelo base, indicando explícitamente qué datos provienen de la model card del cuantizador y cuáles del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrida Gated DeltaNet + Gated Attention, 32 capas |
| Parametros totales | 8.953.803.264 (9B) |
| Parametros activos | no disponible (no se especifica configuración MoE en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit MLX affine (4,65 bpw); precisiones mixtas: 4/3-bit en atención y capas sensibles, 3-bit en proyecciones MLP, 6-bit en embeddings y LM head, BF16 en RMSNorms |
| Idiomas soportados | 201 idiomas y dialectos (según model card del modelo base); lista concreta no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), un único archivo `model.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura híbrida con un layout de 8 bloques, cada uno compuesto por 3 subcapas Gated DeltaNet seguidas de 1 subcapa Gated Attention, todas con FFN. La dimensión oculta es 4096, el FFN intermedio es 12288 y el vocabulario tiene 248320 tokens (con padding). Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; Gated Attention usa 16 cabezas para Q y 4 para KV con dimensión 256 y RoPE de 64 dimensiones. Esta combinación busca alto throughput y baja latencia frente a un transformer denso equivalente.

El entrenamiento del modelo base incluye preentrenamiento y postentrenamiento con RL escalado a entornos de millones de agentes, con fusión temprana de tokens multimodales (visión y texto) y cobertura de 201 idiomas. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO. La versión de Xylolabs aplica cuantización post-entrenamiento con Full-Hessian 2-pass OBS, refit Gauss-Seidel y reconstrucción por bloques, con evaluación de divergencia KL frente al BF16 en WikiText-2 y un conjunto held-out.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Comprensión visual: el modelo base integra un codificador de visión con fusión temprana, por lo que hereda capacidades de razonamiento sobre imágenes (la cuantización MLX puede degradar esta capacidad; no se han publicado evaluaciones multimodales de la versión 3-bit).
- Razonamiento, código y agentes: la model card del modelo base reporta paridad con Qwen3 y superioridad frente a Qwen3-VL en benchmarks de razonamiento, código, agentes y comprensión visual.
- Soporte multilingüe amplio: 201 idiomas y dialectos.
- Capacidad de agentes multi-step y orquestación de entornos, derivada del entrenamiento con RL a escala de millones de agentes.
- Tool calling / function calling: no se detalla explícitamente en la información proporcionada, aunque el modelo base está orientado a agentes.
- Modo thinking: no se especifica en la información disponible.

## Casos de uso

- Asistente local en Mac con memoria limitada: ejecutar un modelo de 9B en un MacBook con 8-16 GB de memoria unificada usando `mlx-lm`, adecuado para prototipado offline y privacidad de datos sin depender de la nube.
- Generación de código en local para desarrolladores: el modelo base reporta buen rendimiento en benchmarks de código; la versión 3-bit permite integrarlo en flujos de trabajo con `mlx_lm.generate` para autocompletado y explicación de fragmentos.
- Procesamiento de documentación multilingüe: con 201 idiomas soportados, puede usarse para resumir y traducir documentación técnica en entornos donde no se quiere enviar datos a APIs externas.
- Razonamiento sobre imágenes en dispositivos Apple: el codificador de visión del modelo base permite describir capturas o diagramas, aunque la cuantización 3-bit debe validarse empíricamente antes de usarse en producción.
- Chat conversacional de bajo consumo: para aplicaciones de escritorio o CLI en Mac que requieren respuestas multi-turno con huella de memoria reducida (4,69 GB de pesos).
- Evaluación y experimentación académica: comparar el impacto de la cuantización 3-bit frente a 4/6/8-bit usando las métricas KL y top-1 publicadas por el autor, como base para estudios de compresión de modelos.

## Benchmarks y rendimiento

Datos de la model card del cuantizador (divergencia KL y acuerdo top-1 frente a Qwen3.5-9B BF16, step=1024):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 9,515 | 0,000573 | 99,05 | 0,000343 | 98,65 | 7/7 |
| Xylolabs MLX 6-bit | 7,276 | 0,003068 | 97,27 | 0,002201 | 97,57 | 6/7 |
| Xylolabs MLX 4-bit | 5,700 | 0,024386 | 92,22 | 0,027930 | 92,30 | 7/7 |
| Xylolabs MLX 3-bit | 4,69 | 0,062546 | 88,667 | 0,082314 | 87,720 | 6/7 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta versión cuantizada ni para el modelo base Qwen3.5-9B.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,69 GB solo para pesos en 3-bit; con overhead de ejecución en MLX, se recomienda al menos 8 GB de memoria unificada y idealmente 16 GB para contextos largos.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante la librería `mlx-lm`.
- GPU dedicadas (NVIDIA A100, H100, RTX 4090): no aplicable directamente, ya que el formato es MLX y no es compatible con CUDA sin conversión previa.
- Cabe en GPU de consumo Apple: sí, en equipos con 8 GB o más de memoria unificada; en 16 GB se puede ampliar el contexto.
- Opciones de despliegue: `mlx-lm` (recomendado, `pip install -U mlx-lm`), con comando `mlx_lm.generate --model Xylolabs/Qwen3.5-9B-MLX-3bit --prompt "..."`. No se indica soporte para vLLM, llama.cpp, Ollama o TGI en formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-MLX-3bit | 8,95B | no disponible | 3-bit MLX (4,65 bpw) | apache-2.0 | Hugging Face, 368 descargas |
| Xylolabs/Qwen3.5-9B-MLX-4bit | 8,95B | no disponible | 4-bit MLX | apache-2.0 | Hugging Face |
| Xylolabs/Qwen3.5-9B-MLX-6bit | 8,95B | no disponible | 6-bit MLX | apache-2.0 | Hugging Face |
| Xylolabs/Qwen3.5-9B-MLX-8bit | 8,95B | no disponible | 8-bit MLX | apache-2.0 | Hugging Face |

La comparativa más directa es con las otras cuantizaciones del mismo autor: la 3-bit sacrifica aproximadamente 4 puntos de acuerdo top-1 en WikiText-2 (88,67 % frente a 92,22 % de la 4-bit) y multiplica por 2,5 la KL (0,0625 frente a 0,0244) a cambio de ahorrar unos 1 GB de memoria. No se dispone de datos para comparar con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits degrada la fidelidad frente al BF16: KL de 0,062546 en WikiText-2 y 0,082314 en held-out, con un 88,67 % y 87,72 % de acuerdo top-1 respectivamente; no es adecuada para tareas que requieran máxima precisión.
- El "answer check" de la versión 3-bit es 6/7, frente a 7/7 de las versiones 4-bit y 8-bit, lo que sugiere fallos ocasionales en preguntas de verificación.
- Riesgo de alucinación inherente al modelo base, potencialmente amplificado por la cuantización agresiva.
- No se han publicado evaluaciones de la versión 3-bit en tareas multimodales, de código o de agentes; las capacidades heredadas del modelo base deben validarse empíricamente.
- La longitud de contexto no está especificada en la información disponible; no se debe asumir un valor concreto.
- La lista completa de idiomas soportados no está disponible, solo el dato agregado de 201 idiomas y dialectos.
- Licencia apache-2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen3.5-9B por si hubiera condiciones adicionales no reflejadas en la model card del cuantizador.
- Formato MLX exclusivo para Apple Silicon: no es directamente desplegable en CUDA ni en CPU x86 sin conversión.
- La model card del cuantizador incluye la model card del modelo base "verbatim"; parte de la información (arquitectura, idiomas) proviene del upstream y no ha sido validada de forma independiente para esta cuantización.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Repositorio del método de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
