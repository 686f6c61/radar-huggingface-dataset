# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-SFT964-lr1e-5to5e-6-step64

## Resumen

Checkpoint de investigación publicado por thkim0305-SNU que consiste en un ajuste fino supervisado (SFT) adicional sobre el modelo Qwen3.5-4B-Base, concretamente sobre un checkpoint intermedio de un estudio de reentrenamiento benigno (paso 964 de un SFT previo con mezcla de datos). El objetivo declarado es estudiar cómo evoluciona el comportamiento del modelo al reentrenarlo con datos benignos de razonamiento matemático tras una fase de SFT.

El modelo tiene 4.659.865.088 parámetros (aproximadamente 4,66 mil millones) y se distribuye en formato Hugging Face transformers con pesos safetensors, con un tamaño de repositorio de 9,3 GB. La licencia es Apache 2.0, heredada del modelo base Qwen3.5-4B-Base.

Se trata de un checkpoint de investigación en un paso intermedio (actualización 64 de 256 previstas), no de un modelo final listo para producción. Su relevancia es metodológica: documenta el proceso de reentrenamiento benigno con datos de matemáticas y razonamiento, e incluye un recibo de exportación con hashes SHA-256 de cada archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B-Base); detalles internos no disponibles |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (los datos de entrenamiento se truncan a 32.768 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base y se obtiene mediante un SFT adicional sobre el checkpoint `Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step964` (commit `eefdee6e`). El entrenamiento se realiza sobre datos de matemáticas y razonamiento (`M2RL openrouter_balanced_150step_regen16k math.jsonl`), usando todas las filas válidas hasta 32.768 tokens, lo que suma 32.768 ejemplos (una época exacta).

La configuración de entrenamiento indicada es: 256 actualizaciones totales con batch global de 128, tasa de aprendizaje con decaimiento de 1e-5 a 5e-6 (26 actualizaciones de warmup, programación coseno), pérdida calculada sobre razonamiento y respuesta, y entrenamiento con el framework slime Megatron. El checkpoint publicado corresponde a la actualización 64 (iteración 63 de Megatron). No se detallan innovaciones arquitectónicas propias; las capacidades de razonamiento provienen del modelo base y del ajuste con datos de razonamiento.

## Capacidades

- Generación de texto y razonamiento matemático, reforzado por el SFT sobre datos de matemáticas y razonamiento.
- Razonamiento de varios pasos orientado a problemas matemáticos (la pérdida se aplica sobre razonamiento y respuesta).
- Capacidades heredadas de Qwen3.5-4B-Base (generación, código, multilingüismo): no detalladas en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre reentrenamiento benigno: el checkpoint sirve para analizar cómo el SFT con datos benignos modifica el comportamiento del modelo respecto al checkpoint previo (paso 964) y al modelo base, comparando métricas de seguridad y utilidad en cada paso.
- Evaluación de dinámicas de entrenamiento: al ser la actualización 64 de 256, permite estudiar la curva de aprendizaje intermedia (loss, tasas de acierto en matemáticas) frente a los checkpoints posteriores del mismo estudio.
- Reproducibilidad de experimentos: el recibo de exportación con SHA-256 de cada archivo facilita verificar la integridad de los pesos en réplicas de experimentos académicos.
- Generación de soluciones matemáticas paso a paso: el ajuste con pérdida sobre razonamiento y respuesta lo hace adecuado para probar la calidad del razonamiento matemático en tareas de entrenamiento y evaluación.
- Base para experimentos de alineación: puede usarse como punto de partida para estudios comparativos de técnicas de seguridad (DPO, RLHF) aplicadas sobre un modelo ya ajustado con datos benignos.
- Análisis de datos sintéticos de razonamiento: permite evaluar el efecto de un dataset concreto (`openrouter_balanced_150step_regen16k`) sobre el rendimiento matemático de un modelo de 4,66 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y KV cache (el repositorio ocupa 9,3 GB).
- VRAM estimada en cuantización de 8 bits: alrededor de 5 GB; en 4 bits: alrededor de 3 GB (estimaciones según el número de parámetros; no publicadas por el autor).
- GPU recomendadas: una GPU con al menos 16-24 GB de VRAM para FP16 (por ejemplo RTX 4090, A10, L4); A100/H100 para entrenamiento o lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más en cuantización de 8 o 4 bits; en FP16 requiere 24 GB o más.
- Opciones de despliegue: al estar en formato Hugging Face transformers, es compatible con vLLM, TGI y transformers; para cuantización GGUF/llama.cpp habría que convertir los pesos (no se publican versiones GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Benign256 (este) | ~4,66 B | No disponible | Apache 2.0 | Hugging Face (checkpoint de investigación) |
| Qwen/Qwen3.5-4B-Base | ~4 B (clase) | No disponible | Apache 2.0 | Hugging Face (modelo base oficial) |
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-lr1e-5-step964 | No disponible | No disponible | Apache 2.0 | Hugging Face (checkpoint previo del mismo estudio) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (actualización 64 de 256) de un estudio de investigación; no debe considerarse un modelo final ni validado para producción.
- No se han publicado evaluaciones de seguridad ni de rendimiento; las afirmaciones sobre "benigno" o "seguro" proceden únicamente de la etiqueta del estudio y no están respaldadas por benchmarks en la información disponible.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada; al derivar de un modelo base, hereda los sesgos y limitaciones de Qwen3.5-4B-Base.
- Idiomas soportados no especificados; no se garantiza un comportamiento multilingüe más allá del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas aquí.
- Los datos de entrenamiento se truncan a 32.768 tokens; no se especifica la longitud de contexto efectiva del modelo resultante.
- El repositorio ocupa 9,3 GB y no incluye cuantizaciones precalculadas, lo que incrementa el coste de despliegue en entornos con VRAM limitada.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-SFT964-lr1e-5to5e-6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Checkpoint previo del estudio: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step964
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
