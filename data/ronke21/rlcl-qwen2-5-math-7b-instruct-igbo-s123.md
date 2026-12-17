# ronke21/rlcl-Qwen2.5-Math-7B-Instruct-igbo-s123

## Resumen

`ronke21/rlcl-Qwen2.5-Math-7B-Instruct-igbo-s123` es un ajuste fino (fine-tune) del modelo Qwen2.5-Math-7B-Instruct de Alibaba, publicado por el usuario `ronke21`. Se trata de un experimento de investigación etiquetado con los términos `rlcl` (probablemente *reinforcement learning / continual learning*) y `forgetting`, lo que sugiere que el objetivo es estudiar el olvido catastrófico al adaptar un modelo matemático especializado a un idioma de bajos recursos como el igbo. El sufijo `s123` y la mención de `lora-merged` indican que los adaptadores LoRA se han fusionado en los pesos base para su distribución.

El modelo conserva la arquitectura y el tamaño del Qwen2.5-Math-7B-Instruct original: 7.615.616.512 parámetros en formato safetensors, con una ventana de contexto de 4.096 tokens (la del Qwen2.5 estándar). El repositorio ocupa 15,2 GB, coherente con pesos en precisión bf16/fp16. Su relevancia es principalmente académica: sirve como punto de comparación para medir cuánto rendimiento matemático se degrada al hacer fine-tuning multilingüe, y para evaluar estrategias de mitigación del olvido en modelos especializados.

El acceso está restringido (gated) en Hugging Face, por lo que es necesario aceptar las condiciones del autor antes de descargarlo. No se han publicado métricas de evaluación ni detalles del dataset de entrenamiento en la información disponible, lo que limita su uso directo en producción sin una validación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (heredada de Qwen2.5-Math-7B-Instruct) |
| Tipos de cuantizacion | No disponible en la model card; compatible con cuantizaciones estándar de Qwen2 (GGUF, AWQ, GPTQ) por arquitectura |
| Idiomas soportados | No disponibles oficialmente; el nombre sugiere igbo además de inglés/chino del base |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-Math-7B-Instruct |
| Libreria | transformers |
| Tamano del repo | 15,2 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Math-7B-Instruct: un transformer decoder-only denso de 7,6 mil millones de parámetros, entrenado originalmente por Alibaba con énfasis en razonamiento matemático (cadena de pensamiento, resolución de problemas en inglés y chino) y posteriormente ajustado con instrucciones. El contexto nativo es de 4.096 tokens.

Sobre ese modelo base, el autor ha aplicado un ajuste fino con LoRA que posteriormente se ha fusionado en los pesos (`lora-merged`). Las etiquetas `rlcl` y `forgetting` apuntan a un experimento de aprendizaje continuo o aprendizaje por refuerzo orientado a medir el olvido catastrófico al introducir el igbo como idioma objetivo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni hiperparámetros del LoRA. Tampoco se documenta ninguna innovación técnica adicional más allá de la fusión de adaptadores.

## Capacidades

- Generación de texto conversacional en formato instruct (etiqueta `conversational`).
- Razonamiento matemático heredado del modelo base Qwen2.5-Math-7B-Instruct (resolución de problemas, cadenas de pensamiento).
- Capacidad potencial de generación en igbo, según el nombre del repositorio; no verificada en la model card.
- Compatibilidad con `text-generation-inference` y endpoints compatibles con la API de Hugging Face (`endpoints_compatible`).
- Soporte de tool calling y function calling: no documentado en esta ficha; el modelo base Qwen2.5 sí lo soporta, pero no hay confirmación de que el fine-tune lo preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como sujeto experimental para comparar el rendimiento matemático antes y después del ajuste en igbo, midiendo la degradación en benchmarks como GSM8K o MATH. Es adecuado porque el autor lo ha etiquetado explícitamente con `forgetting`.
- Evaluación de técnicas de mitigación (RLCL, replay, EWC): se puede usar como línea base frente a otros checkpoints de la misma serie (`s123` sugiere una semilla o paso concreto) para comparar curvas de retención.
- Fine-tuning multilingüe de bajo recursos: como ejemplo reproducible de cómo adaptar un modelo matemático a un idioma africano de bajos recursos mediante LoRA fusionado.
- Generación de problemas matemáticos en igbo: si el ajuste ha funcionado, el modelo podría producir explicaciones matemáticas en igbo para fines educativos, aunque requiere validación humana por la ausencia de métricas.
- Estudio de transferencia lingüística: analizar si el razonamiento matemático aprendido en inglés/chino se transfiere al igbo o si el modelo recurre a code-switching.
- Base para experimentos de destilación o merging: al estar en safetensors y ser compatible con transformers, puede integrarse en pipelines de investigación que combinen checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: ~15,2 GB de pesos, por lo que se necesitan al menos 16-18 GB de VRAM considerando caché KV y overhead.
- En cuantización de 8 bits: ~8 GB de VRAM; en 4 bits (GPTQ/AWQ/GGUF Q4): ~4,5-5 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto completo.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16; en RTX 3090 (24 GB) igualmente; en GPUs de 12-16 GB solo con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers, vLLM, TGI (el repo incluye la etiqueta `text-generation-inference`), llama.cpp/Ollama si se generan GGUF (no incluidos en el repo), y endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 7,6 B denso, en A100 se espera un throughput típico de varios cientos de tokens por segundo con batching, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ronke21/rlcl-Qwen2.5-Math-7B-Instruct-igbo-s123 | 7,6 B | 4.096 | Matemáticas + igbo (experimento) | No disponible | Gated |
| Qwen/Qwen2.5-Math-7B-Instruct | 7,6 B | 4.096 | Matemáticas (oficial) | Apache 2.0 (según el modelo base) | Abierto |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 (con RoPE scaling) | Instrucciones generales | Apache 2.0 | Abierto |
| DeepSeek-Math-7B-Instruct | 7 B | 4.096 | Matemáticas | DeepSeek License | Abierto |

El checkpoint de `ronke21` se diferencia del Qwen2.5-Math-7B-Instruct oficial únicamente por el ajuste LoRA fusionado orientado al igbo y al estudio del olvido; no hay datos que permitan afirmar que supere al base en ninguna tarea. Frente a Qwen2.5-7B-Instruct, el contexto es menor (4.096 frente a 32.768) y la especialización matemática es mayor en el base Math.

## Limitaciones y advertencias

- Ausencia total de métricas: no hay benchmarks, ni evaluación de olvido, ni comparación con el modelo base; no se puede garantizar que el ajuste en igbo no haya degradado el razonamiento matemático.
- Licencia no disponible: impide determinar si el uso comercial está permitido; además, el acceso es restringido (gated), lo que añade fricción para su despliegue.
- Dataset de entrenamiento desconocido: no se sabe qué proporción de datos en igbo se usó, ni si hubo datos sintéticos o traducciones automáticas, lo que afecta a la fiabilidad lingüística.
- Riesgo de alucinación: como todo modelo de 7 B, especialmente tras un fine-tune no evaluado, puede generar pasos matemáticos plausibles pero incorrectos.
- Idiomas soportados no documentados: el igbo puede estar mal cubierto y el modelo podría mezclar inglés, chino e igbo en las respuestas.
- Contexto limitado a 4.096 tokens: insuficiente para tareas de razonamiento matemático extenso o conversaciones multi-turno largas.
- Etiquetas think: la model card no menciona etiquetas think ni modo de razonamiento explícito; el comportamiento de cadena de pensamiento del base puede haberse alterado tras el ajuste.
- Checkpoint de investigación: no se recomienda su uso en producción sin una validación exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-Math-7B-Instruct-igbo-s123
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-7B-Instruct
- Repositorio oficial de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper de Qwen2.5 (referencia del base): https://arxiv.org/abs/2412.15115
