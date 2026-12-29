# vukien2301/Llama-3.2-1B-twinpath-7b1b-merge-tp_kd

## Resumen

Llama-3.2-1B-twinpath-7b1b-merge-tp_kd es un checkpoint del estudiante de una ejecución de destilación de conocimiento cruzada entre tokenizadores (cross-tokenizer knowledge distillation) denominada TwinPath, en la que se transfiere comportamiento de un profesor Qwen2.5-7B-Instruct a un estudiante Llama-3.2-1B. El autor es el usuario de Hugging Face vukien2301 y el modelo parte de su propio checkpoint SFT previo, vukien2301/llama-3.2-1b-deita-sft-student.

El checkpoint corresponde a la variante "tp_kd" de la ejecución "7b1b-merge" (semilla 0), definida por el autor como el control denso del método: el mismo entrenamiento aplicado con el profesor antes de la fase de DPO. Los prompts de preferencia provienen del dataset HuggingFaceH4/ultrafeedback_binarized. Por su tamaño (1.235.814.400 parámetros, unos 1,24 mil millones) permite entrenamiento e inferencia en una única GPU de gama de consumo.

Resulta relevante para investigadores interesados en métodos de destilación entre arquitecturas con vocabularios y tokenizadores distintos, así como en fusionar señales de un modelo de 7B en uno de 1B. El repositorio ocupa 2,5 GB e incluye los pesos completos en bfloat16 junto con el tokenizador y el archivo training.json, que recoge los hiperparámetros y la pérdida de cada actualización. A fecha de la consulta no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Llama 3.2 (según biblioteca transformers y tags) |
| Parametros totales | 1.235.814.400 (aproximadamente 1,24 mil millones) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | no disponible (no se detalla en la model card; derivaría de la familia Llama 3.2) |
| Tipos de cuantizacion | no disponible; los pesos publicados están en bfloat16 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible explícitamente; sujeta a la licencia de vukien2301/llama-3.2-1b-deita-sft-student y del modelo Meta Llama del que deriva |
| Formato de pesos | safetensors en bfloat16, con tokenizador |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 1B, con pesos completos almacenados en bfloat16. El procedimiento de entrenamiento es una destilación de conocimiento TwinPath de Qwen2.5-7B-Instruct (profesor, revisión a09a35458c70) hacia el estudiante vukien2301/llama-3.2-1b-deita-sft-student (revisión 5900e0a4fa80). La denominación cross-tokenizer indica que profesor y estudiante no comparten tokenizador ni vocabulario, por lo que la transferencia se realiza entre espacios de tokens distintos. Esta ficha "tp_kd" actúa como control denso frente a otras variantes: el profesor interviene antes de la fase de optimización por preferencias (DPO), y los prompts de preferencia se toman de HuggingFaceH4/ultrafeedback_binarized. El archivo training.json del repositorio recoge los ajustes de entrenamiento y la pérdida de cada actualización, aunque los detalles numéricos no se reproducen en la model card.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del corpus de destilación ni si se aplicó RLHF adicional al margen de la fase de preferencias. Tampoco se describen innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas de la familia Llama 3.2, según los tag "conversational" y "text-generation"; los idiomas concretos no se enumeran.
- Razonamiento y matemáticas básicas heredadas del ajuste con datos de preferencias (UltraFeedback), sin benchmarks publicados que lo cuantifiquen.
- Generación de código de nivel básico a intermedio, inferido de la alineación conversacional, aunque no se documenta explícitamente.
- Soporte de tool calling y function calling: no documentado en la model card; Llama 3.2 lo soporta a nivel de familia, pero no se confirma su conservación tras la destilación.
- Comportamiento de agentes multi-paso: no documentado.
- Capacidades multimodales (visión, audio): no disponibles; el modelo es exclusivamente de texto.
- Modo "thinking": no documentado; no se mencionan etiquetas think en la model card.

## Casos de uso

- Investigación en destilación cross-tokenizer: sirve como referencia de control frente a otros checkpoints TwinPath del mismo autor para aislar el efecto del profesor antes de DPO.
- Evaluación de alineación por preferencias en modelos pequeños: permite medir cómo un estudiante de 1,24B alineado con UltraFeedback se compara con su base SFT en tareas de ayuda y seguimiento de instrucciones.
- Prototipado rápido en entornos con VRAM limitada: al caber en una GPU de consumo, permite experimentar con ajuste fino e instrucciones en portátiles o estaciones de trabajo con RTX.
- Chatbots ligeros embebidos: como generador de respuestas conversacionales en aplicaciones de borde o demos locales mediante transformers o llama.cpp tras conversión a GGUF.
- Generación de texto en pipelines de pruebas: por su pequeño tamaño y formato safetensors, es fácil de cargar en scripts de evaluación automatizada de alignment o de calidad de respuesta.
- Comparaciones de escalado profesor/estudiante: al derivar de un profesor de 7B, permite estudiar cuánto conocimiento de razonamiento y estilo de respuesta se conserva al comprimir a 1,24B y frente a variantes con el profesor después de DPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 2,5 GB de pesos más overhead de activaciones y KV-cache, en torno a 3-4 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,3 GB de pesos; en 4 bits, aproximadamente 0,7 GB.
- GPU recomendadas: cabe holgadamente en RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070, RTX 4090, y también en GPUs profesionales como A100 o H100 para despliegues con lotes grandes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con 6 GB o más en bfloat16 o float16, y en GPUs de 4 GB con cuantización.
- Opciones de despliegue: transformers (cargando con torch_dtype="bfloat16"), text-generation-inference (el tag endpoints_compatible está presente), llama.cpp y Ollama tras convertir los pesos a GGUF; vLLM es viable dados los safetensors, aunque no se cita explícitamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-twinpath-7b1b-merge-tp_kd | 1,24B | no disponible | no disponible (sujeta a modelo base) | HF, 0 descargas | Checkpoint experimental de destilación TwinPath |
| Llama-3.2-1B-Instruct (Meta) | 1,24B | 128.000 tokens según la familia (no verificado en la ficha) | Licencia comunitaria Llama 3.2 | Ampliamente disponible | Modelo oficial de Meta, benchmarks publicados |
| vukien2301/llama-3.2-1b-deita-sft-student | 1,24B | no disponible | no disponible | HF | Checkpoint base SFT del que deriva este modelo |
| Qwen2.5-7B-Instruct | 7,6B | 32.768 tokens según la familia (no verificado) | Apache 2.0 (según Qwen) | Muy disponible | Profesor usado en la destilación, ~6 veces mayor |

Comparar rendimiento numérico con estos modelos no es posible porque no hay benchmarks publicados en la información disponible.

## Limitaciones y advertencias

- Licencia ambigua: la model card no especifica una licencia propia y remite a la de vukien2301/llama-3.2-1b-deita-sft-student y de Meta Llama, lo que condiciona el uso comercial y requiere revisar los términos de ambos.
- Sin verificación externa: el repositorio no tiene descargas ni likes, y no hay benchmarks ni evaluaciones independientes que confirmen la calidad de la destilación.
- Riesgo de alucinación propio de modelos de 1,24B, potencialmente mayor al comprimir comportamiento de un profesor de 7B; no se documentan mitigaciones.
- Contexto y idiomas no documentados: se desconoce si la destilación preserva la ventana de la familia Llama 3.2 o las capacidades multilingües completas.
- Posible degradación de capacidades al transferir entre tokenizadores distintos; no se informa de la tasa de éxito ni de las métricas de la destilación.
- Soporte de tool calling y comportamiento de agentes no confirmado, por lo que no conviene asumirlo en producción.
- Modelo experimental de investigación: no apto para despliegues críticos sin evaluación previa propia.
- No se informa de sesgos específicos, aunque al heredar la alineación de UltraFeedback y de Qwen2.5-7B puede arrastrar los sesgos de ambos.

## Enlaces

- Hugging Face: https://huggingface.co/vukien2301/Llama-3.2-1B-twinpath-7b1b-merge-tp_kd
- Modelo base SFT del estudiante: https://huggingface.co/vukien2301/llama-3.2-1b-deita-sft-student
- Profesor Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct (revisión a09a35458c70)
- Dataset de preferencias: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
