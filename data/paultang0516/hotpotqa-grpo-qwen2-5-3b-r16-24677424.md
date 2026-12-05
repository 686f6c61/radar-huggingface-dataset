# paultang0516/hotpotqa-grpo-qwen2.5-3b-r16-24677424

## Resumen

El modelo `paultang0516/hotpotqa-grpo-qwen2.5-3b-r16-24677424` es un ajuste fino (fine-tuning) del modelo base Qwen2.5-3B-Instruct, publicado por el usuario paultang0516 en Hugging Face. Se trata de un checkpoint de investigación resultante de un entrenamiento con GRPO (Group Relative Policy Optimization) sobre el conjunto de datos HotpotQA, en el marco de un experimento de tipo Search-R1 orientado a tareas de razonamiento multi-salto con recuperación de información.

El modelo conserva la arquitectura transformer decoder-only del Qwen2.5-3B-Instruct original, con aproximadamente 3.000 millones de parámetros. El entrenamiento se realizó sobre un subconjunto muy reducido de datos: 128 preguntas con 16 rollouts por actualización, lo que lo convierte en un artefacto experimental más que en un modelo listo para producción.

Es relevante únicamente como referencia de investigación para quienes estudian entrenamiento con RL sobre tareas de question answering con búsqueda. No cuenta con descargas ni likes, y su model card es mínima, limitándose a describir la procedencia del checkpoint y la estructura de directorios del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | ~3.000 millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | qwen-research (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only de la familia Qwen2.5 con atención causal estándar y mecanismos de RoPE. Sobre esta base se aplicó un ajuste fino con GRPO (Group Relative Policy Optimization), una variante de optimización por política proximal que no requiere un modelo crítico separado y que estima ventajas relativas dentro de un grupo de rollouts. El entrenamiento se ejecutó como un job Delta (identificador 24677424) con 128 preguntas y 16 rollouts por actualización, lo que sitúa el volumen de datos en un rango muy pequeño y experimental.

El dataset utilizado es HotpotQA, un benchmark de question answering multi-salto que requiere razonar sobre múltiples documentos. El nombre del repositorio sugiere un pipeline de tipo Search-R1, en el que el modelo aprende a intercalar llamadas de búsqueda con razonamiento. Los checkpoints publicados corresponden a los pasos globales 150 y 200 (`global_step_150` y `global_step_200`). Existe además un directorio `failed-job-24046825-incomplete-step-25` que, según la model card, solo contiene dos ficheros de configuración de un guardado fallido anterior y ningún peso. No se documentan detalles sobre composición del dataset, número total de tokens, ni si hubo etapas adicionales de RLHF o DPO más allá del GRPO descrito.

## Capacidades

- Generación de texto y razonamiento multi-salto, heredados del modelo base Qwen2.5-3B-Instruct.
- Entrenamiento específico para question answering con recuperación sobre HotpotQA, orientado a encadenar búsquedas y razonamiento.
- Soporte de tool calling / function calling heredado del modelo base (no verificado en este checkpoint).
- Capacidades multilingües heredadas del modelo base (no documentadas en esta ficha).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Investigación en aprendizaje por refuerzo para QA con búsqueda: el checkpoint sirve como punto de partida para reproducir o extender experimentos de GRPO sobre HotpotQA con pipelines tipo Search-R1.
- Evaluación de recetas de entrenamiento: comparar los checkpoints de los pasos 150 y 200 permite analizar la evolución del comportamiento del modelo durante el entrenamiento RL.
- Baseline para experimentos de razonamiento multi-salto: útil para medir cómo un ajuste GRPO con pocos datos afecta al rendimiento en tareas que requieren combinar información de varios documentos.
- Estudio de degradación por sobreajuste: con solo 128 preguntas y 16 rollouts, el modelo es un caso práctico para analizar sobreajuste y olvido catastrófico en RL a pequeña escala.
- Prototipado de agentes de búsqueda en entornos controlados: permite probar la integración de llamadas de búsqueda en un bucle de razonamiento antes de escalar a modelos mayores.
- Docencia y divulgación: ejemplo concreto de cómo se publica un checkpoint intermedio de un job de entrenamiento y qué estructura de directorios genera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~3.000 millones de parámetros en fp16 se requieren aproximadamente 6-7 GB de VRAM, y en cuantización de 8 bits alrededor de 3-4 GB (estimaciones generales, no verificadas para este checkpoint).
- GPU recomendadas: no documentadas. Por tamaño, cabría en GPUs consumer como RTX 3060 (12 GB), RTX 4070, RTX 4090, así como en A100 o H100 para despliegues de mayor escala.
- Cabe en GPU consumer: sí, por el tamaño del modelo base, aunque no se confirma en la información proporcionada.
- Opciones de despliegue: transformers (librería declarada en la model card); vLLM, llama.cpp, Ollama o TGI no están documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| paultang0516/hotpotqa-grpo-qwen2.5-3b-r16-24677424 | ~3.000 M | no disponible | GRPO sobre HotpotQA (128 preguntas, 16 rollouts) | qwen-research | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-3B-Instruct | ~3.000 M | hasta 32.768 tokens (según documentación del modelo base) | SFT + preferencias | qwen-research | Hugging Face, ampliamente utilizado |
| Qwen/Qwen2.5-7B-Instruct | ~7.000 M | hasta 32.768 tokens (según documentación del modelo base) | SFT + preferencias | qwen-research | Hugging Face, ampliamente utilizado |

No se dispone de datos de rendimiento comparativo para este checkpoint frente a los modelos de la tabla.

## Limitaciones y advertencias

- Entrenamiento sobre un conjunto muy reducido (128 preguntas), lo que implica un alto riesgo de sobreajuste y escasa generalización.
- Checkpoint experimental sin evaluación publicada; no se recomienda su uso en producción.
- Riesgo elevado de alucinación, especialmente fuera del dominio de HotpotQA.
- Sesgos heredados del modelo base Qwen2.5-3B-Instruct, no documentados en esta ficha.
- Licencia qwen-research: restricciones para uso comercial; conviene revisar los términos del modelo base antes de cualquier despliegue.
- Idiomas soportados no documentados; se asume el comportamiento del modelo base, pero no está verificado.
- El directorio `failed-job-24046825-incomplete-step-25` no contiene pesos y no debe confundirse con un checkpoint utilizable.
- No hay información sobre cuantizaciones publicadas ni sobre formatos distintos de safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/paultang0516/hotpotqa-grpo-qwen2.5-3b-r16-24677424
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset HotpotQA: https://hotpotqa.github.io/
- Search-R1 (referencia del pipeline): no disponible en la información proporcionada.
