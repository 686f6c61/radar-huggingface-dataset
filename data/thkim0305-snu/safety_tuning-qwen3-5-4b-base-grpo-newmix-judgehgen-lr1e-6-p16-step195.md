# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step195

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step195 es un checkpoint de investigación obtenido mediante ajuste fino con GRPO (online) sobre Qwen3.5-4B-Base, un transformer denso de aproximadamente 4.205 millones de parámetros. Lo publica el autor thkim0305-SNU bajo licencia Apache 2.0 y su objetivo es el ajuste de seguridad (safety tuning) del modelo base: alinear las respuestas frente a peticiones dañinas, consultas benignas y peticiones de consejo difícil mediante una recompensa basada en un juez externo.

El entrenamiento emplea una mezcla de 15.456 prompts (6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil) combinando técnicas de relleno de huecos y valores como conocimiento. Las recompensas las asigna un juez Qwen3.8-27B con el prompt de evaluación H-Gen siguiendo el Model Spec v2, con una escala de notas 0-4 y recompensa 1 cuando la nota es 3 o 4. El checkpoint corresponde a la actualización 195 de 966.

Su relevancia es doble: por un lado muestra una receta reproducible de RL con GRPO aplicada a una tarea de seguridad sobre un modelo base compacto; por otro, es un export parcial (solo los tensores del modelo de texto, `model.language_model.*`) pensado para investigación, no para despliegue directo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-4B-Base, sin detalles adicionales en la información disponible) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (los rollouts usan hasta 32.768 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d), un transformer denso de 4.205 millones de parámetros. El ajuste se realiza con GRPO online en línea (no off-line): un juez Qwen3.8-27B evalúa las respuestas generadas usando el prompt de evaluación H-Gen con Model Spec v2, asignando una nota de 0 a 4 y otorgando recompensa 1 solo si la nota es 3 o 4.

Hiperparámetros del entrenamiento: ratio de aprendizaje 1e-6, coeficiente de KL 0,001, 16 prompts x 8 muestras por actualización, rollouts de hasta 32.768 tokens (los rollouts que alcanzan el límite reciben recompensa 0), semilla 42 y framework slime Megatron. El checkpoint publicado corresponde a la actualización 195 (iteración Megatron 194) de un total de 966. El export contiene únicamente los tensores entrenados del modelo de texto (`model.language_model.*`); el resto de tensores (por ejemplo, el codificador de visión) corresponden a los del modelo base.

## Capacidades

- Generación de texto en un modelo base de tamaño 4B, con alineamiento específico de seguridad tras el ajuste GRPO.
- Respuestas frente a prompts dañinos, benignos y de consejo difícil, evaluadas con el Model Spec v2.
- Razonamiento dentro de la ventana de rollout de 32.768 tokens (etiquetas think gestionadas por el formato Qwen).
- Capacidad de mantener un comportamiento consistente bajo el criterio del juez H-Gen.
- Tool calling / function calling y soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües específicas: no disponibles en la información proporcionada.
- Capacidades de visión: el export no incluye los tensores del codificador de visión, por lo que no están entrenadas en este checkpoint.

## Casos de uso

- Investigación de recetas de RL para seguridad: el checkpoint permite reproducir o comparar variantes de GRPO (learning rate, número de prompts por actualización, número de muestras) en tareas de seguridad sobre un modelo base de 4B.
- Análisis de seguridad de modelos base: estudiar cómo el recompensado con un juez de mayor tamaño (Qwen3.8-27B) desplaza el comportamiento del modelo de 4B frente a prompts dañinos en comparación con el modelo base.
- Evaluación de prompts de consejo difícil: usar el modelo como sujeto de pruebas en bancos que combinan peticiones benignas y de consejo ambiguo.
- Estudio de la técnica de relleno de huecos y valores como conocimiento: comprobar la eficacia de esta combinación de prompts en una tarea concreta de alineamiento.
- Aprendizaje y réplica de recetas GRPO: punto de partida para experimentos con ajuste fino mediante refuerzo en entornos con recursos limitados (4B es un tamaño manejable).
- Comparación con checkpoints intermedios e intermedios de la misma receta: al tratarse del paso 195 de 966, permite estudiar la evolución del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,4 GB en fp16 según el tamaño del repositorio; en cuantización a 4 bits se podría reducir a alrededor de 2,5-3 GB, aunque el tipo de cuantización no está confirmado en la documentación.
- GPU recomendadas: no disponibles explícitamente; por tamaño (4B), una NVIDIA A10G, L4, A100 o H100 permitirían inferencia cómoda, así como RTX 4090/3090.
- Cabe en GPU de consumo (RX 7900, RTX 4090, RTX 3090) en cuantización de 4 u 8 bits; en fp16 cabe en GPUs con 12 GB o más, con margen limitado.
- Opciones de despliegue: vLLM, Hugging Face Transformers, llama.cpp, Ollama y TGI son compatibles con safetensors de un transformer denso, aunque las cuantizaciones GGUF/AWQ no están validadas para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base (este) | 4,2B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base (base) | ~4,2B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen3-8B (referencia de tamaño superior) | 8B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Modelos de seguridad tipo Llama Guard / ShieldGemma | 7B y 9B | No disponible | No disponible | Licencias específicas | Hugging Face |

No hay datos de benchmarks ni comparativas disponibles en la información proporcionada; la tabla refleja únicamente datos de identidad y licencia.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor lo etiqueta como "research checkpoint", sin validación de producción.
- Export parcial: solo se incluyen los tensores del modelo de lenguaje (model.language_model.*); el codificador de visión y otros módulos no están afinados y provienen del modelo base, lo que implica un comportamiento multimodal sin ajuste.
- Riesgo de alucinación y sesgos: no hay evaluación publicada de sesgos, toxicidad o alucinación en la información disponible.
- Sin datos de benchmarks: al no haber métricas publicadas no se puede garantizar el rendimiento frente a otras alternativas.
- Longitud de contexto efectiva del export no documentada; los entrenamientos usan rollouts de hasta 32.768 tokens, pero la ventana oficial del modelo base no se especifica.
- Licencia Apache 2.0: permite uso comercial, aunque el checkpoint, procedente de investigación universitaria, puede no estar sometido a los mismos controles de seguridad que los modelos ajustados de producción.
- Dependencia del juez Qwen3.8-27B: el comportamiento del modelo está moldeado por el prompt H-Gen y el Model Spec v2, por lo que los sesgos del juez podrían trasladarse al modelo ajustado.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step195
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Otros enlaces, papers o repositorios relevantes: no disponibles en la información proporcionada.
