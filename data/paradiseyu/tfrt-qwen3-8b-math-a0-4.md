# ParadiseYu/TFRT-Qwen3-8B-Math-a0.4

## Resumen

TFRT-Qwen3-8B-Math-a0.4 es un ajuste fino del modelo Qwen3-8B desarrollado por el usuario ParadiseYu, que aplica una transferencia de capacidad matemática mediante una técnica denominada TFRT (transferencia sin entrenamiento, "delta-compile"). El modelo toma el Qwen3-8B base e incorpora una actualización de pesos derivada del entrenamiento con RL matemático de un modelo más pequeño, Qwen3-4B (checkpoint de paso 500), escalada con un factor alpha de 0,4.

La propuesta es relevante porque explora si es posible transferir la mejora en razonamiento matemático obtenida por RL en un modelo de 4B a un modelo de 8B sin reentrenar este último, mediante una única actualización de pesos compilada (gradW) a partir de rollouts de razonamiento. El checkpoint forma parte de un barrido de valores de alpha (0,1 a 0,5) construido sobre una misma actualización de pesos compartida.

El modelo conserva la arquitectura y el tamaño del Qwen3-8B original (8.190.735.360 parámetros), con licencia y idiomas no declarados en la información disponible. Es un modelo de investigación con cero descargas y cero likes en el momento de la consulta, orientado a evaluación de razonamiento matemático en modo no-thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-8B |
| Metodo de ajuste | TFRT (delta-compile), alpha = 0,4 |
| Fuente de la transferencia | Qwen3-4B math RL, step 500 |
| Tamano del repo | 16,4 GB |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del Qwen3-8B original, un transformer decoder-only denso de unos 8,19 mil millones de parámetros. La modificación respecto al base no consiste en un reentrenamiento convencional, sino en una actualización de pesos compilada (gradW) calculada el 2026-12-05 a partir de rollouts de razonamiento matemático (fichero rollouts_B.jsonl) generados por el Qwen3-4B entrenado con RL en matemáticas (checkpoint de paso 500). Esa actualización se aplica al Qwen3-8B con un factor de escala alpha = 0,4.

El checkpoint pertenece a un barrido de alpha (0,1 / 0,2 / 0,25 / 0,3 / 0,35 / 0,4 / 0,5) donde todos los checkpoints comparten la misma actualización de pesos gradW y difieren únicamente en el factor de escala. El autor advierte que el checkpoint alpha = 0,2 publicado en otro repositorio proviene de un cálculo anterior de gradW, por lo que no es estrictamente comparable con el resto del barrido. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO sobre este checkpoint concreto.

## Capacidades

- Generación de texto conversacional y de razonamiento, heredadas del Qwen3-8B base.
- Razonamiento matemático reforzado mediante la transferencia de la capacidad adquirida por RL en el Qwen3-4B (alpha = 0,4).
- Modo no-thinking: el protocolo de evaluación declarado emplea decodificación sin modo de razonamiento explícito.
- Soporte de etiquetas think heredado del Qwen3 base (no verificado en este checkpoint).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no verificado en este checkpoint; el base Qwen3 lo soporta.
- Capacidades de agente y razonamiento multi-paso: no verificadas específicamente para este ajuste.

## Casos de uso

- Evaluación de investigación en razonamiento matemático: el modelo sirve para estudiar el efecto del factor alpha en la transferencia de capacidad matemática, comparando sus resultados en AIME24, AIME25 y HMMT25 con los de los otros checkpoints del barrido.
- Benchmarking de técnicas de transferencia sin entrenamiento: útil para investigadores que quieran reproducir o contrastar el método TFRT frente a ajuste fino convencional o destilación.
- Generación de soluciones a problemas de competición: con el protocolo declarado (T = 1, top-p 1, max_tokens 39936) puede generar cadenas de solución largas para problemas de tipo olimpiada.
- Estudio de escalado de señales de RL entre tamaños: permite analizar si una señal de RL obtenida en un modelo de 4B se traslada de forma útil a uno de 8B con un simple escalado de la actualización de pesos.
- Base para experimentos de decodificación en modo no-thinking: adecuado para medir el rendimiento matemático sin activar razonamiento explícito, comparándolo con el Qwen3-8B original.
- Docencia y análisis de metodologías de ajuste: como ejemplo práctico de delta-compile y barridos de hiperparámetros en modelos open weights.

## Benchmarks y rendimiento

El autor declara un protocolo de evaluación (no-thinking, T = 1, top-p 1, max_tokens 39936, avg@32 en AIME24, AIME25, HMMT25 Feb y HMMT25 Nov), pero no se han publicado los resultados numéricos de esos benchmarks en la información disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 9-10 GB de pesos; en 4 bits, en torno a 5-6 GB (estimaciones por tamaño, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para evaluación con contexto largo y max_tokens elevado; RTX 4090 (24 GB) viable en BF16 con contexto limitado.
- GPU de consumo: cabe en RTX 4090 en BF16 y en GPUs de 12-16 GB con cuantización 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible); vLLM, llama.cpp u Ollama no están verificados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TFRT-Qwen3-8B-Math-a0.4 | 8,19 B | no disponible | TFRT alpha 0,4 sobre Qwen3-8B | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-8B | ~8,2 B | no disponible en esta ficha | base | no disponible en esta ficha | Hugging Face (modelo base) |
| TFRT-Qwen3-8B-Math (alpha 0,2) | 8,19 B | no disponible | TFRT alpha 0,2, gradW anterior | no disponible | Hugging Face (mismo autor) |

No se dispone de datos de rendimiento comparado entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación con cero descargas y cero likes: no hay validación comunitaria ni reportes independientes de calidad.
- Los resultados de benchmarks no están publicados; no es posible verificar la mejora matemática frente al Qwen3-8B base.
- El checkpoint alpha = 0,2 del barrido proviene de un cálculo anterior de gradW, lo que rompe la comparabilidad estricta dentro del barrido.
- Licencia no declarada: no se puede confirmar el uso comercial; conviene consultar la licencia del Qwen3-8B base y del autor.
- Idiomas soportados no declarados: el comportamiento multilingüe no está verificado para este ajuste.
- La transferencia TFRT es una técnica experimental; el riesgo de degradación de capacidades generales (olvido o interferencia) respecto al base no está cuantificado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no evaluado específicamente en este checkpoint.
- El protocolo de evaluación emplea max_tokens 39936 y avg@32, lo que implica un coste computacional alto para reproducir los resultados.
- No se especifican sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ParadiseYu/TFRT-Qwen3-8B-Math-a0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Checkpoint alpha 0,2 del mismo autor: https://huggingface.co/ParadiseYu/TFRT-Qwen3-8B-Math
