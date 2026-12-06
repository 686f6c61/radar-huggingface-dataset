# ParadiseYu/TFRT-Qwen3-8B-Math-a0.1

## Resumen

TFRT-Qwen3-8B-Math-a0.1 es un ajuste fino del modelo Qwen3-8B de Alibaba Qwen, publicado por el usuario ParadiseYu. El modelo aplica una técnica denominada TFRT (transferencia de capacidad sin entrenamiento, o "training-free" en la terminología del autor) mediante la cual se transfiere la capacidad matemática adquirida por un modelo Qwen3-4B tras un entrenamiento de refuerzo (RL) orientado a matemáticas, concretamente en el paso 500, al modelo base Qwen3-8B de mayor tamaño. El resultado se materializa en una actualización de pesos compilada (denominada gradW) aplicada con un factor de escala alpha de 0,1.

La propuesta resulta relevante porque sugiere una vía para inyectar capacidades específicas (en este caso, razonamiento matemático) en un modelo mayor sin necesidad de ejecutar un ciclo completo de RL sobre él, reutilizando el "delta" de conocimiento de un modelo menor ya entrenado. El checkpoint forma parte de un barrido de valores alpha (0,1 / 0,2 / 0,25 / 0,3 / 0,35 / 0,4 / 0,5) generados a partir de una misma actualización de pesos compartida, de modo que todos ellos difieren únicamente en la intensidad con la que se aplica dicha actualización.

El modelo conserva la arquitectura y el tamaño del Qwen3-8B original, con 8.190.735.360 parámetros, y se distribuye en formato safetensors con un repositorio de 16,4 GB. La model card no especifica la licencia ni los idiomas soportados, y el modelo cuenta con un único "like" y cero descargas en el momento de la consulta, lo que indica que se trata de un experimento de investigación de publicación muy reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only de la familia Qwen3, y no modifica su arquitectura. La innovación reside en el procedimiento de ajuste: en lugar de entrenar el modelo de 8B con RL sobre matemáticas, el autor calcula una actualización de pesos (gradW) a partir de rollouts (rollouts_B.jsonl) y la aplica al modelo base escalada por un factor alpha. La actualización se compila una sola vez, con fecha 2026-12-05, y sirve de base para todos los checkpoints del barrido alpha, de modo que la única variable entre ellos es la magnitud de la transferencia.

La capacidad transferida procede de un Qwen3-4B sometido a RL matemático en el paso 500. El autor describe el método como "training-free" y "delta-compile", lo que implica que no se ejecuta un entrenamiento adicional sobre el 8B, sino que se reutiliza el delta de pesos del modelo menor. La model card no detalla el número de tokens de entrenamiento del modelo base, la composición del dataset de RL original ni si hubo fases de RLHF o DPO adicionales. El checkpoint alpha = 0,2 del mismo autor proviene de un cálculo de gradW anterior, por lo que no es estrictamente comparable con el resto del barrido.

El protocolo de evaluación declarado es: modo non-thinking, temperatura 1, top-p 1, max_tokens 39936 y promedio sobre 32 muestras (avg@32) en los conjuntos AIME24, AIME25, HMMT25 Feb y HMMT25 Nov.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del Qwen3-8B base.
- Razonamiento matemático reforzado mediante la transferencia de la capacidad RL del Qwen3-4B, orientada a problemas de competición (AIME, HMMT).
- Modo non-thinking documentado en el protocolo de evaluación; el modelo base Qwen3 soporta modos de razonamiento, aunque la model card no detalla el comportamiento del checkpoint en modo thinking.
- Generación de código y razonamiento general: presumiblemente conservadas del modelo base, aunque no se documentan explícitamente en la model card.
- Soporte de tool calling y function calling: no documentado en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente para este checkpoint.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de investigación de técnicas de transferencia de capacidad: el checkpoint sirve para estudiar si el delta de RL de un modelo de 4B mejora el rendimiento matemático de un modelo de 8B sin reentrenamiento, comparando los distintos valores alpha del barrido.
- Resolución de problemas matemáticos de competición: el modelo está específicamente orientado a benchmarks tipo AIME y HMMT, por lo que resulta adecuado para experimentos de razonamiento matemático con decodificación no-thinking y muestreo amplio (avg@32).
- Generación de soluciones paso a paso en entornos educativos: puede emplearse para producir explicaciones de problemas matemáticos, siempre que se valide la corrección de las respuestas por el riesgo de alucinación.
- Baseline en experimentos de ajuste fino: al ser un fine-tune ligero sobre Qwen3-8B, puede usarse como punto de comparación frente a modelos entrenados con RL completo sobre el mismo base.
- Prototipado de asistentes de cálculo simbólico: integrado en pipelines que combinen el modelo con herramientas de verificación (por ejemplo, un intérprete de Python) para validar resultados.
- Estudio de sensibilidad al parámetro alpha: los siete checkpoints del barrido permiten analizar cómo varía el rendimiento matemático en función de la intensidad de la transferencia, un caso de uso metodológico más que de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente describe el protocolo de evaluación (non-thinking, T = 1, top-p 1, max_tokens 39936, avg@32 sobre AIME24, AIME25, HMMT25 Feb y HMMT25 Nov), pero no incluye las puntuaciones obtenidas.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 16,4 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 20-24 GB.
- Cuantización a 8 bits: en torno a 8-9 GB de pesos, viable en GPUs consumer de 12 GB o más con margen limitado.
- Cuantización a 4 bits: en torno a 4,5-5 GB de pesos, viable en GPUs consumer de 8 GB como la RTX 3060 Ti o superiores.
- GPUs recomendadas: A100 40/80 GB o H100 para inferencia en BF16 con contexto largo y lotes grandes; RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU consumer: sí, en RTX 4090 en BF16 y en GPUs de 8-12 GB con cuantización 4/8 bits, siempre que se generen variantes cuantizadas (no publicadas en el repositorio).
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible); vLLM, llama.cpp u Ollama requerirían conversión previa a los formatos correspondientes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TFRT-Qwen3-8B-Math-a0.1 | 8,19B | no disponible | Transferencia RL matemática sin entrenamiento (alpha 0,1) | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-8B | 8,19B | no disponible en la informacion | Modelo base generalista con modos thinking/non-thinking | Apache 2.0 (según el modelo base, no confirmado en esta ficha) | Hugging Face (ampliamente adoptado) |
| Qwen3-4B con RL matemático (origen del delta) | ~4B | no disponible | RL orientado a matemáticas (paso 500) | no disponible | Referenciado en la model card |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, enfoque y disponibilidad.

## Limitaciones y advertencias

- La licencia no está especificada en la información disponible, lo que impide confirmar si se permite el uso comercial; debe verificarse antes de cualquier despliegue en producción.
- El modelo es un experimento de investigación con cero descargas y un único "like"; no hay evidencia de validación independiente ni de robustez en producción.
- El riesgo de alucinación en razonamiento matemático es relevante: el protocolo de evaluación con avg@32 y decodificación estocástica (T = 1) no garantiza corrección en una única pasada.
- La transferencia de capacidad desde un modelo de 4B a uno de 8B mediante un delta de pesos es una técnica no consolidada; el autor no reporta resultados que confirmen la mejora frente al Qwen3-8B base.
- El checkpoint alpha = 0,2 del mismo autor proviene de un cálculo de gradW distinto, por lo que las comparaciones dentro del barrido deben hacerse con cautela.
- No se documentan los idiomas soportados ni el comportamiento multilingüe del checkpoint.
- No se especifican restricciones de contexto ni el máximo de tokens de entrada; el valor de max_tokens 39936 del protocolo corresponde a la generación, no necesariamente a la ventana de contexto.
- Al ser un fine-tune sobre Qwen3-8B, hereda los sesgos y limitaciones del modelo base, no documentados en esta model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ParadiseYu/TFRT-Qwen3-8B-Math-a0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Checkpoint alpha = 0,2 del mismo autor: https://huggingface.co/ParadiseYu/TFRT-Qwen3-8B-Math
