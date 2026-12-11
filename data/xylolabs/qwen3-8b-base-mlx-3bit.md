# Xylolabs/Qwen3-8B-Base-MLX-3bit

## Resumen

Qwen3-8B-Base-MLX-3bit es una cuantización a 3 bits del modelo base Qwen3-8B-Base de Alibaba Qwen, publicada por Xylolabs para su uso con el framework MLX de Apple. El modelo original es un transformer causal denso de 8.190 millones de parámetros (6.950 millones sin contar embeddings), 36 capas y una ventana de contexto de 32.768 tokens, entrenado sobre 36 billones de tokens en 119 idiomas. La versión cuantizada reduce el peso del repositorio a 3,5 GB, lo que permite ejecutar un modelo de 8B en equipos con memoria unificada limitada, como Macs con Apple Silicon.

La relevancia de esta ficha radica en que combina dos elementos: por un lado, el modelo base Qwen3, que introduce mejoras sobre Qwen2.5 en corpus de preentrenamiento, arquitectura (qk layernorm en todas las capas) y un pipeline de preentrenamiento en tres etapas; por otro, una técnica de cuantización propietaria de Xylolabs (Full-Hessian Block-OBS con GPTQ intra-bloque) que busca preservar la fidelidad del BF16 original con un presupuesto inferior a 4,5 bits por peso. Es, por tanto, una opción orientada a inferencia local en hardware Apple, no a despliegues en GPU de centro de datos.

Al tratarse de un modelo *base* (no instruct), no incorpora alineación por RLHF ni plantillas de chat; su uso previsto es la continuación de texto y el ajuste fino posterior. La licencia Apache 2.0 facilita su uso comercial, aunque las capacidades reales dependen del modelo subyacente y de la pérdida de calidad introducida por la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 KV, qk layernorm |
| Parametros totales | 8.190.735.360 (8,2B); 6,95B sin embeddings |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 3 bits (afín, group_size 64 en atención y 128 en MLP; embeddings y lm_head a 4 bits, group_size 128; RMSNorm en BF16) |
| Idiomas soportados | 119 idiomas según el modelo base; no se detalla lista en la model card de la cuantización |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-8B-Base, es un transformer causal denso con 36 capas, atención con grouped-query attention (32 cabezas de query y 8 de clave-valor) y qk layernorm en todas las capas, una incorporación de Qwen3 que mejora la estabilidad del entrenamiento. Se preentrenó en tres etapas: la primera centrada en modelado de lenguaje general y conocimiento, la segunda orientada a razonamiento (STEM, código, lógica) y la tercera para extender la comprensión de contexto largo hasta 32k tokens. El corpus asciende a 36 billones de tokens en 119 idiomas, con mezcla de datos de código, STEM, razonamiento, libros, multilingüe y sintético. Al ser un modelo base, no se aplicó RLHF ni DPO.

La cuantización de Xylolabs emplea Full-Hessian Block-OBS de dos pasadas con reconstrucción por bloques y GPTQ intra-bloque, evaluada contra una referencia BF16 exacta en PyTorch. El mapa de precisión es mixto: proyecciones de atención a 3 bits con group_size 64, proyecciones MLP a 3 bits con group_size 128, embeddings y lm_head (no atados) a 4 bits con group_size 128, y pesos de RMSNorm en BF16. El resultado es un checkpoint de 3,531 GB que, según el autor, mantiene una concordancia top-1 del 82,96% en WikiText-2 respecto al BF16.

## Capacidades

- Generación de texto y continuación de secuencia (modelo base, sin alineación conversacional).
- Razonamiento y conocimiento general heredados del preentrenamiento de Qwen3.
- Generación de código y matemáticas, reforzadas en la segunda etapa de preentrenamiento.
- Comprensión de contexto largo hasta 32.768 tokens.
- Capacidades multilingües en 119 idiomas según el modelo base.
- Base para ajuste fino supervisado y para entrenamiento posterior de instrucciones.
- No incorpora tool calling, function calling ni modo *thinking* de forma nativa, al ser un modelo base.
- No incluye visión ni audio.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint de 3,5 GB cabe en equipos con 8-16 GB de memoria unificada, permitiendo ejecutar un modelo de 8B sin GPU dedicada mediante `mlx_lm.generate`.
- Prototipado de aplicaciones de texto en local: útil para desarrolladores que quieren validar prompts y flujos antes de pasar a un modelo instruct o a un despliegue en servidor.
- Ajuste fino específico de dominio: al ser un modelo base con licencia Apache 2.0, sirve como punto de partida para SFT en tareas como clasificación, extracción o generación de informes.
- Generación de código en entornos con recursos limitados: la segunda etapa de preentrenamiento de Qwen3 refuerza código, y la cuantización permite autocompletado o generación de fragmentos en portátiles.
- Procesamiento de documentos largos: la ventana de 32k tokens permite resumir o continuar textos extensos en local, con la salvedad de la pérdida de fidelidad por la cuantización a 3 bits.
- Investigación en cuantización: el checkpoint y sus métricas KL sirven para estudiar el impacto de esquemas mixtos de 3/4 bits sobre un modelo de referencia conocido.
- Evaluación comparativa de cuantizaciones: junto a las variantes 4, 6 y 8 bits del mismo autor, permite medir el equilibrio entre tamaño y calidad en MLX.

## Benchmarks y rendimiento

Los datos publicados por el autor miden fidelidad respecto al BF16 de referencia, no rendimiento en tareas estándar (MMLU, HumanEval, GSM8K no están disponibles).

| Variante | Tamano (GB) | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 3,531 | 0,140719 | 82,96% | 0,101262 | 85,29% | 7/7 |
| Xylolabs MLX 4-bit | 4,997 | 0,028978 | 92,09% | 0,018921 | 93,77% | 7/7 |
| Xylolabs MLX 6-bit | 6,967 | 0,004402 | 96,67% | 0,002395 | 97,52% | 7/7 |
| Xylolabs MLX 8-bit | 8,703 | 0,003066 | 95,96% | 0,001345 | 97,83% | No indicado |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 3,531 GB en disco; en ejecución MLX necesita además memoria para el grafo de activaciones y la caché KV, por lo que se recomienda al menos 8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no está pensado para CUDA.
- Cabe en GPU de consumo: sí, en Macs con 8 GB o más de memoria unificada; no aplica a GPU NVIDIA/AMD por el formato MLX.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), ecosistema MLX de Apple; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---:|---:|---|---|---|
| Xylolabs Qwen3-8B-Base-MLX-3bit | 8,2B | 32.768 | 3 bits (mixta) | Apache 2.0 | MLX safetensors |
| Xylolabs Qwen3-8B-Base-MLX-4bit | 8,2B | 32.768 | 4 bits | Apache 2.0 | MLX safetensors |
| Xylolabs Qwen3-8B-Base-MLX-8bit | 8,2B | 32.768 | 8 bits | Apache 2.0 | MLX safetensors |
| Qwen/Qwen3-8B-Base (original) | 8,2B | 32.768 | BF16 | Apache 2.0 | safetensors |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento absoluto frente a otras familias; la comparación disponible se limita a las variantes de cuantización del mismo autor y al modelo base original.

## Limitaciones y advertencias

- Es un modelo base: no está alineado para conversación ni sigue instrucciones de forma fiable; requiere ajuste fino o prompting específico.
- La cuantización a 3 bits introduce una degradación medible: KL de 0,140719 en WikiText-2 y concordancia top-1 del 82,96%, muy inferior a las variantes de 4, 6 y 8 bits.
- Riesgo de alucinación inherente al modelo base, agravado por la pérdida de precisión de la cuantización.
- No se detalla la lista de idiomas soportados en la model card de la cuantización; la cobertura multilingüe se hereda del modelo base sin verificación independiente.
- Formato MLX: no es portable a ecosistemas CUDA sin conversión, lo que limita su uso en servidores con GPU NVIDIA.
- No se han publicado evaluaciones de sesgos ni de seguridad para esta cuantización.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia comunitaria de su comportamiento en producción.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-8B-Base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-8bit
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
- Repositorio de la técnica de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
