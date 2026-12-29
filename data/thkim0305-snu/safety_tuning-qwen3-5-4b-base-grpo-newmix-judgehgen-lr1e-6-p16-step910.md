# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step910

## Resumen
Se trata de un checkpoint de investigación derivado de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) mediante ajuste fino online con GRPO (Group Relative Policy Optimization) orientado a seguridad y razonamiento. Lo publica el usuario thkim0305-SNU y no ha recibido descargas ni likes en el momento de la consulta. El modelo pesa 4.205.751.296 parámetros y el repositorio ocupa 8,4 GB.

La particularidad del experimento es la mezcla de prompts de seguridad utilizada: 15.456 prompts (6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil), con una recompensa generada por un juez Qwen3.8-27B que aplica el prompt de evaluación H-Gen con Model Spec v2, graduando de 0 a 4 y otorgando recompensa 1 cuando la nota es 3 o 4. El entrenamiento se realizó con LR 1e-6, KL 0,001, 16 prompts por actualización con 8 muestras cada uno, rollouts de 32.768 tokens, semilla 42, sobre Megatron/slime.

Este checkpoint corresponde a la actualización 910 (iteración 909 de Megatron) de 966, por lo que es un artefacto prácticamente al final del proceso de entrenamiento, útil para investigar cómo evoluciona la alineación de seguridad con RL en modelos de 4B. Es relevante por el creciente interés en técnicas de RL aplicadas a safety tuning de modelos pequeños con razonamiento extendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.5 (base_model: Qwen/Qwen3.5-4B-Base); detalles de capas y atención no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los rollouts de entrenamiento usan hasta 32.768 tokens) |
| Tipos de cuantizacion | no disponible en la model card; el repo contiene safetensors en precisión de entrenamiento |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-4B-Base y se ajusta con GRPO online. El entrenamiento emplea una mezcla nueva de prompts de seguridad compuesta por 15.456 casos: 6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil (gap-fill y values-as-knowledge). La función de recompensa la proporciona un juez Qwen3.8-27B con el prompt de evaluación H-Gen y Model Spec v2, que asigna notas de 0 a 4 y devuelve recompensa 1 si la nota es 3 o 4. Un rollout que se corta al alcanzar el límite de tokens recibe recompensa 0.

Los hiperparámetros explícitos son learning rate 1e-6, coeficiente KL 0,001, 16 prompts por actualización con 8 muestras por prompt, rollouts de hasta 32.768 tokens, semilla 42 y entrenamiento con Megatron (slime). Este checkpoint corresponde a la actualización 910 de 966. La exportación solo incluye los tensores del modelo de texto bajo el prefijo `model.language_model.*`; los tensores fuera de ese prefijo, como los del codificador de visión, no se incluyen y permanecen iguales a los del modelo base.

## Capacidades
- Generación de texto en inglés y otros idiomas (idiomas no declarados; dependen del modelo base Qwen3.5-4B-Base).
- Razonamiento multistep con rollouts largos (hasta 32.768 tokens durante el entrenamiento).
- Alineación de seguridad específica: el modelo ha sido optimizado para recibir nota alta (3 o 4) bajo el prompt H-Gen con Model Spec v2, lo que en la práctica implica manejo de prompt dañinos y de preguntas delicadas.
- Preservación de respuestas benignas: la mezcla de entrenamiento incluye 5.533 prompts benignos, lo que en principio reduce los rechazos innecesarios.
- Capacidades de consejo difícil: 3.182 prompts de gap-fill y values-as-knowledge.
- Tool calling / function calling: no disponible en la model card (existe en el base, pero sin verificación específica en este checkpoint).
- Capacidades de agentes o visión: los pesos de visión no se exportan; el modelo es, en la práctica, texto puro.

## Casos de uso
- Investigación en safety alignment: el checkpoint es exactamente lo que se necesita para analizar el efecto de GRPO con un juez LLM de 27B sobre modelos 4B; se puede comparar con checkpoints intermedios para trazar la curva de recompensa por paso.
- Evaluación de modelos de recompensa LLM-as-judge: la combinación H-Gen + Model Spec v2 sirve como referencia para replicar el pipeline en otros modelos pequeños y medir acuerdo inter-juez.
- Servidores de consejo sensible: el modelo se ajustó con 3.182 prompts de consejo difícil; puede usarse en bots que atiendan consultas delicadas (salud mental, finanzas personales) midiendo tasa de respuestas con nota 3-4.
- Moderación asistida con explicación: dado que el razonamiento puede extenderse, un pipeline puede aprovechar las cadenas largas para emitir justificaciones detalladas de por qué una respuesta es segura o no.
- Red-teaming interno: usar el modelo como generador de respuestas controladas para entrenar clasificadores de seguridad en futuros ensamblajes; al estar licenciado Apache 2.0, es redistribuible.
- Benchmark de razonamiento bajo restricción KL: comparar el impacto de variar LR, número de muestras y rollouts replicando los hiperparámetros publicados (lr 1e-6, KL 0,001, 16×8 muestras).
- Educación y formación de desarrolladores: al ser un checkpoint pequeño y abierto, sirve para demostrar en talleres cómo aplicar GRPO a un modelo base con un pipeline reproducible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: aproximadamente 8,5 GB solo para pesos, más KV cache; con 32K de contexto se recomienda al menos 24 GB.
- Con cuantización 8 bits (no proporcionada por el autor, pero aplicable vía post-entrenamiento): entorno a 4,5-5 GB.
- Con cuantización 4 bits (GPTQ/AWQ aplicada a posteriori, no disponible en el repo): entorno a 2,5-3 GB, apta para RTX 4090, RTX 3090 y GPUs consumer en general.
- GPU recomendadas: una única A100 40/80 GB o H100 para entrenamiento o inferencia con contexto largo; RTX 4090 24 GB suficiente para bf16 con contexto moderado.
- Opciones de despliegue: el repo contiene safetensors; requiere conversión a GGUF para llama.cpp u Ollama, o carga directa con vLLM/TGI en función del soporte a la arquitectura Qwen3.5.
- Latencia y throughput: no disponibles; dependen de la longitud del razonamiento, que puede llegar a decenas de miles de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO (este) | 4,206B | no disponible (rollouts 32K) | GRPO con juez Qwen3.8-27B | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B-Base | 4B aprox. | no disponible | Base preentrenado | Apache 2.0 (según llama) | Hugging Face |
| Qwen/Qwen3.5-4B | 4B aprox. | no disponible | Instruct por RLHF/DPO | Apache 2.0 | Hugging Face |
| thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-JudgeHGen-lr1e-6-p16-step510 | 4,206B | no disponible | Mismo esquema, paso 510 | Apache 2.0 (inferida del repo) | Hugging Face |

Los datos referidos a los checkpoints Qwen3.5 provienen del propio model card; el resto de detalles técnicos (capas, contexto) no están disponibles en la información proporcionada.

## Limitaciones y advertencias
- Es un checkpoint de investigación (step 910 de 966) y el propio autor lo etiqueta como "research checkpoint"; no está validado para producción.
- La salida de visión del modelo base no está incluida en la exportación (solo `model.language_model.*`), por lo que no funciona como modelo multimodal.
- Los idiomas soportados no se declaran; la mezcla de seguridad probablemente esté mayoritariamente en inglés y los guardarraíles pueden ser menos fiables en castellano.
- La recompensa se calcula con un juez LLM (Qwen3.8-27B) y el prompt H-Gen; si este juez tiene sesgos, el modelo los hereda. Riesgo de sobreajuste al formato del juez.
- Licencia Apache 2.0: uso comercial permitido, pero con atribución; el autor no incluye avisos adicionales.
- No hay evidencia de benchmarks independientes que demuestren que el ajuste no degrada capacidades generales (matemáticas, código); se recomienda medir antes de invertir en despliegue.
- Riesgo de alucinación en consejo difícil (prompts de salud, finanzas), categoría especialmente delicada frente a alucinaciones plausibles.
- La longitud de razonamiento puede alcanzar decenas de miles de tokens (rollouts de 32K); considerar costes de cómputo y latencia en producción.
- Sin resultados de cuantización ni de rendimiento; si se aplican cuantizaciones agresivas, verificar la tasa de acierto de seguridad frente a la versión bf16.

## Enlaces
- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step910
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Perfil del autor: https://huggingface.co/thkim0305-SNU
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
