# Xylolabs/Qwen3-8B-Base-MLX-6bit

## Resumen

Xylolabs/Qwen3-8B-Base-MLX-6bit es una versión cuantizada a 6 bits del modelo base Qwen3-8B-Base de Alibaba Qwen, convertida al formato MLX para su ejecución eficiente en hardware Apple Silicon. La cuantización emplea las técnicas OBS/GPTQ y produce pesos de tipo affine con group_size=64, manteniendo las capas de embedding y lm_head en 8 bits y los pesos de RMSNorm en BF16. El resultado ocupa 6,967 GB en disco, frente a los aproximadamente 16 GB del modelo original en BF16.

El modelo subyacente, Qwen3-8B-Base, es un transformer causal denso de 8.200 millones de parámetros (6.950 millones sin contar embeddings), con 36 capas, atención GQA (32 cabezas Q, 8 KV) y una longitud de contexto de 32.768 tokens. Ha sido preentrenado sobre 36 billones de tokens en 119 idiomas, con un pipeline de tres etapas que prioriza el razonamiento STEM y de código en la segunda fase y la comprensión de contexto largo en la tercera.

La relevancia de esta ficha radica en que ofrece una alternativa práctica para desarrolladores que trabajan en Mac con chip Apple Silicon y necesitan ejecutar un modelo de 8B con calidad cercana a BF16: según las métricas del autor, la cuantización a 6 bits mantiene un top-1 de acuerdo del 96,67 % en WikiText-2 y del 97,52 % en prosa reservada, con una divergencia KL de 0,004402 y 0,002395 respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), GQA 32Q/8KV, 36 capas, qk layernorm |
| Parametros totales | 8,2B (6,95B sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 6 bits affine (group_size=64) en proyecciones de atención y MLP; 8 bits affine (group_size=64) en embed_tokens y lm_head; BF16 en RMSNorm |
| Idiomas soportados | 119 idiomas (según Qwen3); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantización 6 bits |
| Libreria | mlx |
| Tamano del repo | 6,967 GB (pesos cuantizados) |
| Modelo base | Qwen/Qwen3-8B-Base (commit 49e3418fbbbc) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base Qwen3-8B-Base es un transformer causal denso con 36 capas, atención con query-key layernorm y GQA (32 cabezas de query, 8 de key/value). El preentrenamiento se realizó sobre 36 billones de tokens en 119 idiomas, con una mezcla enriquecida de datos de código, STEM, razonamiento, libros, multilingüe y sintético. El pipeline consta de tres etapas: la primera se centra en modelado de lenguaje general y adquisición de conocimiento; la segunda refuerza habilidades de razonamiento como STEM, código y lógica; la tercera extiende las secuencias de entrenamiento hasta 32k tokens para mejorar la comprensión de contexto largo. Los hiperparámetros se ajustaron mediante estudios de scaling law específicos para modelos densos y MoE.

Sobre esta base, Xylolabs aplica una cuantización post-entrenamiento con las técnicas OBS/GPTQ en formato MLX. La precisión se asigna por grupos de capas: las proyecciones de atención (q, k, v, o) y de MLP (gate, up, down) se cuantizan a 6 bits affine con group_size=64; embed_tokens y lm_head (no atados) se mantienen a 8 bits affine con group_size=64; y los pesos de RMSNorm (layernorm, q_norm, k_norm, norm) se conservan en BF16. Esta asignación selectiva de precisión busca preservar la calidad en las capas más sensibles al ruido de cuantización.

## Capacidades

- Generación de texto autoregresiva en 119 idiomas, con especial énfasis en inglés y chino.
- Razonamiento lógico y matemático, reforzado en la segunda etapa del preentrenamiento.
- Generación de código y comprensión de lenguajes de programación, gracias a la mezcla de datos de código del corpus de entrenamiento.
- Comprensión de contexto largo hasta 32.768 tokens, útil para documentos extensos y conversaciones multi-turno.
- Modelo base: no incluye alineación por RLHF/DPO ni modo de razonamiento explícito con etiquetas think; está pensado para fine-tuning posterior.
- No se documenta soporte nativo de tool calling o function calling en la model card; al ser un modelo base, dichas capacidades dependerían del fine-tuning.
- No se documentan capacidades de visión ni audio.
- Compatible con el ecosistema MLX (mlx-lm) para inferencia en Apple Silicon.

## Casos de uso

- Fine-tuning para tareas específicas de dominio: al ser un modelo base de 8B con licencia Apache 2.0, se puede ajustar con SFT o LoRA sobre datos propios (legal, médico, atención al cliente) sin restricciones comerciales, y la versión MLX 6 bits permite iterar en un Mac antes de desplegar en GPU.
- Generación de código en local: el modelo puede completar funciones y explicar fragmentos de código en un flujo de trabajo de desarrollo sobre Apple Silicon, con 32k de contexto para incluir varios archivos en el prompt.
- Asistente de documentación técnica: con 32.768 tokens de ventana, puede resumir y responder preguntas sobre manuales, RFCs o repositorios completos en una sola pasada.
- Prototipado rápido en Mac: gracias a la cuantización MLX 6 bits, un desarrollador puede validar prompts, temperaturas y flujos de agente en un MacBook antes de mover el modelo a producción en servidores.
- Procesamiento por lotes de textos multilingües: clasificación, extracción de entidades o resumen de documentos en 119 idiomas, ejecutado en local por motivos de privacidad.
- Investigación en cuantización: la model card publica métricas KL y top-1 frente a BF16, lo que convierte este checkpoint en un punto de referencia para estudiar el impacto de la cuantización a 6 bits en modelos de 8B.
- Generación de datos sintéticos: el modelo base puede producir corpus de texto para entrenar modelos más pequeños o para evaluación, con la ventaja de ejecutarse en hardware de consumo.

## Benchmarks y rendimiento

La model card del autor publica métricas de fidelidad de cuantización frente a la referencia PyTorch BF16 (8 bits evaluado en fp16) sobre WikiText-2 (80x512) y prosa reservada (40x512), con decodificación greedy en mlx-lm:

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6,967 | 0,004402 | 96,67 % | 0,002395 | 97,52 % | 7/7 |
| Xylolabs MLX 8-bit | 8,703 | 0,003066 | 95,96 % | 0,001345 | 97,83 % | no disponible |
| Xylolabs MLX 4-bit | 4,997 | 0,028978 | 92,09 % | 0,018921 | 93,77 % | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El blog de Qwen3 referencia evaluaciones detalladas del modelo base, pero no se incluyen cifras en esta ficha.

## Requisitos de hardware

- VRAM/tamano en disco: los pesos cuantizados ocupan 6,967 GB; la inferencia requiere memoria unificada suficiente para los pesos más el KV cache, que crece con la longitud de contexto.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante el framework MLX. No está pensado para GPU NVIDIA ni AMD.
- Cabe en Mac con memoria unificada de 16 GB para contextos moderados; para aprovechar los 32k tokens de contexto se recomienda 24 GB o más.
- Despliegue: mlx-lm (comando `mlx_lm.generate`), con soporte de cuantización MLX. No es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversión previa a otro formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / libreria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Base-MLX-6bit | 8,2B | 32.768 | MLX safetensors 6 bits | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-8B-Base-MLX-8bit | 8,2B | 32.768 | MLX safetensors 8 bits | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-8B-Base-MLX-4bit | 8,2B | 32.768 | MLX safetensors 4 bits | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B-Base (BF16) | 8,2B | 32.768 | safetensors BF16 | Apache 2.0 | Hugging Face |

Las tres variantes MLX de Xylolabs comparten arquitectura y contexto; difieren en tamano (4,997 / 6,967 / 8,703 GB) y en fidelidad de cuantización (KL de 0,028978 / 0,004402 / 0,003066 en WikiText-2). La variante de 6 bits ofrece un equilibrio entre tamano y calidad, con un top-1 del 96,67 % frente al 95,96 % del 8 bits en WikiText-2 (aunque el 8 bits es mejor en KL y en held-out). No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo base sin alineación: no ha pasado por RLHF ni DPO, por lo que puede generar contenido sesgado, tóxico o incorrecto y no sigue instrucciones de forma fiable sin fine-tuning.
- Riesgo de alucinación inherente a los modelos de lenguaje; la cuantización a 6 bits introduce además una divergencia adicional respecto a BF16 (KL de 0,004402 en WikiText-2).
- La cuantización degrada ligeramente la calidad frente al modelo original; para tareas sensibles se recomienda validar contra la referencia BF16.
- El formato MLX limita el despliegue a Apple Silicon; para producción en GPU NVIDIA/AMD es necesario convertir a otro formato o usar el modelo base original.
- Lista concreta de idiomas no disponible; aunque Qwen3 declara 119 idiomas, el rendimiento por idioma no está documentado en esta ficha.
- Sin soporte documentado de tool calling, function calling ni agentes multi-paso; al ser un modelo base, estas capacidades requerirían fine-tuning específico.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen3-8B-Base y citar el informe técnico de Qwen3.
- El recuento de parámetros no está verificado por el autor de esta ficha; no se debe inferir tamano de pesos o VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Variante MLX 8 bits: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-8bit
- Variante MLX 4 bits: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-6bit/blob/main/BENCHMARKS.md
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Informe técnico Qwen3 (arXiv): https://arxiv.org/abs/2505.09388
