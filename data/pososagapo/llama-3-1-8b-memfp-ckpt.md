# PososAgapo/Llama-3.1-8B-memfp-ckpt

## Resumen

`Llama-3.1-8B-memfp-ckpt` es una colección de checkpoints de investigación publicada por el usuario PososAgapo en Hugging Face. No se trata de un modelo entrenado para uso general, sino de los pesos resultantes de varias ejecuciones cortas de preentrenamiento continuado (*continued pretraining*) sobre el modelo base `meta-llama/Llama-3.1-8B` de Meta, de aproximadamente unos pocos cientos de pasos cada una. Cada ejecución y cada paso se organiza en una carpeta independiente dentro del repositorio.

El propósito declarado por el autor es puramente experimental: comparar el efecto de distintos regímenes de preentrenamiento continuado sobre un modelo Llama 3.1 de 8 000 millones de parámetros. La model card indica explícitamente que no son modelos utilizables ("Not meant as usable models"), por lo que su valor es el de material de estudio para investigadores interesados en dinámicas de ajuste fino o en la evolución de los pesos durante el entrenamiento.

El modelo hereda la arquitectura, el tamaño y el contexto del Llama 3.1 8B original, así como su licencia (Llama 3.1 Community License). El repositorio ocupa 48,2 GB en total, lo que refleja la acumulación de múltiples copias de los pesos en formato safetensors (cada checkpoint de 8B en precisión completa ronda los 16 GB). No hay pipeline declarado, ni idiomas indicados, ni descargas o interacciones registradas en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.1 8B) |
| Parámetros totales | 8 000 millones (heredados del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en esta ficha (el modelo base Llama 3.1 8B soporta hasta 128 000 tokens) |
| Tipos de cuantización | no disponible (el repositorio contiene safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 3.1 8B original: un transformer decoder-only con atención por cabezas agrupadas (GQA), normalización RMSNorm, activaciones SwiGLU y RoPE. El autor no documenta modificaciones estructurales; los checkpoints son el resultado de preentrenamiento continuado sobre esos pesos, es decir, se parte del modelo base y se continúa el entrenamiento de lenguaje con datos no especificados durante unas pocas cientos de pasos por ejecución.

La model card no detalla la composición del dataset, el número de tokens procesados, si hubo etapas de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se indica la configuración de entrenamiento (learning rate, batch size, precisión, hardware). Toda esa información debe considerarse no disponible. Lo único verificable es la organización del repositorio: una carpeta por ejecución y por paso, con pesos en safetensors cargables mediante `AutoModelForCausalLM.from_pretrained` indicando el `subfolder` correspondiente.

## Capacidades

- Generación de texto y modelado de lenguaje: al derivar de Llama 3.1 8B, los checkpoints conservan la capacidad base de generar texto coherente, aunque el preentrenamiento continuado puede alterar el comportamiento respecto al modelo original.
- Razonamiento y matemáticas: capacidades heredadas del modelo base, no re-evaluadas ni documentadas por el autor.
- Generación de código: capacidad heredada del modelo base, sin datos específicos de rendimiento en esta publicación.
- Tool calling / function calling: no documentado para estos checkpoints; el modelo base Llama 3.1 sí lo soporta, pero no hay garantía de que el ajuste continuado lo preserve.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; los idiomas no están indicados en la ficha.
- Capacidades especiales (modo thinking, visión, audio): no disponibles. No hay evidencia de que estos checkpoints incorporen ninguna de ellas.

## Casos de uso

- Investigación sobre preentrenamiento continuado: cargar distintas carpetas del repositorio y comparar la evolución de los pesos y de las métricas de validación entre pasos para estudiar dinámicas de ajuste.
- Análisis de olvido catastrófico: evaluar si unas pocas cientos de pasos de preentrenamiento continuado degradan capacidades del modelo base en tareas como MMLU o HumanEval, usando los checkpoints como series temporales.
- Reproducibilidad de experimentos: servir como referencia pública de los pesos intermedios de un experimento concreto, permitiendo a otros investigadores replicar o extender el análisis.
- Estudio de estabilidad numérica: comparar la distribución de pesos y activaciones entre checkpoints para detectar inestabilidades durante el entrenamiento.
- Docencia y formación: ilustrar en cursos de aprendizaje automático cómo se organizan los checkpoints de un modelo de 8B y cómo se cargan subcarpetas con `from_pretrained`.
- Base para experimentos propios: partir de un checkpoint intermedio concreto en lugar del modelo original para estudiar cómo afecta el punto de partida a un nuevo ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de pesos en safetensors sin cuantización documentada, se asume precisión completa o bf16. Un modelo de 8B en bf16 requiere aproximadamente 16 GB de VRAM solo para los pesos, más overhead de activaciones y caché KV.
- GPU recomendadas: A100 40 GB, H100 80 GB o RTX 4090 24 GB para bf16. Para GPUs con menos memoria sería necesario cuantizar manualmente (por ejemplo, a 8 bits o 4 bits con bitsandbytes), ya que el repositorio no ofrece variantes GGUF ni cuantizadas.
- ¿Cabe en GPU de consumo? Sí, en RTX 4090 (24 GB) en bf16; en GPUs de 16 GB o menos haría falta cuantización.
- Opciones de despliegue: carga mediante `transformers` con `AutoModelForCausalLM.from_pretrained` indicando el `subfolder`; también podría servirse con vLLM o TGI si se apunta a la carpeta concreta, aunque no está documentado ni probado por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Naturaleza |
|---|---|---|---|---|---|
| Llama-3.1-8B-memfp-ckpt (este) | 8B | no disponible (base: 128k) | Llama 3.1 Community | Hugging Face, 0 descargas | Checkpoints de investigación, no usables como modelo final |
| meta-llama/Llama-3.1-8B | 8B | 128 000 tokens | Llama 3.1 Community | Hugging Face, ampliamente usado | Modelo base oficial de Meta |
| Mistral-7B-v0.3 | 7,2B | 32 768 tokens | Apache 2.0 | Hugging Face | Modelo base alternativo de tamaño similar |
| Qwen2.5-7B | 7,6B | 131 072 tokens | Apache 2.0 (mayoría de variantes) | Hugging Face | Modelo base alternativo con contexto largo |

La comparación es limitada porque este repositorio no es un modelo final: no compite en rendimiento con los modelos de la tabla, sino que documenta pasos intermedios de entrenamiento sobre Llama 3.1 8B.

## Limitaciones y advertencias

- El autor indica explícitamente que no son modelos utilizables ("Not meant as usable models"); no deben desplegarse en producción.
- Al ser checkpoints intermedios de pocos cientos de pasos, es probable que hayan perdido parte de las capacidades del modelo base (olvido catastrófico), aunque no se documenta el grado.
- No hay información sobre sesgos, alucinación o comportamiento multilingüe de estos checkpoints concretos.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial y obligaciones de atribución; cualquier uso está sujeto al LICENSE, USE_POLICY.md y NOTICE incluidos en el repositorio.
- El repositorio ocupa 48,2 GB, lo que implica un coste de almacenamiento y descarga considerable para quien quiera inspeccionar todos los checkpoints.
- No se ofrecen variantes cuantizadas, GGUF ni scripts de evaluación, lo que dificulta su uso fuera de entornos de investigación con GPUs de gran memoria.
- No hay pipeline declarado ni idiomas indicados, lo que limita la integración automática en herramientas que dependen de esos metadatos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PososAgapo/Llama-3.1-8B-memfp-ckpt
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
- Política de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy/
