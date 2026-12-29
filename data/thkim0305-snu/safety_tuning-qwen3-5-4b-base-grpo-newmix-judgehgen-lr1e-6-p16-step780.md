# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step780

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step780 es un checkpoint de investigación publicado por thkim0305-SNU que aplica ajuste fino de seguridad mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-4B-Base en su revisión 1001bb4d. El entrenamiento se realiza en línea sobre una mezcla nueva de prompts de seguridad (15.456 prompts: 6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil) con una recompensa otorgada por un juez Qwen3.8-27B que aplica el prompt de evaluación H-Gen con Model Spec v2 (nota 0-4; recompensa 1 si la nota es 3 o 4).

El modelo resuelve el problema de alinear un modelo base de 4,2 mil millones de parámetros hacia comportamientos seguros y razonables sin degradar en exceso su utilidad, combinando generación de razonamiento con recompensas por criterios de especificación. Este checkpoint corresponde a la actualización 780 (iteración Megatron 779) de un total de 966, por lo que es un estado intermedio del entrenamiento y no un modelo finalizado.

Su relevancia radica en ser una muestra reproducible y abierta de cómo se lleva a cabo un ajuste de seguridad con RL a gran escala (rollouts de 32.768 tokens, 16 prompts por 8 muestras por actualización), aunque, al ser un checkpoint de investigación con 0 descargas y 0 likes, debe tratarse con cautela para cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, no se especifica detalle de capas ni atención) |
| Parametros totales | 4.205.751.296 (4,2 B) |
| Parametros activos | no disponible (no se indica MoE) |
| Longitud de contexto | no disponible en la model card; rollouts de entrenamiento de 32.768 tokens |
| Tipos de cuantizacion | no disponible (solo safetensors publicados) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño de repo 8,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) y se ajusta con GRPO en línea sobre una mezcla de prompts de seguridad de 15.456 ejemplos: 6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil, con un enfoque de "gap-fill + values-as-knowledge". La recompensa la produce un juez Qwen3.8-27B con el prompt de evaluación H-Gen y Model Spec v2, que asigna una nota de 0 a 4 y concede recompensa 1 cuando la nota es 3 o 4.

Los hiperparámetros del entrenamiento son: tasa de aprendizaje 1e-6, penalización KL de 0,001, 16 prompts por 8 muestras por actualización (p16), rollouts de 32.768 tokens con recompensa 0 si el rollout se corta por límite, semilla 42 y framework slime Megatron. El checkpoint exportado contiene únicamente los tensores del modelo de texto (model.language_model.*); los tensores fuera de ese prefijo, como el codificador de visión, corresponden al modelo base.

## Capacidades

- Generación de texto y razonamiento: es un modelo base afinado con recompensas por especificación, orientado a respuestas seguras y razonadas.
- Seguridad y alineación: entrenado específicamente para reducir respuestas dañinas y manejar prompts de consejo difícil.
- Razonamiento de múltiples pasos: el entrenamiento con GRPO y rollouts largos fomenta cadenas de razonamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Agentes y visión: no disponible en la información proporcionada. El repo no incluye tensores del codificador de visión, por lo que las capacidades de visión del modelo base no se conservan en este export.

## Casos de uso

- Evaluación de alineación de seguridad: uso como checkpoint de referencia para analizar el efecto de 780 actualizaciones GRPO sobre un modelo base de 4B, comparando con estados anteriores y posteriores.
- Investigación de RLHF/GRPO: reproducción o estudio del pipeline slime Megatron con penalización KL 0,001 y rollouts de 32.768 tokens, útil para validar metodología de entrenamiento.
- Generación de datos de entrenamiento seguros: el modelo puede emplearse para producir respuestas etiquetadas por seguridad en conjuntos de destilación, dado su ajuste con Model Spec v2.
- Filtrado de prompts dañinos y benignos: su entrenamiento con 15.456 prompts categorizados permite usarlo como clasificador o generador de juicios preliminares en pipelines de moderación.
- Investigación en evaluación con juez LLM: su recompensa basada en un juez Qwen3.8-27B con prompt H-Gen lo convierte en un caso de estudio sobre cómo se diseñan recompensas con modelos juez.
- Benchmark de seguridad en español: puede evaluarse en tareas de seguridad en castellano para comprobar el comportamiento de un modelo entrenado principalmente con datos en inglés, siempre que se valide el resultado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8,4 GB de pesos, más overhead de activaciones y KV cache; ronda los 10-12 GB para contextos moderados.
- Cuantización no disponible en el repo: no se han publicado pesos GGUF ni AWQ/GPTQ; habría que cuantizar manualmente el safetensors.
- GPU recomendadas: H100, A100, L40S para producción; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) funcionan en bf16; en GPUs de 16 GB (RTX 4080, 4060 Ti 16GB) haría falta cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previo a conversión a GGUF) y Transformers; Ollama requeriría crear un GGUF propio. No hay ficheros de despliegue incluidos.
- Latencia y throughput: no disponibles. Se desaconseja su uso en producción directa por ser un checkpoint intermedio de investigación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-...-step780 | 4,2 B | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B-Base (base original) | 4,2 B | no disponible | Apache 2.0 (según tags heredados) | Pública, ampliamente distribuida |
| Otros checkpoints de seguridad sobre Qwen3.5 | no disponible | no disponible | no disponible | no disponible |

No se dispone de benchmarks ni de checkpoints equivalentes en la información proporcionada para una comparación cuantitativa; la comparativa se limita a la relación con su modelo base.

## Limitaciones y advertencias

- Es un checkpoint de investigación intermedio (actualización 780 de 966) y no un modelo final; su rendimiento puede ser inestable.
- 0 descargas y 0 likes: no hay evidencia de uso ni de validación por terceros.
- El export no contiene tensores del codificador de visión; las capacidades de visión del modelo base no están disponibles en este checkpoint.
- Riesgo de alucinación no evaluado en la información disponible.
- Idioma: no se especifican los idiomas soportados; los datos de entrenamiento están en inglés y su comportamiento en castellano no está verificado.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones de atribución y avisos de cambios, pero la falta de benchmarks y de model card detallada hace recomendable no desplegarlo en producción sin evaluación propia.
- La recompensa del entrenamiento depende de un juez Qwen3.8-27B externo, por lo que el modelo puede heredar sesgos o errores de ese juez.
- El corte de rollouts a 32.768 tokens con recompensa 0 puede haber penalizado respuestas largas durante el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step780
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
