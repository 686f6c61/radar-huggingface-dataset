# zarytskyi/gemma-3-4b-it-uk-math-lora

## Resumen

El modelo `zarytskyi/gemma-3-4b-it-uk-math-lora` es un adaptador LoRA desarrollado por el usuario zarytskyi sobre el modelo base `google/gemma-3-4b-it`. Su propósito es resolver problemas de matemáticas de quinto de primaria en ucraniano, incluyendo aritmética con números naturales, decimales y fracciones, divisibilidad, MCD/MCM, redondeo, ecuaciones, unidades, geometría, porcentajes, medias y problemas de una o dos etapas. Fue creado para la tarea 4 del curso UCU AI 2026 y su correspondiente competición de Kaggle.

El adaptador se entrenó mediante supervisión fina (SFT) con destilación de un modelo profesor, Qwen3-8B, que generó soluciones verificadas. El adaptador responde a dos tipos de prompt: uno de cadena de pensamiento (CoT) que produce una solución paso a paso terminada en `Відповідь: <número>`, y otro que genera un programa Python que imprime la respuesta para su ejecución como herramienta. El adaptador ocupa 119 MB en formato PEFT y añade 29,8 millones de parámetros entrenables (0,8 % del modelo base).

La relevancia de este adaptador reside en su especialización extrema: alcanza un 99,8 % de precisión en el conjunto de validación de la competición con solo 4B parámetros en el modelo base, superando ampliamente el rendimiento del modelo base sin ajuste (85,1 %). Es un ejemplo de cómo un adaptador pequeño y bien entrenado puede resolver una tarea concreta con alta fiabilidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Gemma-3-4B-it) |
| Parámetros totales | 4B (modelo base) + 29,8M (adaptador LoRA) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (secuencias de entrenamiento limitadas a 1.024 tokens) |
| Tipos de cuantización | no disponible (adaptador en fp32; modelo base en bf16/fp16) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (PEFT), fp32, 119 MB |

## Arquitectura y entrenamiento

El adaptador LoRA se aplica sobre las capas de atención (q/k/v/o) y las capas feed-forward (gate/up/down) de las 34 capas del modelo base Gemma-3-4B-it. Se configuró con r=16, α=32, dropout de 0,05, lo que resulta en 29,8 millones de parámetros entrenables (0,8 % del total del modelo). Los pesos del modelo base permanecen congelados. El entrenamiento se realizó con supervisión fina, calculando la pérdida únicamente sobre los tokens de la solución (el prompt se enmascara), con secuencias limitadas a 1.024 tokens.

Los datos de entrenamiento consistieron en 9.556 ejemplos: 3.183 soluciones CoT y 1.374 programas Python generados por Qwen3-8B para los 1.069 problemas del conjunto de entrenamiento, más 158 soluciones de relleno para problemas sin solución verificada (generadas en modo thinking), y 6.215 problemas sintéticos generados por Qwen3-8B y filtrados por consenso (al menos 5 de 6 soluciones independientes coincidentes). Todas las soluciones se verificaron contra la respuesta de referencia. El entrenamiento se ejecutó durante 2 épocas (2.389 pasos) con AdamW, learning rate de 2·10⁻⁴ con calentamiento de 20 pasos y decaimiento coseno, en una sola GPU NVIDIA T4 durante 2,4 horas, en fp16 con GradScaler y un reescalado exacto del checkpoint para evitar el desbordamiento de fp16 característico de Gemma-3.

## Capacidades

- Resolución de problemas matemáticos de quinto de primaria en ucraniano: aritmética con naturales, decimales y fracciones, divisibilidad, MCD/MCM, redondeo, ecuaciones, unidades, geometría, porcentajes, medias y problemas de una o dos etapas.
- Generación de soluciones paso a paso (CoT) con formato específico terminado en `Відповідь: <número>`.
- Generación de programas Python que imprimen la respuesta, para su ejecución como herramienta (tool use).
- Capacidad de razonamiento multi-paso dentro del dominio matemático especializado.
- Soporte de conversación multi-turno heredado del modelo base (chat template de Gemma-3).
- Capacidades multilingües limitadas al ucraniano para la tarea especializada (el modelo base soporta más idiomas, pero el adaptador está entrenado solo en ucraniano).

## Casos de uso

- Corrección automática de deberes de matemáticas de quinto de primaria: el adaptador puede evaluar problemas y proporcionar soluciones paso a paso en ucraniano, con una precisión del 99,8 % en el conjunto de validación, lo que lo hace adecuado para entornos educativos.
- Generación de explicaciones didácticas: el modo CoT produce soluciones en estilo escolar que pueden usarse como material de apoyo para estudiantes, con la ventaja de que el formato es consistente y verificable.
- Evaluación automática mediante ejecución de código: el modo Python genera programas que calculan la respuesta, lo que permite integrar el adaptador en un pipeline de verificación automática con un sandbox de ejecución.
- Tutoría interactiva en ucraniano: el adaptador puede gestionar conversaciones multi-turno gracias al chat template de Gemma-3, respondiendo a preguntas de seguimiento sobre los pasos de la solución.
- Generación de conjuntos de datos sintéticos verificados: el adaptador puede usarse para generar soluciones CoT y programas Python para nuevos problemas, que luego se verifican por consenso, replicando el proceso de destilación utilizado en su entrenamiento.
- Investigación en destilación de modelos: el adaptador sirve como caso de estudio de cómo un modelo profesor (Qwen3-8B) puede transferir conocimiento a un adaptador pequeño sobre un modelo base de 4B, con verificación estricta de las soluciones.
- Despliegue en entornos con recursos limitados: al ser un adaptador LoRA de 119 MB sobre un modelo de 4B, puede servirse en una GPU consumer con cuantización del modelo base, lo que facilita su uso en aulas o entornos educativos con hardware modesto.

## Benchmarks y rendimiento

| Modelo e inferencia | Precisión |
|---|---|
| Gemma-3-4B-it base, CoT zero-shot | 85,1 % |
| Gemma-3-4B-it base, mejor prompting (voto de 8 programas ejecutados + 8 muestras CoT) | 91,9 % |
| Este adaptador, CoT greedy | 99,8 % (456/457) |
| Este adaptador, Python greedy (ejecutado) | 99,6 % |
| Este adaptador, voto de 8 programas ejecutados (peso 2) + 8 muestras CoT (peso 1), T=0,7 | 100 % |

El conjunto de validación es una partición fija del 30 % del `train.csv` de la competición, estratificada por habilidad, con semilla 42 y 457 problemas. Ninguno de ellos se usó para entrenar el adaptador. Una predicción se considera correcta solo si coincide exactamente con la respuesta de referencia en el formato canónico de la competición. En el leaderboard público de Kaggle, el voto alcanzó 1.000.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Gemma-3-4B-it en bf16 requiere aproximadamente 8 GB de VRAM; en cuantización de 4 bits, alrededor de 3-4 GB. El adaptador LoRA añade 119 MB.
- GPU recomendadas: NVIDIA T4 (usada en entrenamiento), RTX 3090, RTX 4090, A100, H100. El adaptador se entrenó en una sola T4, lo que indica que la inferencia es viable en GPUs consumer.
- Cabe en GPU consumer: sí, en RTX 3060 (12 GB) o superiores con cuantización; en RTX 4090 sin problemas en bf16.
- Opciones de despliegue: vLLM (con `enable_lora=True` y `max_lora_rank=16`), Transformers + PEFT, llama.cpp (si se convierte el modelo base a GGUF y se aplica el adaptador), Ollama (mediante conversión).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma-3-4B-it + LoRA) | 4B + 29,8M | no disponible | 99,8 % (CoT greedy) | gemma | Hugging Face |
| Gemma-3-4B-it base | 4B | no disponible | 85,1 % (CoT zero-shot) | gemma | Hugging Face |
| Qwen3-8B (profesor) | 8B | no disponible | no disponible en la tarea | no disponible | Hugging Face |

No se dispone de datos de otros adaptadores especializados en matemáticas de quinto de primaria en ucraniano para una comparación directa.

## Limitaciones y advertencias

- El adaptador está especializado en las 29 plantillas de problemas de la competición, por lo que se espera una precisión menor en otros estilos de problemas.
- Las explicaciones siguen el estilo del profesor (Qwen3-8B) y pueden contener ocasionalmente una redacción no estándar.
- El prompt de Python produce código que debe ejecutarse en un sandbox; nunca debe ejecutarse directamente en producción sin aislamiento.
- El adaptador está entrenado únicamente en ucraniano; no se garantiza un rendimiento adecuado en otros idiomas.
- La licencia `gemma` impone restricciones de uso comercial que deben revisarse antes de un despliegue en producción.
- Riesgo de alucinación en problemas fuera del dominio o con formatos no vistos durante el entrenamiento.
- El adaptador se entrenó con secuencias de hasta 1.024 tokens; problemas con soluciones más largas pueden truncarse.
- No se han publicado datos sobre sesgos específicos del adaptador; se heredan los del modelo base Gemma-3-4B-it.

## Enlaces

- Hugging Face: https://huggingface.co/zarytskyi/gemma-3-4b-it-uk-math-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Competición de Kaggle: https://www.kaggle.com/competitions/ukrainian-school-math-slm-hw4-ucu-ai-2026
- Código: https://github.com/ivan-in-a-nutshell/AI_HW_4
- Informe: https://ivan-in-a-nutshell.github.io/AI_HW_4/
