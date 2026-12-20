# willtheorangeguy/WatchLM-Pro-Small-2

## Resumen

WatchLM Pro Small 2 es un modelo de generación de texto experimental en inglés, desarrollado por el usuario willtheorangeguy, diseñado para ejecutarse de forma completamente offline en un reloj Garmin. Se trata de una red neuronal recurrente muy compacta: una única GRU con 48 unidades ocultas que comparte la matriz de embeddings con la de salida, con un total de 26.400 parámetros y un vocabulario de 256 entradas. No requiere el auto-loader de Transformers y se distribuye en formato safetensors junto con artefactos cuantizados INT8 e INT4.

Su relevancia radica en su carácter extremo de eficiencia: con 26.400 parámetros y un formato binario pensado para recursos de Connect IQ, demuestra que es posible integrar generación de texto en un dispositivo wearable sin conexión. Está entrenado desde cero sobre datos sintéticos, libros de Project Gutenberg y TinyStories, por lo que su ámbito de uso es acotado (completado de frases cortas y mensajes) y no compite con modelos de lenguaje de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (recurrente) con embedding compartido con la matriz de salida |
| Parametros totales | 26.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrenamiento de 64 tokens) |
| Tipos de cuantizacion | FP32, INT8 (watch.int8), INT4 empaquetado (qat-int4) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, qat-int4/packed.safetensors, qat-int4/checkpoint.safetensors) y binario watch.int8 |

## Arquitectura y entrenamiento

El modelo es una única GRU con 48 unidades ocultas y dimensión de embedding 48, que comparte la matriz de embeddings y la de salida (tied embeddings). El vocabulario tiene 256 entradas: los IDs 0, 1 y 2 corresponden a padding, inicio y fin, y el resto a piezas de texto ASCII imprimible que se tokenizan por coincidencia del fragmento más largo en cada posición. El checkpoint FP32 contiene `embed.weight` [256, 48] y las matrices de entrada y recurrente de la GRU, cada una [144, 48] en orden de puertas de PyTorch.

Se entrenó desde cero durante 16.000 pasos de AdamW con 32 ventanas de 64 objetivos de siguiente token por paso sobre una RTX 3090 Ti. Los datos mezclan mensajes sintéticos, diálogos, notas y frases de ejercicio con los libros 20203 y 1342 de Project Gutenberg y los primeros 2 MiB del split de entrenamiento de TinyStories truncados en un límite de historia. No se usaron registros personales de actividad. Además, existe una variante experimental con QAT INT4: tras 600 actualizaciones adicionales de AdamW con pesos simulados de 4 bits, la entropía cruzada de validación bajó de 1,7024 a 1,5220 nats por token frente a la cuantización directa a INT4, medido en 20 lotes de validación de 28 ventanas con 48 objetivos por ventana.

## Capacidades

- Generación y completado de texto corto en inglés (mensajes, diálogos, notas, frases de ejercicio).
- Generación autoregresiva token a token con decodificación greedy.
- Inferencia offline sin Transformers auto-loader, mediante código PyTorch mínimo o el binario watch.int8 para Connect IQ.
- Cuantización INT8 e INT4 empaquetado para despliegue en recursos limitados.
- Tokenización por coincidencia del fragmento más largo sobre un vocabulario de 256 piezas ASCII.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Autocompletado de mensajes cortos en un reloj Garmin: el modelo puede sugerir continuaciones de frases como "I'll be home" en modo offline, aprovechando el binario watch.int8 integrado en recursos de Connect IQ.
- Notas rápidas en wearables: genera continuaciones breves de notas y recordatorios en inglés sin conexión a red, con un coste de cómputo mínimo (26.400 parámetros).
- Frases de ejercicio y rutinas: entrenado con frases de ejercicio, puede completar instrucciones cortas de actividad física dentro de una app de reloj.
- Prototipado educativo de modelos recurrentes: sirve como ejemplo reproducible de entrenamiento desde cero de una GRU con embeddings compartidos y cuantización INT8/INT4.
- Demostración de QAT INT4 en dispositivos embebidos: los artefactos qat-int4 permiten experimentar con pesos de 4 bits empaquetados y escalas FP32 por fila en un caso de tamaño reducido.
- Generación de diálogo sintético de baja latencia: útil para pruebas de pipelines de texto en entornos sin GPU ni acceso a modelos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta métricas de bits por carácter ASCII con coste de token de fin en `metrics.json` (INT8 e INT4, hasta 100 filas retenidas por grupo: mensajes, diálogo, libro 20203, libro 1342, TinyStories, notas y frases de ejercicio), pero no se incluyen los valores numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para el checkpoint FP32 (26.400 parámetros); el binario INT8 ocupa unos pocos kilobytes.
- GPU recomendadas: entrenamiento realizado en una RTX 3090 Ti; la inferencia puede ejecutarse en CPU sin problema.
- Cabe en cualquier GPU consumer e incluso en microcontroladores de reloj (Connect IQ).
- Opciones de despliegue: PyTorch con safetensors y huggingface_hub; binario watch.int8 para Connect IQ; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a esta arquitectura).
- Latencia y throughput: no disponibles; el tamaño del modelo sugiere latencias muy bajas, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (GRU ultrapequeña para wearables con vocabulario de 256 piezas).

## Limitaciones y advertencias

- El modelo puede repetir frases, inventar detalles y generar números plausibles pero incorrectos.
- Nunca debe usarse para activar comandos ni para reportar estadísticas reales de actividad.
- Vocabulario limitado a 256 piezas ASCII imprimibles y solo inglés; no soporta otros idiomas ni caracteres fuera de ASCII.
- Las plantillas de entrenamiento se solapan entre splits, lo que puede inflar las métricas de evaluación.
- La licencia no está disponible, por lo que el uso comercial queda sin definir.
- Los artefactos QAT INT4 solo se han probado en escritorio; WatchLM Pro v0.2.0 usa INT8.
- El binario watch.int8 por sí solo no es una app instalable para el reloj.
- El contexto efectivo está acotado por la ventana de entrenamiento de 64 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/willtheorangeguy/WatchLM-Pro-Small-2
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Project Gutenberg ebook 20203: https://www.gutenberg.org/ebooks/20203
- Project Gutenberg ebook 1342: https://www.gutenberg.org/ebooks/1342
