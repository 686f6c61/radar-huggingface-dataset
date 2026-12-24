# Xylolabs/Qwen3-8B-Base-MLX-6bit

## Resumen
Xylolabs/Qwen3-8B-Base-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo Qwen3-8B-Base, desarrollado por Xylolabs a partir del modelo base de Qwen Team. El modelo original es un transformer denso de 8.200 millones de parámetros totales (6.950 millones sin embeddings) con 36 capas y ctx de 32.768 tokens, preentrenado sobre 36 billones de tokens en 119 idiomas. La versión de Xylolabs aplica cuantización OBS/GPTQ específica para el runtime MLX de Apple Silicon, lo que permite ejecutar el modelo en memoria unificada de equipos Mac sin necesidad de GPU dedicada.

La relevancia de esta ficha radica en que ofrece un punto medio de precisión: frente a la cuantización de 4 bits (4,997 GB), la versión de 6 bits (6,967 GB) reduce notablemente la divergencia KL respecto al modelo BF16 de referencia, manteniendo un tamaño inferior al de la versión de 8 bits (8,703 GB). El mapa de precisión es mixto: embeddings y lm_head en 8 bits con group_size=64, proyecciones de atención y MLP en 6 bits con group_size=64, y pesos RMSNorm en BF16.

Al ser una cuantización de un modelo base de preentrenamiento, conviene señalar que el modelo original no está afinado para instrucciones ni conversación, aunque la card lo etiqueta como conversational. Su uso principal es como base para fine-tuning o para generación de texto autocompletada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) |
| Parametros totales | 8.200 millones (6.950 millones sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | MLX 6 bits (OBS/GPTQ), con embeddings y lm_head en 8 bits affine group_size=64, proyecciones en 6 bits affine group_size=64 y RMSNorm en BF16 |
| Idiomas soportados | 119 idiomas en el modelo base (no se detallan en esta cuantización) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repo | 7,0 GB |
| Libreria | mlx |
| Modelo base | Qwen/Qwen3-8B-Base (commit 49e3418fbbbc) |
| Capas | 36 |
| Cabezas de atencion | 32 para Q, 8 para KV (GQA) |

## Arquitectura y entrenamiento
El modelo base Qwen3-8B-Base es un transformer causal denso con 36 capas, 32 cabezas de consulta y 8 de clave/valor (atención con GQA), qk layernorm y sin mezcla de expertos. Se preentrenó en tres etapas: la primera centrada en modelado de lenguaje y conocimiento general; la segunda orientada a razonamiento, STEM, código y razonamiento lógico; y la tercera extendiendo la longitud de secuencia hasta 32.000 tokens para mejorar la comprensión de contexto largo. El corpus total es de 36 billones de tokens distribuidos en 119 idiomas, con una mezcla enriquecida de datos de código, STEM, razonamiento, libros, multilingüe y sintéticos. Los hiperparámetros se ajustaron mediante estudios de scaling law diferenciados para modelos densos y MoE.

La cuantización de Xylolabs no modifica la arquitectura, sino los pesos: aplica una aproximación OBS/GPTQ con precisión mixta. Los embeddings y la lm_head sin atar se mantienen en 8 bits affine con group_size=64; las proyecciones q, k, v, o y gate, up, down del MLP se cuantizan a 6 bits affine con group_size=64; y las capas RMSNorm permanecen en BF16. El resultado son 6,967 GB de pesos, evaluados contra la referencia BF16 en PyTorch con WikiText-2 (80x512) y prosa fuera de muestra (40x512).

## Capacidades
- Generación de texto autoregresiva en modo completado, con decodificación greedy verificada (7/7 en la prueba de completado).
- Modelado de lenguaje base: al tratarse de un modelo de preentrenamiento, no incorpora de serie modo instrucción ni etiquetas think.
- Capacidades multilingües derivadas del corpus de preentrenamiento en 119 idiomas (cobertura exacta por idioma no disponible).
- Razonamiento, STEM y generación de código como habilidades latentes del preentrenamiento, sin garantía de calidad sin fine-tuning posterior.
- Soporte de contexto de hasta 32.768 tokens en el modelo base.
- No consta soporte nativo de tool calling, agentes ni visión en la información disponible.
- Integración directa con `mlx-lm` como runtime de inferencia en Apple Silicon.

## Casos de uso
- Fine-tuning con LoRA o QLoRA sobre Apple Silicon: la cuantización de 6 bits reduce la huella de memoria en Mac respecto al BF16 (~15 GB) y permite ajustar el modelo en equipos con 16-32 GB de memoria unificada.
- Prototipado rápido de aplicaciones de generación de texto en Mac: mediante `mlx_lm.generate` se puede cargar el modelo con un comando y obtener respuestas sin configurar CUDA ni drivers GPU.
- Generación de texto y autocompletado en entornos locales: el tamaño de 6,967 GB cabe en memoria unificada de un MacBook Pro de 16 GB, permitiendo asistencia de escritura offline.
- Evaluación de umbrales de cuantización: sirve como referencia de precisión intermedia en estudios comparativos entre variantes de 4, 6 y 8 bits midiendo KL frente a BF16.
- Base para destilación o entrenamiento continuado: el modelo base admite continuación de preentrenamiento en dominios específicos con memoria reducida respecto al modelo sin cuantizar.
- Benchmarks locales de MLX frente a PyTorch: útil para validar la calidad de la cuantización con WikiText-2 y prosa fuera de muestra antes de desplegar en producción.
- Aplicaciones de generación con contexto largo en cliente: los 32.768 tokens permiten procesar documentos extensos o conversaciones largas en una sola pasada.
- Compresión de pipelines de inferencia offline: las proyecciones en 6 bits reducen el ancho de banda de memoria, lo que mejora el throughput relativo en hardware Apple con memoria unificada.

## Benchmarks y rendimiento
La model card publica métricas de fidelidad de la cuantización frente a BF16 (PyTorch), no benchmarks de tarea estándar (MMLU, HumanEval, GSM8K). Se indican a continuación:

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 WikiText-2 | Held-out KL | Top-1 held-out | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6,967 | 0,004402 | 96,67 % | 0,002395 | 97,52 % | 7/7 |
| Xylolabs MLX 8-bit | 8,703 | 0,003066 | 95,96 % | 0,001345 | 97,83 % | no disponible |
| Xylolabs MLX 4-bit | 4,997 | 0,028978 | 92,09 % | 0,018921 | 93,77 % | 7/7 |

Referencia BF16: 7/7 en la prueba de completado. La versión de 6 bits reduce la KL casi 6,6 veces respecto a la de 4 bits en WikiText-2, con un coste de tamaño de aproximadamente 1,97 GB adicionales.

## Requisitos de hardware
- VRAM/memoria estimada: 6,967 GB de pesos en disco, más overhead de runtime `mlx-lm` y caché KV; con contexto de 32.768 tokens el consumo total puede superar los 10 GB.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4) con memoria unificada; el modelo está cuantizado específicamente para MLX.
- Memoria recomendada: 16 GB mínimos para 8K de contexto; 24-32 GB para contexto de 32K y cargas concurrentes.
- No está pensado para GPU NVIDIA/AMD; para ese hardware se recomendarían formatos GGUF o safetensors nativos del modelo base.
- Despliegue: `mlx_lm.generate --model Xylolabs/Qwen3-8B-Base-MLX-6bit --prompt "Hello"`; también vía `mlx_lm.server` para API HTTP.
- Latencia y throughput: no publicados en la información disponible.
- No cabe en GPU consumer de 8 GB por el peso de pesos; sí cabe en una RTX 4090 de 24 GB únicamente si se usara un formato compatible, que no es el caso aquí.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Formato | Rendimiento comparado |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Base-MLX-6bit | 8,2 B | 32.768 | 6-bit MLX | Apache 2.0 | safetensors MLX | KL 0,004402 / top-1 96,67 % vs BF16 |
| Xylolabs/Qwen3-8B-Base-MLX-4bit | 8,2 B | 32.768 | 4-bit MLX | Apache 2.0 | safetensors MLX | KL 0,028978 / top-1 92,09 % vs BF16 |
| Xylolabs/Qwen3-8B-Base-MLX-8bit | 8,2 B | 32.768 | 8-bit MLX | Apache 2.0 | safetensors MLX | KL 0,003066 / top-1 95,96 % vs BF16 |
| Qwen/Qwen3-8B-Base | 8,2 B | 32.768 | BF16 | Apache 2.0 | safetensors PyTorch | Referencia BF16 |

La variante de 6 bits ocupa la posición intermedia: coincide con 8 bits en la prueba de completado (7/7) pero con mayor KL; y frente a 4 bits reduce la divergencia en un orden de magnitud a cambio de unos 2 GB más.

## Limitaciones y advertencias
- Modelo base de preentrenamiento: no está alineado para instrucciones, chat ni tool calling; las respuestas conversacionales pueden no cumplir expectativas sin fine-tuning.
- No se menciona modo thinking ni etiquetas think en la model card; su comportamiento depende únicamente del preentrenamiento.
- Las cuantizaciones introducen divergencia KL medible respecto a BF16; aunque pequeña en 6 bits, puede acumularse en tareas sensibles de razonamiento profundo.
- Riesgo de alucinación propio de un modelo base sin post-entrenamiento: no hay RLHF/DPO documentado en la información disponible.
- Solo compatible con runtime MLX; no es directamente usable en vLLM, TGI, llama.cpp o Ollama sin reconversión.
- Dependencia de Apple Silicon: los desarrolladores en plataformas NVIDIA/AMD deben buscar otras cuantizaciones del modelo base.
- La card original etiqueta el pipeline como conversational y text-generation, lo que puede confundir sobre su preparación real para chat.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones y avisos de Qwen para productos derivados.
- No hay datos publicados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit
- Benchmarks: ./BENCHMARKS.md (relativo al repo)
- Guía de ejecución: https://modelzoo.xylolabs.com/m/qwen3-8b-base-mlx-6bit/
- Runtime MLX-LM: https://github.com/ml-explore/mlx-lm
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentación Qwen: https://qwen.readthedocs.io/en/latest/
- Paper (arXiv): https://arxiv.org/abs/2505.09388
