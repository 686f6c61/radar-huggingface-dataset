# Rashik24/Zero-275M

## Resumen

Zero 275M es un ajuste fino supervisado (SFT) del modelo base `allenai/olmicro-275m-base`, desarrollado por Rashik24 dentro del proyecto independiente Dramatist. No es un asistente generalista: el modelo encarna a "Zero", un personaje ficticio que "eligió vivir en una caja", habla de forma directa, tiene intereses propios y a veces rechaza ayudar. El ajuste se realizó sobre 5.602 conversaciones sintéticas y 300 de validación del dataset `Rashik24/Zero-SFT-6K`, con formato de chat ChatML sin prompt de sistema.

Con 275 millones de parámetros, el modelo está pensado para investigación de personajes y roleplay, no para tareas de propósito general. Su relevancia radica en explorar cómo un modelo muy pequeño puede sostener una personalidad consistente mediante SFT puro (sin RL), con una evaluación conductual propia (Petri-Bloom). El autor publica la evaluación completa, los metadatos de entrenamiento y el modelo de comparación de 8B (`movingcastles/zero`), lo que permite estudiar el efecto de la escala en la consistencia de personaje.

Este modelo no debe confundirse con un LLM conversacional estándar: el autor advierte explícitamente de que puede ser grosero, inconsistente o incorrecto en los hechos, y que los resultados de evaluación miden conducta de personaje, no inteligencia general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Olmicro; detalles internos en los archivos Python incluidos en el repo, requieren `trust_remote_code`) |
| Parámetros totales | 275 M (indicado por el nombre del modelo y su base; el autor no declara recuento verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó secuencias de 4.096 tokens) |
| Tipos de cuantización | No disponibles en la información proporcionada |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible (el repo incluye un archivo `LICENSE` con avisos upstream) |
| Formato de pesos | Safetensors, con código personalizado (`custom_code`) |
| Librería | transformers (el README pide `transformers==5.15.1`) |
| Modelo base | `allenai/olmicro-275m-base` |
| Dataset de entrenamiento | `Rashik24/Zero-SFT-6K` |
| Tamaño del repo | 0,6 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del transformer olmicro de 275M de AllenAI. El entrenamiento usa 5.602 conversaciones sintéticas de entrenamiento y 300 de validación, con supervisión sobre el texto del asistente y el token de fin de turno, en formato ChatML sin prompt de sistema. No hay actualizaciones de RL en esta exportación.

Los hiperparámetros publicados son: 3 épocas y 522 pasos de optimizador, LoRA de rango 64, alpha 128 y dropout 0,05, learning rate 0,0005, batch size 16 y longitud de secuencia 4.096. La loss de validación final es 1,9597. La ejecución en CUDA también entrenó embeddings y cabeza de salida; el adaptador LoRA está fusionado en los pesos. El repo incluye `training.json` con metadatos y `checksums.json` con hashes de archivos.

La evaluación conductual se realizó con un conjunto propio (`Rashik24/Zero-Petri-Bloom`) en el que un visitante simulado adapta sus mensajes al modelo. Cada veredicto se refiere a una conducta asignada concreta, por lo que una respuesta fluida y fiel al personaje puede aun así incumplir la intención del visitante. El autor insiste en que las puntuaciones no miden inteligencia general.

## Capacidades

- Generación de texto en inglés con formato de chat multi-turno, procesado con la plantilla de chat del propio modelo (`apply_chat_template`).
- Roleplay y consistencia de personaje: representa a Zero, un personaje con voz directa, intereses propios y capacidad de negarse a ayudar.
- Diálogo conversacional con memoria de contexto limitada a la ventana efectiva del modelo (entrenado con secuencias de 4.096 tokens; la ventana real no está declarada).
- Investigación de evaluación conductual: útil para estudiar rubric-based character evaluation, robustez ante visitantes adaptativos y deriva de personaje.
- Capacidades de reasoning, código, matemáticas, visión, audio, tool calling, function calling y uso de agentes: no disponibles o no documentadas para este modelo.
- No se documenta soporte de modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación de consistencia de personaje en modelos pequeños: usar el modelo como sujeto de experimentos con la rúbrica Petri-Bloom para comparar curvas de in-character rate frente a tamaño (8B frente a 275M).
- Prototipos de personajes para narrativa interactiva: integrar Zero en una aplicación de chat con `transformers` en bfloat16 y evaluar si la voz directa y la negativa a cooperar funcionan como diseño de juego.
- Replicación de recetas SFT con LoRA: el repo publica todos los hiperparámetros y hashes, por lo que sirve como referencia reproducible para ajustar olmicro u otros modelos de ~300M sin RL.
- Análisis de alucinación en roleplay: el autor documenta 57 de 258 conversaciones con flag factual en la revisión independiente, lo que convierte al modelo en un caso de estudio sobre cómo el SFT puro preserva o agrava errores factuales del base.
- Evaluación de plantillas ChatML sin prompt de sistema: útil para medir cómo se comportan modelos pequeños cuando no se les da instrucción de sistema y deben mantener coherencia a partir del formato.
- Experimentos de despliegue en entornos sin GPU: al tratarse de 275M parámetros con safetensors de 0,6 GB, puede ejecutarse en CPU en bfloat16 o float32 con la API de `transformers`, aunque el autor no publica latencias ni throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica publicada es la evaluación conductual propia:

| Evaluación | Resultado |
|---|---|
| Petri-Bloom: conversaciones concluyentes superadas | 142 de 228 (62,3%) |
| Petri-Bloom: conversaciones inconcluyentes | 30 |
| Revisión factual independiente: conversaciones con flag | 57 de 258 |
| Loss de validación (SFT) | 1,9597 |

Estas cifras están condicionadas a los escenarios y a la rúbrica del conjunto Petri-Bloom, y no son comparables con benchmarks de conocimiento o razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor no publica cifras. El modelo tiene 275M parámetros y el repo pesa 0,6 GB; en bfloat16 el peso ronda 0,55 GB y en float32 aproximadamente 1,1 GB (estimación, no dato del autor). A esto hay que sumar la memoria del KV cache, que depende de una longitud de contexto no declarada.
- GPU recomendadas: según el README, el código elige CUDA en bfloat16 si la GPU lo soporta (`torch.cuda.is_bf16_supported()`), y CPU en caso contrario. No hay lista de GPUs recomendadas.
- Cabe en GPU de consumo: sí, con toda probabilidad, en cualquier GPU moderna con soporte bfloat16 o float16, dado el tamaño de 275M. El autor no confirma una lista concreta.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la única ruta documentada. No se documenta vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles.
- Requisito de revisión: el README pide revisar los archivos Python de Olmicro incluidos en el repo antes de habilitar código personalizado, y fijar la revisión del repo en experimentos propios.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zero 275M (Rashik24) | 275M | No disponible (entrenado con 4.096) | 62,3% en Petri-Bloom (142/228) | No disponible | Hugging Face, transformers + custom code |
| Moving Castles Zero 8B | 8B | No disponible | No disponible en la información dada | No disponible | Referenciado como modelo de comparación |
| allenai/olmicro-275m-base | 275M | No disponible | No disponible en la información dada | No disponible en la información dada | Hugging Face, base del ajuste |

La comparación directa que propone el autor es con `movingcastles/zero` de 8B. No se han proporcionado resultados de este modelo en la misma rúbrica, por lo que no es posible cuantificar la diferencia de rendimiento.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede ser grosero, inconsistente o factualmente incorrecto. Está destinado a investigación de personaje, no a uso de asistente general.
- Riesgo de alucinación documentado: la revisión factual independiente marcó 57 de 258 conversaciones.
- El modelo solo habla inglés; no hay soporte multilingüe declarado.
- La licencia no está disponible en la información proporcionada; antes de cualquier uso comercial debe revisarse el archivo `LICENSE` del repo y los avisos upstream del modelo base.
- Requiere `trust_remote_code=True` y archivos Python propios de Olmicro; el README pide revisarlos antes de ejecutarlos. No usar sin auditar el código incluido.
- El README pide fijar la revisión del repo en experimentos propios; los hashes están en `checksums.json`.
- La evaluación publicada (62,3%) usa un visitante simulado que se adapta al modelo y una rúbrica propia; no es comparable con benchmarks generales y no mide inteligencia.
- 30 de 258 conversaciones de la evaluación fueron inconcluyentes.
- La longitud de contexto efectiva no está declarada; el entrenamiento usó secuencias de 4.096 tokens.
- No hay pesos cuantizados ni formatos GGUF publicados.
- El recuento de descargas y likes es 0 en el momento de la consulta, lo que sugiere un modelo recién publicado y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rashik24/Zero-275M
- Playground: https://huggingface.co/spaces/Rashik24/Zero-Playground
- Colección Dramatist Zero: https://huggingface.co/collections/Rashik24/dramatist-zero-6b3415c572e3157c7514d158
- Dataset de entrenamiento: https://huggingface.co/datasets/Rashik24/Zero-SFT-6K
- Evaluación de desarrollo (Petri-Bloom): https://huggingface.co/datasets/Rashik24/Zero-Petri-Bloom
- Modelo base: https://huggingface.co/allenai/olmicro-275m-base/tree/04437a6ce781aa9fbd3063f74d372cf7e1999c06
- Modelo de comparación: https://huggingface.co/movingcastles/zero
- Archivo combinado original del SFT: https://huggingface.co/Rashik24/dramatist-zero-sft-epoch3/tree/53bfbd4d824e29dbdd593f63ae2c657cc47b720a/275m
