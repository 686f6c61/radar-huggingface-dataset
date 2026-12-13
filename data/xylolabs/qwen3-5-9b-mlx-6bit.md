# Xylolabs/Qwen3.5-9B-MLX-6bit

## Resumen

Qwen3.5-9B-MLX-6bit es una cuantización en formato MLX affine de 6 bits del modelo Qwen/Qwen3.5-9B, publicada por Xylolabs para su ejecución eficiente en hardware Apple Silicon. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un modelo de lenguaje causal de 9.000 millones de parámetros con arquitectura híbrida que combina capas Gated DeltaNet (atención lineal) con capas de atención con compuertas, e incorpora un codificador visual para tareas multimodales.

La relevancia de esta ficha concreta radica en la cuantización: Xylolabs aplica una técnica de cuantización post-entrenamiento basada en Full-Hessian de dos pasadas con reconstrucción por bloques (OBS), logrando un peso medio de 6,50 bits por parámetro y un tamaño de 7,276 GB. Frente a una cuantización ingenua de tipo RTN, el método preserva mejor la distribución de salida del modelo original, con una divergencia KL de 0,003068 en WikiText-2 y un 97,27 % de acuerdo top-1.

El modelo está pensado para desarrolladores que quieran desplegar un LLM de 9B con capacidades multimodales y multilingües en Macs con memoria unificada, sin depender de GPUs dedicadas. La licencia Apache 2.0 del modelo base facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Gated Attention, con codificador visual (early fusion multimodal) |
| Parametros totales | 8.953.801.728 (9B) |
| Parametros activos | No aplica (no es MoE en esta variante; el modelo base menciona MoE disperso en su descripción general, pero la configuración de 9B detallada no lo confirma) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 6 bits affine, group size 64 (MLX); embeddings y LM head en 8 bits; RMSNorms en BF16. Existen variantes 8, 6, 4 y 3 bits del mismo autor |
| Idiomas soportados | 201 idiomas y dialectos según la model card del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, 2 shards: model-00001-of-00002.safetensors, model-00002-of-00002.safetensors) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura híbrida con 32 capas organizadas en un patrón de 8 bloques, cada uno compuesto por 3 subcapas de Gated DeltaNet (atención lineal) seguidas de 1 subcapa de Gated Attention. La dimensión oculta es 4096, el FFN tiene dimensión intermedia 12288 y el vocabulario está padded a 248320 tokens. Gated DeltaNet usa 32 cabezas lineales para V y 16 para QK con dimensión de cabeza 128; Gated Attention usa 16 cabezas para Q y 4 para KV con dimensión 256 y RoPE de 64 dimensiones. La salida del LM produce 24 logits por posición según la configuración descrita.

El entrenamiento del modelo base combina pre-entrenamiento y post-entrenamiento, con entrenamiento de fusión temprana sobre tokens multimodales (texto e imagen) y escalado de RL en entornos multiagente. La model card menciona paridad cross-generacional con Qwen3 y mejora sobre Qwen3-VL en razonamiento, código, agentes y comprensión visual. No se detalla el número exacto de tokens de entrenamiento ni la composición del dataset.

La cuantización de Xylolabs aplica Full-Hessian de dos pasadas con OBS (Optimal Brain Surgeon) y reconstrucción por bloques, además de un refit Gauss-Seidel en la variante de 3 bits. Las proyecciones de atención, recurrencia y MLP se cuantizan a 6 bits con group size 64; embeddings y LM head a 8 bits; las RMSNorm se mantienen en BF16.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento, matemáticas y generación de código (según las capacidades declaradas del modelo base Qwen3.5).
- Comprensión visual: el modelo base incorpora codificador de visión con fusión temprana multimodal.
- Soporte multilingüe amplio: 201 idiomas y dialectos.
- Capacidades de agente y razonamiento multi-paso (mencionadas en el entrenamiento con RL en entornos multiagente).
- Tool calling / function calling: no confirmado explícitamente en la información disponible, aunque es esperable en la familia Qwen3.5.
- Modo thinking: la model card del modelo base no lo detalla en la información proporcionada; no disponible.

## Casos de uso

- Asistente local en Mac: desplegar el modelo con `mlx_lm` en un Mac con memoria unificada suficiente para mantener conversaciones privadas sin enviar datos a la nube, aprovechando el formato MLX optimizado para Apple Silicon.
- Análisis de documentos e imágenes: usar el codificador visual del modelo base para extraer información de capturas, diagramas o documentos escaneados en un flujo local.
- Generación de código en el editor: integrar el modelo como backend de autocompletado o chat de código en entornos de desarrollo sobre macOS, con latencia baja gracias a la atención lineal de Gated DeltaNet.
- Atención al cliente multilingüe: aprovechar los 201 idiomas soportados para gestionar conversaciones en varios idiomas desde una única instancia local.
- Prototipado de agentes: emplear el modelo como motor de razonamiento en pipelines de agentes con tool calling, ejecutados en estaciones de trabajo Apple.
- Investigación en cuantización: usar esta variante como referencia para comparar técnicas de cuantización (OBS vs RTN) sobre el mismo modelo base, ya que el autor publica métricas de KL y acuerdo top-1.
- Educación y demostraciones: ejecutar el modelo en portátiles Apple para talleres o demos sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente al modelo base BF16 (step=1024):

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 9,515 | 0,000573 | 99,05 | 0,000343 | 98,65 | 7/7 |
| **MLX 6-bit** | **7,276** | **0,003068** | **97,27** | **0,002201** | **97,57** | **6/7** |
| MLX 4-bit | 5,700 | 0,024386 | 92,22 | 0,027930 | 92,30 | 7/7 |
| MLX 3-bit | 4,69 | 0,062546 | 88,667 | 0,082314 | 87,720 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible para esta variante cuantizada. El modelo base remite a la imagen de benchmarks del blog de Qwen3.5, sin cifras numéricas en el texto.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 7,276 GB de pesos en 6 bits; con overhead de ejecución (KV cache, activaciones) se recomienda al menos 10-12 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra), ya que el formato es MLX.
- GPU dedicadas: no aplica directamente; para CUDA se debería usar el modelo base en Transformers o una cuantización GGUF/AWQ/GPTQ.
- Cabe en consumer hardware: sí, en Macs con 16 GB o más de memoria unificada; en 8 GB sería ajustado.
- Opciones de despliegue: `mlx-lm` (librería oficial), con comandos como `mlx_lm.generate` y `mlx_lm.server` para API local. No es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-MLX-6bit | 9B | No disponible | 6-bit MLX | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-9B-MLX-4bit | 9B | No disponible | 4-bit MLX | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-9B-MLX-8bit | 9B | No disponible | 8-bit MLX | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | BF16 | Apache 2.0 | Hugging Face |

La comparación con modelos de otros fabricantes (Llama, Gemma, Mistral) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 6 bits introduce degradación medible: KL de 0,003068 y 97,27 % de acuerdo top-1 en WikiText-2, con 6/7 en answer check (frente a 7/7 del 8-bit). Para tareas sensibles a la precisión, considerar la variante de 8 bits.
- Solo compatible con el ecosistema MLX y hardware Apple Silicon; no es portable a CUDA sin reconversión.
- Riesgo de alucinación inherente a los LLM; no se documentan mitigaciones específicas en esta variante.
- Sesgos: no se detallan sesgos conocidos en la información proporcionada; el modelo base declara cobertura de 201 idiomas, pero el rendimiento por idioma no está cuantificado.
- La longitud de contexto no se especifica en la información disponible, lo que impide planificar despliegues con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen3.5-9B por si hubiera condiciones adicionales no reflejadas aquí.
- El modelo base menciona MoE disperso en su descripción general, pero la configuración de 9B detallada no confirma parámetros activos; verificar antes de asumir un comportamiento MoE.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
