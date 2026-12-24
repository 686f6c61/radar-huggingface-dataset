# Xylolabs/Qwen3-4B-MLX-6bit

## Resumen
Xylolabs/Qwen3-4B-MLX-6bit es una cuantización de 6 bits en formato MLX affine del modelo Qwen3-4B, publicada por Xylolabs para ejecución sobre Apple Silicon. Se apoya en el modelo base denso Qwen/Qwen3-4B (4,0 B de parámetros) y reduce el peso del checkpoint original a 3,366 GB (6,69 bits por peso) mediante calibración OBS/GPTQ, pensada para reducir la pérdida de calidad frente a una cuantización round-to-nearest estándar.

El modelo hereda del upstream las capacidades clave de la familia Qwen3: modo de razonamiento explícito con etiquetas think, coincidencia de funcionamiento agentic con tool calling, soporte multilingüe declarado de más de 100 idiomas, una ventana nativa de 32.768 tokens ampliable a 131.072 con YaRN, y licencia Apache 2.0. Al estar optimizado para Apple Silicon, su nicho natural es la inferencia local en Mac con memoria unificada, sin depender de CUDA ni de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con atención GQA (32 cabeceras de consulta, 8 de clave/valor), 36 capas |
| Parametros totales | 4,0 B (3,6 B no de embeddings) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 tokens con YaRN |
| Tipos de cuantizacion | MLX affine de 6 bits con group size 64 (OBS/GPTQ) para proyecciones de atención y MLP; embeddings/LM head en 8 bits; RMSNorm en BF16 |
| Idiomas soportados | Más de 100 idiomas y dialectos (declarado por el upstream Qwen3; el repo no detalla la lista efectiva) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`model.safetensors`), 3,366 GB / 6,69 bpw |

Nota: el recuento de parámetros del repositorio no está verificado; los datos de arquitectura proceden del modelo base upstream.

## Arquitectura y entrenamiento
La arquitectura es la del Qwen3-4B original: un transformer causal denso de 36 capas con Grouped Query Attention (32 cabeceras de consulta y 8 de clave/valor), lo que reduce la memoria del KV cache en comparación con atención multi-cabecera completa. El entrenamiento de preentrenamiento y post-entrenamiento lo realizó el equipo Qwen; esta publicación no añade entrenamiento, solo cuantización.

La cuantización se aplica en dos niveles de precisión: atención y proyecciones MLP gate/up/down a 6 bits affine con group size 64, embeddings y cabecera LM a 8 bits, y normalizaciones RMSNorm conservadas en BF16. El método de calibración es OBS/GPTQ, que busca minimizar el error de reconstrucción por capa en lugar de aplicar una cuantización ingenua. El repo no publica el número de tokens de preentrenamiento ni si hubo RLHF o DPO, pero sí indica que el checkpoint derivado lleva por nombre `Qwen3-4B-MLX-6bit` y que el punto de partida es el commit `1cfa9a720891` de Qwen/Qwen3-4B.

## Capacidades
- Generación de texto y conversación multi-turno.
- Modo de razonamiento con etiquetas think activable o desactivable dentro del mismo modelo, orientado a tareas complejas de lógica, matemáticas y programación.
- Razonamiento paso a paso y descomposición de problemas en varios pasos.
- Generación de código y resolución de problemas matemáticos.
- Soporte de tool calling / function calling y capacidades orientadas a agentes con herramientas externas.
- Capacidades multilingües declaradas para más de 100 idiomas, con seguimiento de instrucciones y traducción.
- Compatibilidad nativa con el pipeline `text-generation` y con la librería `mlx-lm` para Mac.

## Casos de uso
- Razonamiento local en Mac: el modelo se ejecuta con `mlx_lm.generate` o `mlx-lm` sobre Apple Silicon, usando la memoria unificada como VRAM. El formato MLX affine evita conversiones a GGUF y reduce el overhead de carga. Es el caso de uso natural para desarrolladores que trabajan con MacBook Pro o Mac Studio.
- Asistente de programación offline: con ventana de 32.768 tokens y modo de razonamiento activo, puede analizar archivos y funciones completos en local y generar parches o explicaciones sin enviar código a la nube.
- Automatización con agentes y herramientas: el soporte de tool calling permite construir flujos de varios pasos (búsqueda, cálculo, escritura de archivos) ejecutados enteramente en local, útil para prototipos de agentes con datos sensibles.
- Atención al cliente multi-turno: con la ventana extendida a 131.072 tokens mediante YaRN, se pueden inyectar manuales o históricos largos en el prompt sin recurrir a recuperación externa.
- Generación de documentación y resúmenes: 4 B de parámetros y el formato de 6 bits permiten ejecutarlo en memoria de 8-16 GB, suficiente para procesar y resumir textos largos en lotes pequeños.
- Prototipado de pipelines de evaluación: sirve como modelo ligero para pruebas de prompts, evaluación de formato de salida o comparación de calidad de cuantizaciones antes de pasar a checkpoints mayores.

## Benchmarks y rendimiento
No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados. Sí existen métricas de fidelidad frente al modelo base BF16:

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---|---|---|---|---|---|
| Xylolabs MLX 8-bit | 4,274 | 0,001937 | 97,88 | 0,001736 | 97,89 | no disponible |
| Xylolabs MLX 6-bit | 3,366 | 0,004043 | 97,16 | 0,003486 | 97,42 | 6/7 |
| Xylolabs MLX 4-bit | 2,318 | 0,060429 | 89,18 | 0,067858 | 88,93 | no disponible |
| Xylolabs MLX 3-bit | 2,039 | 0,157093 | 84,89 | 0,138248 | 85,34 | 6/7 |

Las métricas son divergencia KL (menor es mejor) y acuerdo top-1 de token frente a Qwen/Qwen3-4B en BF16 con paso 1024. El salto de calidad entre 4 y 6 bits es notable: KL pasa de 0,06 a 0,004 y el acuerdo top-1 de 89,2 % a 97,2 %, lo que justifica la elección de 6 bits como punto de compromiso.

## Requisitos de hardware
- Memoria necesaria para inferencia: los pesos ocupan 3,366 GB; con la sobrecarga del runtime, el modelo cabe holgadamente en 8 GB de memoria unificada, y con KV cache largo se recomienda 16 GB.
- GPU recomendadas: no es un modelo para GPU CUDA; está pensado para Apple Silicon (chips M1/M2/M3/M4 y variantes Pro, Max y Ultra).
- ¿Cabe en consumer GPU?: no en el sentido de GPU dedicadas NVIDIA, al estar empaquetado en MLX; en Mac con 16 GB o más de memoria unificada el funcionamiento local es fluido.
- Opciones de despliegue: `mlx-lm` (CLI y Python), con instalación mediante `pip install -U mlx-lm`; llama.cpp y Ollama no son compatibles con este formato de pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-MLX-6bit | 4,0 B (denso) | 32.768 (131.072 con YaRN) | MLX affine 6 bits | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-4B-MLX-8bit | 4,0 B (denso) | 32.768 (131.072 con YaRN) | MLX affine 8 bits | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-4B-MLX-4bit | 4,0 B (denso) | 32.768 (131.072 con YaRN) | MLX affine 4 bits | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (original) | 4,0 B (denso) | 32.768 (131.072 con YaRN) | safetensors BF16 | Apache 2.0 | Hugging Face |

La diferencia entre estas variantes es calidad frente a peso y compatibilidad de runtime. Una comparación con alternativas de 4 B de otros proveedores en formato GGUF o CUDA no está disponible en la información manejada.

## Limitaciones y advertencias
- Alucinaciones: como cualquier LLM de 4 B, puede inventar hechos, citas o API; conviene validar en producción.
- Sesgos: hereda los sesgos del modelo base Qwen3-4B; el repo no documenta una evaluación específica de sesgo.
- Repeticiones infinitas: la tarjeta del upstream advierte de este riesgo y recomienda ajustar la temperatura y fijar `presence_penalty` a 1,5 con los parámetros de muestreo sugeridos.
- Idioma: el upstream declara más de 100 idiomas, pero el repositorio de Xylolabs no detalla la cobertura efectiva ni la calidad por idioma.
- Licencia comercial: Apache 2.0 permite uso comercial, pero las obligaciones de atribución deben mantenerse al redistribuir.
- Dependencia de plataforma: el formato MLX solo funciona en Apple Silicon y con `mlx-lm`; no es directamente despliegable en CUDA, vLLM, TGI, llama.cpp ni Ollama.
- Precisión reducida: el acuerdo top-1 de 97,16 % implica una degradación pequeña pero real frente a BF16; para tareas sensibles a formato exacto (JSON, código), revisar salidas.
- Contexto largo: por encima de 32.768 tokens requiere activar YaRN y consumirá más memoria por KV cache, lo que puede superar la capacidad de equipos con 8 GB.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-4b-mlx-6bit/
- mlx-lm (GitHub): https://github.com/ml-explore/mlx-lm
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-3bit
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentación Qwen: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai/
- Referencias mencionadas en la model card: arxiv:2309.00071 y arxiv:2505.09388
