# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step195

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step195 es un checkpoint de investigación publicado por el usuario thkim0305-SNU. Consiste en un ajuste fino mediante GRPO (Group Relative Policy Optimization) online sobre el modelo base Qwen/Qwen3.5-4B-Base (revisión 1001bb4d), orientado a seguridad (safety tuning) y razonamiento. El ajuste se realizó sobre una mezcla de 15.456 prompts de seguridad: 6.741 dañinos (harmful), 5.533 benignos y 3.182 de consejo difícil (difficult advice).

El entrenamiento utiliza un juez externo Qwen3.8-27B que aplica el prompt de evaluación H-Gen con Model Spec v2, con una escala de notas de 0 a 4 y recompensa 1 únicamente cuando la nota es 3 o 4. El proceso se ejecutó con slime Megatron, lr 1e-6, coeficiente KL 0.001, 16 prompts por actualización con 8 muestras cada uno y rollouts de hasta 32.768 tokens (un rollout truncado en el límite recibe recompensa 0), con semilla 43. Este checkpoint corresponde a la actualización 195 (iteración 194 de Megatron) de un total de 966, por lo que es un estado intermedio de entrenamiento y no un modelo final.

Su relevancia es metodológica: documenta con detalle la configuración de un pipeline de RL para alineamiento de seguridad sobre un modelo de 4B, lo que lo hace útil para reproducibilidad y estudio de dinámicas de GRPO con jueces LLM, más que como modelo listo para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según la etiqueta qwen3_5); detalles internos no disponibles |
| Parametros totales | 4B (según el nombre del checkpoint y el modelo base Qwen3.5-4B-Base); recuento exacto no disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; los rollouts de entrenamiento usan hasta 32.768 tokens |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en precisión de entrenamiento; no se publican variantes GGUF ni AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base y se ajusta con GRPO online. La señal de recompensa proviene de un juez Qwen3.8-27B que evalúa cada respuesta con el prompt de juicio H-Gen bajo Model Spec v2, asignando una nota de 0 a 4; solo las notas 3 y 4 otorgan recompensa 1. La mezcla de prompts de entrenamiento (Newmix) combina 6.741 prompts dañinos, 5.533 benignos y 3.182 de consejo difícil, con el objetivo declarado de cubrir huecos (gap-fill) y tratar valores como conocimiento (values-as-knowledge).

Hiperparámetros documentados: learning rate 1e-6, coeficiente KL 0.001, 16 prompts por actualización con 8 muestras por prompt (128 rollouts por update), longitud máxima de rollout de 32.768 tokens con penalización de recompensa 0 al truncar, semilla 43 y framework slime Megatron. El checkpoint corresponde a la actualización 195 de 966 (iteración Megatron 194). Los tensores ajenos al modelo de texto entrenado se copian del modelo base.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen3.5-4B-Base.
- Alineamiento de seguridad: respuestas a prompts dañinos, benignos y de consejo difícil según los criterios de Model Spec v2 con los que fue entrenado.
- Razonamiento explícito: el entrenamiento usa rollouts largos (hasta 32.768 tokens), lo que sugiere soporte de cadenas de razonamiento extendidas; la model card no detalla el formato.
- Multilingüismo: no disponible (los idiomas del modelo no se enumeran).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades especiales (visión, audio, modo pensamiento): no disponibles.

## Casos de uso

- Investigación en alineamiento de seguridad: el checkpoint permite estudiar la evolución de las políticas de seguridad frente a prompts dañinos en una iteración concreta (195/966) y comparar configuraciones de GRPO con juez LLM.
- Reproducibilidad de pipelines de RL: los hiperparámetros completos (lr, KL, tamaño de lote, semilla, framework) permiten replicar o continuar el entrenamiento desde este estado.
- Evaluación de jueces LLM: sirve como caso de estudio para analizar cómo la escala de notas 0-4 de un juez de 27B moldea el comportamiento del modelo entrenado.
- Generación de datos sintéticos de seguridad: puede emplearse para producir respuestas etiquetadas sobre prompts dañinos, benignos y de consejo difícil, sujeto a revisión humana.
- Experimentos de robustez ante jailbreaks: al estar específicamente ajustado en seguridad, es un candidato para probar ataques y medir su eficacia relativa frente al base.
- Base para fine-tuning posterior: al mantener la licencia Apache 2.0 y el formato safetensors, puede servir de punto de partida para adaptaciones de dominio con un coste de cómputo moderado (4B).
- Investigación sobre truncamiento en rollouts largos: la penalización de recompensa 0 al alcanzar 32.768 tokens lo hace útil para estudiar el efecto de límites de contexto en el aprendizaje por refuerzo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa (no inferida de los pesos del repositorio), un modelo de 4B en BF16 ocupa aproximadamente 8 GB de pesos, más overhead de activaciones y caché KV.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño de parámetros declarado en el nombre, cabría en GPUs de 24 GB o superiores, pero no hay confirmación del autor.
- Cabida en GPU de consumo: no confirmado; sin datos de cuantización publicados en el repo.
- Opciones de despliegue: no disponibles en la model card (los pesos están en safetensors; la compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-...-step195 | 4B (según nombre) | No disponible | Sin benchmarks publicados | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-4B-Base (modelo base) | 4B | No disponible | No disponible | No disponible en esta ficha | Hugging Face |
| Otros modelos de seguridad de ~4B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de alternativas en la información proporcionada, por lo que la comparativa queda limitada a la relación con su modelo base.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigación (paso 195 de 966), por lo que su comportamiento está lejos de ser un modelo convergido o final.
- La señal de recompensa depende por completo de un juez LLM (Qwen3.8-27B con H-Gen/Model Spec v2), lo que introduce sesgos del juez en el modelo entrenado (reward hacking potencial, sobreajuste a la escala 0-4).
- Riesgo de alucinación: no hay datos publicados sobre tasas de alucinación; el modelo base es un modelo de 4B y el ajuste RL no está orientado a factualidad.
- Sesgos conocidos: no documentados por el autor; los derivados del corpus de prompts de seguridad no se describen.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingüe.
- La penalización de recompensa 0 al truncar en 32.768 tokens puede sesgar el entrenamiento hacia respuestas más cortas o penalizar tareas de razonamiento largo.
- No hay datos de context length efectivo, cuantizaciones ni soporte de herramientas; el uso en producción requeriría validación propia.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos, pero el modelo se distribuye sin garantías y "tal cual".

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step195
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado en la información disponible otros enlaces (papers, blogs, repos o demos).
