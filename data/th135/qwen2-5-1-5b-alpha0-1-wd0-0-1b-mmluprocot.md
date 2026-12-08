# th135/Qwen2.5-1.5B-alpha0.1-wd0.0-1B-mmluprocot

## Resumen

El modelo `th135/Qwen2.5-1.5B-alpha0.1-wd0.0-1B-mmluprocot` es un fine-tune del conocido Qwen2.5-1.5B de Alibaba, publicado por el usuario th135 en Hugging Face. Por el nombre se deduce que se ha entrenado sobre el modelo base Qwen2.5-1.5B aplicando algún tipo de ajuste con los hiperparámetros `alpha=0.1` y `wd=0.0` (weight decay nulo), probablemente mediante una técnica de merging o de entrenamiento ligero, con un presupuesto de aproximadamente 1B de tokens y sobre un dataset orientado a MMLU con formato de cadena de razonamiento (el sufijo `mmluprocot` sugiere MMLU-Pro con chain-of-thought).

El modelo tiene 1.777.088.000 parámetros según los pesos en safetensors, lo que lo sitúa en la categoría de modelos pequeños (1-2B) adecuados para despliegue en hardware de consumo. Al ser un derivado de Qwen2.5, hereda la arquitectura transformer decoder-only del modelo original, con atención de tipo GQA y RoPE, aunque no se dispone de documentación específica del autor sobre el proceso exacto de entrenamiento.

La relevancia de este modelo es limitada en el momento de redactar esta ficha: no tiene descargas, no tiene model card sustantiva, no declara licencia ni idiomas, y no hay benchmarks publicados. Se trata, por tanto, de un checkpoint experimental de un tercero sobre una base conocida, útil solo para quien quiera reproducir o inspeccionar el ajuste concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5), variante no documentada por el autor |
| Parametros totales | 1.777.088.000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-1.5B soporta 32.768 tokens, pero el fine-tune no lo declara) |
| Tipos de cuantizacion | No disponible en el repositorio (solo safetensors en FP/BF16); al ser compatible con arquitectura Qwen2, admite cuantizacion a GGUF/AWQ mediante herramientas externas |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura Qwen2.5, un transformer decoder-only con normalización RMSNorm, activación SwiGLU, embeddings posicionales rotatorios (RoPE) y atención con query-key normalization. El modelo base Qwen2.5-1.5B tiene 28 capas, dimensión oculta 1536 y 12 cabezas de atención con GQA (2 cabezas KV), según la documentación oficial de Alibaba. El checkpoint aquí descrito conserva ese esqueleto, dado que el número de parámetros coincide con el del modelo original (1,78B).

Sobre el entrenamiento no hay información publicada por el autor. El nombre del repositorio indica los hiperparámetros `alpha=0.1` y `wd=0.0`, y un presupuesto de `1B` tokens, además de una referencia a `mmluprocot`, lo que sugiere un ajuste supervisado sobre datos de MMLU-Pro con formato de razonamiento explícito. No se especifica si se usó LoRA, full fine-tuning, DPO o una técnica de merging. Tampoco hay datos sobre composición del dataset, número exacto de pasos, LR, ni si hubo RLHF. Cualquier afirmación adicional sería especulativa.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Qwen2.5-1.5B.
- Razonamiento de tipo chain-of-thought, presumiblemente reforzado por el ajuste sobre datos MMLU-Pro con CoT (según el nombre del checkpoint).
- Resolución de preguntas de opción múltiple de nivel académico (MMLU-Pro), que es el objetivo declarado en el nombre.
- Capacidad multilingüe heredada del base (Qwen2.5 soporta oficialmente inglés y chino, con cobertura parcial de otros idiomas), aunque el autor no lo declara.
- Soporte de tool calling y function calling: no confirmado en este fine-tune; el base Qwen2.5 lo soporta, pero el ajuste podría haber degradado esta capacidad.
- Modo thinking explícito: no documentado.
- Visión y audio: no soportados (el base es solo texto).

## Casos de uso

- Evaluación de razonamiento académico: usar el modelo para responder preguntas de MMLU-Pro y medir si el ajuste con CoT mejora la precisión frente al base Qwen2.5-1.5B. Es el caso de uso más directo dado el nombre del checkpoint.
- Investigación sobre fine-tuning de modelos pequeños: servir como punto de comparación en estudios sobre cómo afectan hiperparámetros como `alpha` y `weight decay` al rendimiento en tareas de razonamiento.
- Generación de explicaciones paso a paso en dominios educativos: el formato CoT permite obtener cadenas de razonamiento intermedias para preguntas de ciencia, historia o derecho, útiles en herramientas de tutoría.
- Baseline para experimentos de merging: al ser un derivado de Qwen2.5-1.5B, puede combinarse con otros fine-tunes del mismo base mediante técnicas de model merging para explorar mejoras.
- Prototipado en local: con 1,78B parámetros cabe en GPUs de consumo (RTX 3060 12 GB o superior) en cuantización de 8 o 4 bits, lo que permite experimentar sin infraestructura cloud.
- Reproducción de experimentos: investigadores que quieran verificar los resultados reportados (si los hubiera) o inspeccionar los pesos pueden descargar el checkpoint y ejecutarlo con transformers o vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 3,6 GB solo para pesos, más overhead de activaciones y KV cache (estimación práctica: 5-7 GB para contexto moderado).
- VRAM en cuantización 8 bits: ~1,8-2 GB de pesos; en 4 bits: ~1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 con contexto corto; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4, A100 o H100 para despliegue con contexto largo o batched.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090 y similares; también en GPUs integradas con suficiente memoria unificada (Apple Silicon, por ejemplo) mediante llama.cpp.
- Opciones de despliegue: transformers (con `AutoModelForCausalLM`), vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (tras conversión), SGLang. El repositorio solo incluye safetensors, por lo que la conversión a GGUF debe hacerse manualmente.
- Latencia y throughput: no disponibles; al ser un modelo de 1,78B, en una RTX 4090 en FP16 se espera un throughput del orden de miles de tokens por segundo en batch, pero no hay mediciones publicadas para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| th135/Qwen2.5-1.5B-alpha0.1-wd0.0-1B-mmluprocot | 1,78B | No disponible | No disponible | Hugging Face (0 descargas) | Fine-tune experimental sin documentación |
| Qwen/Qwen2.5-1.5B | 1,78B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base oficial, con model card completa |
| Qwen/Qwen2.5-1.5B-Instruct | 1,78B | 32.768 tokens | Apache 2.0 | Hugging Face | Versión instruct oficial, con benchmarks publicados |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Alternativa de tamaño similar con contexto mucho mayor |

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre datos de entrenamiento, licencia, idiomas ni uso previsto, lo que impide evaluar su idoneidad para producción.
- Licencia no declarada: no se puede asumir uso comercial permitido; el modelo base Qwen2.5 es Apache 2.0, pero el autor no confirma la licencia del derivado.
- Riesgo elevado de alucinación: al ser un fine-tune sobre MMLU-Pro con CoT, puede sobreajustarse al formato de preguntas de opción múltiple y degradar su comportamiento en conversación libre.
- Posible degradación de capacidades del base: el ajuste con `alpha=0.1` y `wd=0.0` sobre 1B tokens puede haber afectado a tool calling, multilingüismo o instrucciones generales, sin que haya evaluación que lo confirme.
- Sin benchmarks publicados: no hay evidencia de que el ajuste mejore al base en MMLU-Pro ni en ninguna otra tarea.
- Contexto no declarado: aunque el base soporta 32.768 tokens, no se garantiza que el fine-tune conserve esa ventana.
- Repositorio sin descargas ni mantenimiento: creado y actualizado en diciembre de 2026 con 0 descargas y 1 like, sin señales de soporte por parte del autor.
- Sin garantías de reproducibilidad: no se documentan semillas, hardware ni versiones de librerías.

## Enlaces

- Hugging Face: https://huggingface.co/th135/Qwen2.5-1.5B-alpha0.1-wd0.0-1B-mmluprocot
- Modelo base Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Blog oficial de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio Qwen2.5 en GitHub: https://github.com/QwenLM/Qwen2.5
- Paper de Qwen2.5 (arXiv): https://arxiv.org/abs/2412.15115
