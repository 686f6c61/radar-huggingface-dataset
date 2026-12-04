# patrickamadeus/alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.3500.5334

## Resumen

alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.3500.5334 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en ALFWorld, un entorno textual de tareas del hogar (TextWorld) en el que el modelo debe navegar entre habitaciones, manipular objetos y completar instrucciones de varios pasos. Lo publica el usuario patrickamadeus en Hugging Face y emplea la metodología "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), combinando filas de experiencia experta con filas de autorreflexión generadas por el propio modelo.

El modelo parte de la arquitectura Llama 3.2 de 3B parametros (3.606.752.256 pesos reales en safetensors) y se entrena con supervisión completa en bf16 sobre 42.666 filas (21.335 expertas y 21.331 de reflexión) del dataset osunlp/early-experience. El checkpoint publicado corresponde a la actualización 3.500 de un calendario de 5.334, es decir, 1,31 épocas, y reporta una tasa de éxito del 75,8% en 128 episodios de la partición valid_seen de ALFWorld.

Su relevancia es acotada pero específica: es un artefacto de investigación reproducible para estudiar cómo la experiencia temprana y la autorreflexión mejoran el comportamiento de agentes de tamaño pequeño en entornos de planificación de lenguaje, sin necesidad de modelos de decenas de miles de millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); ventana nativa de Llama 3.2 3B: no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bf16) |
| Idiomas soportados | no disponible (hereda los del modelo base, sin evaluación específica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamaño del repo | 7,2 GB |
| Framework de entrenamiento | LlamaFactory (SFT, parámetros completos, bf16, gradient checkpointing) |
| Hardware de entrenamiento | 4 x A100 40 GB, DeepSpeed ZeRO-2 |
| Optimizador | paged AdamW 8-bit, lr 1e-05, coseno con 3% warmup, seed 0 |
| Batch | 16 filas por actualización (4 por GPU) |
| Checkpoint | actualización 3.500 de 5.334 (1,31 épocas) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Llama 3.2 3B Instruct (decoder-only con atención causal estándar y RoPE), sin modificaciones estructurales. El entrenamiento es un ajuste fino supervisado de todos los parámetros en bf16 con gradient checkpointing, distribuido en 4 A100 de 40 GB mediante DeepSpeed ZeRO-2 en paralelo de datos. La pérdida se calcula sobre cada turno del asistente en las filas multi-turno, de modo que todas las respuestas intermedias del agente son objetivos de entrenamiento, no solo la final.

Los datos provienen de osunlp/early-experience (carpeta alfworld/): 21.335 filas expertas derivadas de los recorridos dorados de los juegos de entrenamiento de ALFWorld y 21.331 filas de reflexión del propio release. El nombre del modelo indica la variante "SR" (self-reflection) mezclada con filas expertas ("ILSR"). No se menciona RLHF, DPO ni ninguna etapa de preferencias; el proceso es exclusivamente SFT sobre trayectorias. La innovación metodológica es la incorporación de experiencia temprana autorreflexiva como datos de supervisión para agentes pequeños.

## Capacidades

- Razonamiento secuencial y planificación de acciones en entornos textuales tipo ALFWorld (navegar, coger, examinar, calentar, limpiar, colocar objetos).
- Generación de texto y diálogo multi-turno heredada del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones de varios pasos con estado del entorno persistente entre turnos.
- Formato de acciones y observaciones propio de ALFWorld, aprendido durante el ajuste.
- Capacidad de autorreflexión sobre trayectorias previas, inducida por las filas de reflexión del dataset.
- Soporte de tool calling / function calling: no disponible de forma explícita; se hereda lo que ofrezca el modelo base, sin evaluación específica.
- Capacidades multilingües: no evaluadas; el entrenamiento se realiza sobre texto en inglés de ALFWorld.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes de lenguaje: servir como checkpoint de referencia para reproducir el método de experiencia temprana (Zhang et al.) y comparar curvas de éxito frente a otros brazos del mismo recetario.
- Evaluación de agentes en entornos TextWorld: desplegar el modelo como política en ALFWorld valid_seen o en variantes del entorno para medir tasa de éxito con el protocolo descrito (máximo 50 pasos, temperatura 0,4, top-p 1,0).
- Estudio de autorreflexión en modelos pequeños: analizar qué tipo de errores corrige la mezcla de filas de reflexión frente a un ajuste solo con filas expertas.
- Generación de trayectorias sintéticas: usar el modelo para producir rollouts que alimenten posteriores etapas de entrenamiento o destilación en agentes mayores.
- Prototipado de asistentes domésticos simulados: integrar el modelo en un simulador de hogar para validar pipelines de percepción textual y planificación antes de pasar a entornos reales.
- Docencia y experimentación con hardware modesto: al ser un modelo de 3B, permite reproducir experimentos de agentes en una sola GPU consumer con cuantización, algo inviable con modelos de 70B.
- Análisis de robustez ante instrucciones ambiguas: estudiar la tasa de fallo del agente en episodios con instrucciones compuestas o con objetos fuera de la vista inicial.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| ALFWorld valid_seen (tasa de éxito) | 75,8% | 128 episodios, worker seeds 1000+, máximo 50 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte que no existe conjunto de validación separado y que los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuación del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 10 y 14 GB para inferencia con contexto de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o inferencia de alto throughput; RTX 4090, RTX 3090 o L40S para inferencia en bf16.
- GPU consumer: cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bf16; en RTX 4060 Ti 16 GB o RTX 4070 Ti 12 GB es viable con cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM y TGI para serving en bf16; llama.cpp y Ollama con conversión a GGUF; transformers con accelerate para prototipos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.3500.5334 | 3,6B | 4.096 (entrenamiento) | Agente ALFWorld con autorreflexión | llama3.2 | Hugging Face, 30 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (nativo) | Instrucciones generales | llama3.2 | Hugging Face, ampliamente disponible |
| Otros brazos del recetario early-experience sobre Llama-3.2-3B | 3,6B | 4.096 | Agente ALFWorld (experto puro u otras mezclas) | llama3.2 | Repositorio del autor, no verificados en esta ficha |

No se dispone de datos de benchmarks comparativos con otros modelos de agente en la información proporcionada; la única cifra publicada es la tasa de éxito del 75,8% en valid_seen.

## Limitaciones y advertencias

- El checkpoint está incompleto: corresponde a la actualización 3.500 de 5.334, por lo que no representa el modelo final del calendario de entrenamiento.
- No hay conjunto de validación separado; la selección de checkpoint se hace sobre el mismo test, lo que introduce sesgo optimista en el 75,8% reportado.
- El modelo está especializado en ALFWorld y su formato de acciones; su rendimiento fuera de ese entorno no está evaluado y probablemente degrade las capacidades generales del base.
- Riesgo de alucinación de acciones u objetos no presentes en el entorno; el agente puede generar comandos inválidos que el simulador rechaza.
- Idiomas: el entrenamiento es en inglés; no hay evaluación multilingüe y el uso en castellano no está validado.
- Sesgos: no documentados por el autor; al derivar de Llama 3.2 hereda los sesgos del modelo base, sin mitigaciones específicas.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta, que incluyen restricciones y obligaciones de atribución; conviene revisarla antes de producción.
- Solo se publican pesos, sin estado del optimizador, lo que dificulta reanudar el entrenamiento desde este punto.
- El repositorio tiene 30 descargas y 0 likes; no hay evidencia de validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.3500.5334
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del método (Agent Learning via Early Experience, Zhang et al.): https://arxiv.org/abs/2510.08558
- Dataset osunlp/early-experience: https://huggingface.co/datasets/osunlp/early-experience
- ALFWorld (entorno): https://alfworld.github.io/
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
