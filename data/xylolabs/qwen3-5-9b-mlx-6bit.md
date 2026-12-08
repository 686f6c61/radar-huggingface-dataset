# Xylolabs/Qwen3.5-9B-MLX-6bit

## Resumen

Qwen3.5-9B-MLX-6bit es una cuantizacion en formato MLX affine de 6 bits del modelo Qwen/Qwen3.5-9B, publicada por Xylolabs para su ejecucion en Apple Silicon. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un modelo causal con codificador de vision de aproximadamente 9.000 millones de parametros que combina una arquitectura hibrida de Gated Delta Networks (atencion lineal) con atencion con compuertas, orientada a inferencia de alto rendimiento en tareas de razonamiento, codigo, agentes y comprension visual.

Esta variante concreta no modifica el modelo base: aplica cuantizacion de 6 bits con grupo de tamano 64 sobre las proyecciones de atencion, recurrencia y MLP, mantiene embeddings y LM head en 8 bits y los RMSNorm en BF16, usando una tecnica de cuantizacion OBS de dos pasadas con reconstruccion por bloques. El resultado ocupa 7,276 GB en disco (6,50 bits por peso) y conserva una divergencia KL de 0,003068 frente al modelo BF16 en WikiText-2, con un 97,27 % de acuerdo top-1.

Es relevante ahora porque permite ejecutar un modelo de 9B con capacidades multimodales y de agentes en equipos Mac con memoria unificada, sin necesidad de GPU dedicada, manteniendo una fidelidad alta respecto al original. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de vision; hibrida Gated DeltaNet (atencion lineal) + Gated Attention, con FFN; layout 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 8.953.801.728 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE en la informacion del modelo 9B; la model card upstream menciona MoE de forma generica para la familia) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 6 bits (grupo 64) en atencion/recurrencia y MLP; 8 bits en embeddings y LM head; BF16 en RMSNorm. Variantes disponibles: 8, 6, 4 y 3 bits |
| Idiomas soportados | 201 idiomas y dialectos (segun model card upstream); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2 shards: model-00001-of-00002.safetensors, model-00002-of-00002.safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura hibrida: capas de Gated DeltaNet (atencion lineal con 32 cabezas para V y 16 para QK, dimension de cabeza 128) intercaladas con capas de Gated Attention (16 cabezas Q, 4 KV, dimension de cabeza 256, RoPE de 64 dimensiones). La dimension oculta es 4096, con 32 capas y FFN de dimension intermedia 12288. El vocabulario esta paddeado a 248.320 tokens. Incluye un codificador de vision con fusion temprana de tokens multimodales, lo que le permite igualar a Qwen3 en razonamiento, codigo y agentes y superar a Qwen3-VL en comprension visual. La model card menciona tambien MTP (multi-token prediction) y entrenamiento con RL a escala de millones de agentes.

La cuantizacion de Xylolabs aplica OBS (Optimal Brain Surgeon) con Hessiano completo en dos pasadas y reconstruccion por bloques, con un refit Gauss-Seidel en la variante de 3 bits. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni detalles de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento, codigo y matematicas (segun las capacidades declaradas del modelo base Qwen3.5).
- Comprension visual gracias al codificador de vision con fusion temprana.
- Soporte de agentes y entornos multi-agente (entrenamiento RL a escala de millones de agentes).
- Capacidades multilingues amplias (201 idiomas y dialectos).
- Compatibilidad con tool calling / function calling heredada del modelo base (no detallada explicitamente en la informacion disponible).
- Modo thinking: la model card no detalla etiquetas think para esta variante; no disponible.
- Inferencia optimizada para Apple Silicon via mlx-lm.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede mantener conversaciones multi-turno ejecutandose integramente en memoria unificada de un equipo Apple Silicon, sin enviar datos a la nube, gracias a su tamano de 7,3 GB en 6 bits.
- Generacion de codigo en el editor: se puede integrar en flujos de desarrollo sobre macOS usando mlx-lm para autocompletado y explicacion de codigo, aprovechando las capacidades de codigo del modelo base.
- Analisis de documentos con imagenes: al conservar el codificador de vision, permite extraer informacion de capturas, diagramas o documentos escaneados en local.
- Prototipado de agentes: su entrenamiento orientado a agentes y su soporte de tool calling lo hacen adecuado para construir pipelines de razonamiento multi-paso en entornos de desarrollo.
- Traduccion y atencion multilingue: con cobertura de 201 idiomas, sirve para tareas de traduccion y atencion al cliente en varios idiomas en despliegues locales.
- Investigacion y evaluacion de cuantizacion: al publicarse variantes de 3, 4, 6 y 8 bits con metricas KL y top-1, es util para estudiar el impacto de la cuantizacion en modelos hibridos.
- Educacion y demostraciones offline: permite desplegar un tutor o asistente en equipos sin GPU dedicada para entornos con conectividad limitada.

## Benchmarks y rendimiento

Datos de fidelidad de la cuantizacion frente a Qwen/Qwen3.5-9B en BF16 (step=1024):

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 9,515 | 0,000573 | 99,05 | 0,000343 | 98,65 | 7/7 |
| Xylolabs MLX 6-bit | 7,276 | 0,003068 | 97,27 | 0,002201 | 97,57 | 6/7 |
| Xylolabs MLX 4-bit | 5,700 | 0,024386 | 92,22 | 0,027930 | 92,30 | 7/7 |
| Xylolabs MLX 3-bit | 4,69 | 0,062546 | 88,667 | 0,082314 | 87,720 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la model card upstream incluye una figura de benchmarks sin cifras textuales.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 7,3 GB de pesos en 6 bits; con overhead de inferencia se recomienda al menos 10-12 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4, especialmente con 16 GB o mas de memoria unificada). No esta pensado para GPU NVIDIA; para esas plataformas conviene usar los pesos originales de Qwen3.5-9B con vLLM, SGLang o KTransformers.
- Cabe en consumer hardware: si, en Mac con memoria unificada suficiente; la variante de 4 bits (5,7 GB) y la de 3 bits (4,69 GB) reducen aun mas el requisito.
- Opciones de despliegue: mlx-lm (recomendado); el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers en su formato original.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-MLX-6bit | 9B | no disponible | 6 bits MLX | Apache 2.0 | Apple Silicon |
| Xylolabs/Qwen3.5-9B-MLX-4bit | 9B | no disponible | 4 bits MLX | Apache 2.0 | Apple Silicon |
| Xylolabs/Qwen3.5-9B-MLX-8bit | 9B | no disponible | 8 bits MLX | Apache 2.0 | Apple Silicon |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | BF16 | Apache 2.0 | GPU/CPU |

Las variantes de la misma familia permiten intercambiar tamano por fidelidad: la de 8 bits es casi indistinguible del BF16 (KL 0,000573), la de 6 bits ofrece un equilibrio con 7,3 GB, y la de 4 bits reduce a 5,7 GB con mayor degradacion (KL 0,024386). No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion: en 6 bits el acuerdo top-1 baja al 97,27 % y la answer check es 6/7, por lo que puede fallar en tareas sensibles a precision.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones especificas de sesgo o alucinacion para esta variante.
- Longitud de contexto no documentada en la informacion disponible; conviene verificar la configuracion del modelo base antes de desplegar conversaciones largas.
- Dependencia exclusiva de MLX y Apple Silicon: no es directamente utilizable en GPU NVIDIA ni en servidores x86 sin conversion.
- La lista concreta de idiomas soportados no esta disponible, solo el dato agregado de 201 idiomas.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base y de los pesos originales.
- No se han publicado datos de latencia ni throughput, lo que dificulta planificar despliegues con requisitos de rendimiento estrictos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
