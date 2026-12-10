# shashank-indukuri/tinyllama-bedtimestories

## Resumen

TinyLlama Bedtime Stories es un ajuste fino (fine-tuning) del modelo TinyLlama-1.1B-Chat-v1.0, desarrollado por el usuario independiente shashank-indukuri, especializado en la generación de cuentos infantiles cortos y sencillos en inglés. El modelo parte de la arquitectura Llama de 1.100 millones de parámetros y ha sido adaptado mediante LoRA sobre el conjunto de datos TinyStories, un corpus de relatos sintéticos generados por GPT-4 diseñado para estudiar hasta qué punto un modelo pequeño puede producir inglés coherente.

La relevancia del modelo es acotada pero clara: demuestra que un transformer de 1,1B parámetros puede ejecutarse en la CPU de un portátil (formato GGUF, float16) y generar cuentos de aproximadamente 143 palabras con una velocidad de unos 39 tokens por segundo en 16 hilos de CPU ARM. Está pensado como componente de una aplicación real, Starlight Tales, una app React Native de cuentos para dormir que lee las historias en voz alta mediante síntesis de voz.

No se trata de un modelo de propósito general: el autor lo describe explícitamente como un generador de cuentos cortos y no como un chatbot. Su contexto es de 2.048 tokens y su licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (22 capas) |
| Parametros totales | 1.100.048.384 (1,1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | float16 (f16); no se publican versiones Q4/Q8 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (f16); el modelo base subyacente es safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Llama de TinyLlama: 22 capas, 1,1B parámetros y una ventana de contexto de 2.048 tokens. El ajuste se realizó con LoRA utilizando la librería `mlx-lm` sobre hardware Apple Silicon (un Mac), partiendo de TinyLlama-1.1B-Chat-v1.0. Posteriormente, los pesos LoRA se fusionaron en los pesos base y se exportaron a GGUF en precisión float16 mediante `convert_hf_to_gguf.py` de llama.cpp.

El conjunto de datos empleado es TinyStories V2 (historias generadas por GPT-4), un corpus concebido por Ronen Eldan y Yuanzhi Li para investigar la coherencia lingüística en modelos pequeños. El autor no registró el número de filas utilizadas, el rango y alpha de LoRA, el número de pasos o épocas, la tasa de aprendizaje ni el tiempo de entrenamiento; todos estos hiperparámetros figuran como "not recorded" en la model card. No se documenta el uso de RLHF ni DPO. La plantilla de chat es la de TinyLlama, con los tokens especiales `<|user|>` y `<|assistant|>`.

## Capacidades

- Generación de cuentos infantiles cortos y sencillos en inglés, con vocabulario simple (media de 4,0 letras por palabra).
- Cierre de historias con frase completa (20 de 20 comprobaciones en la evaluación cualitativa del autor).
- Mantenimiento del tema solicitado en la mayoría de los casos (19 de 20 en la prueba del autor).
- Generación de texto conversacional básico heredado del modelo base Chat.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.
- Multilingüismo limitado al inglés.

## Casos de uso

- Aplicaciones de cuentos para dormir: el modelo genera historias de unas 143 palabras que una app móvil puede leer en voz alta con síntesis de voz, como en el caso real de Starlight Tales. Su tamaño permite embeberlo o servirlo desde un portátil.
- Prototipado rápido de productos infantiles: al ejecutarse en CPU con llama.cpp u Ollama, permite iterar sobre la experiencia de usuario sin depender de GPUs ni de APIs externas.
- Generación de contenido educativo sencillo: relatos cortos con vocabulario controlado para actividades de lectura temprana en inglés.
- Demostraciones de ajuste fino con LoRA: sirve como ejemplo reproducible de un pipeline completo (LoRA con MLX, fusión de pesos y exportación a GGUF) para quien quiera replicar el flujo en local.
- Pruebas de inferencia en hardware modesto: útil para medir latencia y throughput en CPU (unos 39 tokens/s en 16 hilos ARM) antes de escalar a modelos mayores.
- Generación de texto creativo de baja exigencia: borradores de microrelatos o fábulas que un humano revisa y pule después.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks formales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor incluye únicamente una comprobación cualitativa sobre 20 prompts de cuentos con temperatura 0,7 y máximo de 320 tokens, ejecutada en llama.cpp sobre CPU:

| Comprobacion | Resultado |
|---|---|
| Mantiene el tema solicitado (verificación por palabra clave, revisión manual) | 19 / 20 |
| Repite una frase | 0 / 20 |
| Termina con una frase completa | 20 / 20 |
| Longitud media | 143 palabras |
| Longitud media de palabra | 4,0 letras |
| Velocidad (16 hilos CPU ARM, f16) | ~39 tokens/s |

El autor advierte que se trata de una comprobación de cordura, no de un benchmark. El único fallo detectado fue un cuento sobre un muñeco de nieve que "conoce al sol" en el que el muñeco nunca llega a conocerlo.

## Requisitos de hardware

- VRAM estimada: al ser un modelo de 1,1B parámetros en float16, los pesos ocupan aproximadamente 2,2 GB; en CPU no requiere VRAM dedicada.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU. Cualquier GPU consumer con más de 3 GB de memoria podría alojarlo, aunque no se documentan pruebas.
- Cabe en GPU consumer: sí, por tamaño, aunque el autor lo distribuye y evalúa para ejecución en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`) y Ollama (mediante `Modelfile`); también es compatible con endpoints de Hugging Face según las etiquetas del repositorio.
- Latencia y throughput: aproximadamente 39 tokens/s con 16 hilos de CPU ARM en float16, según la medición del autor.
- Tamaño del repositorio: 4,4 GB (incluye dos archivos GGUF f16 de 2,2 GB cada uno).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyLlama Bedtime Stories | 1,1B | 2.048 | Cuentos infantiles (fine-tuning LoRA) | Apache-2.0 | GGUF en Hugging Face |
| TinyLlama-1.1B-Chat-v1.0 | 1,1B | 2.048 | Chat general | Apache-2.0 | safetensors y GGUF en Hugging Face |
| Modelos entrenados desde cero con TinyStories | variable (muy pequeño) | no disponible | Investigación sobre coherencia en modelos pequeños | según implementación | repositorios de investigación |

La comparación directa con otros modelos afinados para cuentos infantiles no está disponible en la información proporcionada. Frente a su modelo base, la diferencia principal es la especialización en relatos cortos y el formato GGUF listo para CPU.

## Limitaciones y advertencias

- No es un modelo de chat general: el autor lo restringe explícitamente a la generación de cuentos cortos y sencillos.
- Los modelos pequeños pueden repetirse o perder el hilo en salidas largas; se recomienda mantener las respuestas por debajo de unos 300 tokens.
- No ha sido auditado en materia de seguridad: un adulto debe leer los cuentos antes de compartirlos con niños. En la propia evaluación apareció un gato saltando por una ventana, un contenido potencialmente inadecuado.
- Riesgo de alucinación y de desviarse del tema solicitado, como demuestra el caso del muñeco de nieve que nunca conoce al sol.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Solo se distribuye en float16; no hay versiones cuantizadas Q4/Q8, lo que limita el ahorro de memoria y velocidad en hardware muy restringido.
- La licencia Apache-2.0 permite uso comercial, pero el dataset TinyStories tiene licencia CDLA-Sharing-1.0, lo que conviene revisar si se redistribuye el modelo o se derivan obras.
- No hay benchmarks formales ni datos de entrenamiento registrados (filas, hiperparámetros, tiempo), lo que dificulta la reproducibilidad.
- El modelo tiene muy poca tracción (8 descargas, 0 likes en el momento de la consulta), por lo que no cuenta con validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shashank-indukuri/tinyllama-bedtimestories
- Modelo base TinyLlama-1.1B-Chat-v1.0: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories: https://arxiv.org/abs/2305.07759
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
