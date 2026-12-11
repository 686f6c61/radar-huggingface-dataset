# patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.2000.5234

## Resumen

alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.2000.5234 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus. Se trata de un checkpoint intermedio de un experimento de investigación sobre aprendizaje por experiencia imaginada (imagined experience), entrenado sobre el entorno ALFWorld, un benchmark de tareas de agente en mundos textuales de tipo hogareño. El nombre del repositorio codifica los hiperparámetros del experimento: batch size 16, arm IWM, un schedule de 5.234 pasos del que se publican los pesos en el paso 2.000, y las semillas o identificadores 5299.5299 y 2000.5234.

El modelo no es un lanzamiento de producto sino un artefacto de investigación: el autor indica explícitamente que solo se suben los pesos, mientras que el estado del optimizador permanece en la máquina de entrenamiento, y que la carpeta `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git. Esto lo convierte en material reproducible para quien quiera analizar o continuar la línea de trabajo del repositorio github.com/patrickamadeus/imagined-experience.

Por su tamaño (3.606.752.256 parámetros reales según safetensors) y su base Llama-3.2-3B-Instruct, hereda la arquitectura transformer decoder-only de Meta y su ventana de contexto de 128.000 tokens, aunque el ajuste está orientado a la resolución de tareas de agente en ALFWorld más que a conversación general. Es relevante ahora como ejemplo de fine-tuning de un modelo pequeño para razonamiento multi-paso en entornos simulados, una línea activa de investigación en agentes basados en LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), fine-tune de meta-llama/Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama-3.2-3B-Instruct; no confirmada para este fine-tune) |
| Tipos de cuantizacion | no disponible (repo en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados en la model card) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA), RoPE y normalización RMSNorm, entrenado originalmente por Meta con datos multilingües y ajustado con RLHF/DPO. Este checkpoint no modifica la arquitectura, sino que aplica un fine-tune adicional sobre el modelo instruct.

El entrenamiento se realizó sobre el entorno ALFWorld, un conjunto de tareas de agente en el que el modelo debe navegar por habitaciones, manipular objetos y completar objetivos expresados en lenguaje natural. El nombre del experimento (arm IWM, run srralfiwm, branch repro/srreal) sugiere una variante de "imagined world model" o aprendizaje con experiencia imaginada, y el schedule total es de 5.234 pasos con batch size 16. Los pesos publicados corresponden al paso 2.000, es decir, aproximadamente el 38 % del entrenamiento planificado, por lo que no representan un modelo convergido. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a tareas de agente en entornos textuales (ALFWorld).
- Planificación de acciones secuenciales: navegación, búsqueda y manipulación de objetos descritos en lenguaje natural.
- Herencia de las capacidades del modelo base Llama-3.2-3B-Instruct en conversación, código y matemáticas básicas, aunque el fine-tune puede haberlas degradado parcialmente.
- Soporte de tool calling y function calling heredado del modelo base, no verificado en este checkpoint.
- Capacidades multilingües heredadas del modelo base, no declaradas explícitamente en la model card.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Investigación en agentes basados en LLM: el checkpoint sirve como punto de partida para reproducir o extender el experimento de experiencia imaginada sobre ALFWorld, comparando el paso 2.000 con checkpoints posteriores del mismo schedule.
- Evaluación de fine-tuning intermedio: permite estudiar cómo evoluciona la capacidad de resolución de tareas a lo largo del entrenamiento, ya que se conocen el paso exacto y la configuración en `resume/`.
- Baseline para entornos textuales de agente: útil para comparar estrategias de planificación (reAct, reflexión, búsqueda) en tareas de manipulación de objetos.
- Análisis de olvido catastrófico: al partir de un modelo instruct, permite medir la pérdida de capacidades conversacionales tras el ajuste en una tarea estrecha.
- Reproducibilidad de experimentos: la carpeta `resume/` con hashes y commit de git facilita la réplica exacta del entrenamiento en otras máquinas.
- Docencia y divulgación: ejemplo didáctico de fine-tuning de un modelo de 3B con licencia Llama 3.2 para tareas de agente, ejecutable en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 7,2 GB solo para pesos, más overhead de KV cache; unos 9-10 GB en la práctica.
- Cuantización a 8 bits: aproximadamente 4 GB de pesos; a 4 bits (GGUF Q4_K_M): en torno a 2,2-2,5 GB.
- GPU recomendadas: A100 40 GB o H100 para entrenamiento o evaluación a contexto completo; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en fp16; en 4 bits cabe en GPUs de 6-8 GB.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers con accelerate; al ser safetensors estándar de Llama 3.2, es compatible con las herramientas habituales.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_IWMreal) | 3,6 B | 128k (heredado) | Agente en ALFWorld, paso 2.000 de 5.234 | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128k | Conversación general, instruct | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32k | Conversación general, multilingüe | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128k | Razonamiento y código | MIT | Hugging Face |

La comparación directa con los modelos instruct de propósito general no es del todo justa: este checkpoint está especializado en una tarea de agente concreta y es un artefacto de investigación sin validación pública de rendimiento. Frente a ellos, su ventaja es la reproducibilidad del experimento; su desventaja, la ausencia de benchmarks y de adopción (0 descargas, 0 likes en el momento de la consulta).

## Limitaciones y advertencias

- Checkpoint intermedio: solo se publican los pesos del paso 2.000 de un schedule de 5.234, por lo que el modelo no está convergido y su rendimiento puede ser inferior al de un entrenamiento completo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento en ALFWorld ni en tareas generales.
- Riesgo de olvido catastrófico: el ajuste en una tarea estrecha puede degradar las capacidades conversacionales, de código y matemáticas del modelo base.
- Sesgos heredados de Llama 3.2: persisten los sesgos del modelo original, no evaluados en este fine-tune.
- Riesgo de alucinación: especialmente en tareas de agente, donde puede inventar objetos o acciones no presentes en el entorno.
- Idiomas no declarados: la model card no especifica cobertura lingüística; se asume la del modelo base, sin garantías.
- Licencia llama3.2: el uso comercial está sujeto a la Llama 3.2 Community License, con restricciones de escala (cláusula de 700 millones de usuarios mensuales) y obligaciones de atribución ("Built with Llama").
- Estado del optimizador no incluido: no es posible reanudar el entrenamiento exactamente desde este checkpoint sin la configuración de `resume/` y el estado guardado en la máquina del autor.
- Adopción nula: 0 descargas y 0 likes, sin comunidad que haya validado el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.2000.5234
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
