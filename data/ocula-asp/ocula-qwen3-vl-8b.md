# Ocula-ASP/Ocula-Qwen3-VL-8B

## Resumen

Ocula-Qwen3-VL-8B es un checkpoint de adaptación (LoRA más un predictor de mirada recurrente) sobre el modelo multimodal Qwen/Qwen3-VL-8B-Instruct, desarrollado por Ocula-ASP en el marco del trabajo "Ocula: Active Sparse Perception Makes Better Visual Encoders" (arXiv:2612.02359, código en hku-sail/Ocula). El modelo aborda el coste computacional de la comprensión de vídeo: en lugar de codificar fotogramas densos y podar tokens a posteriori, asigna resolución espacial *antes* de la codificación mediante un muestreo foveado guiado por mirada (perfil de densidad de Cauchy, flujo de densidad tipo Moser preservador de bordes) con α = 0.43, 64 parches y 16 tokens visuales del LLM por par de fotogramas.

La pieza central es un predictor de mirada recurrente de 2,72 M de parámetros que opera en 0,9 ms y decide dónde mirar. La adquisición de la representación es independiente de la pregunta: un vídeo se percibe una sola vez por clip y la representación se reutiliza para consultas de opción múltiple y abiertas sin volver a ejecutar el codificador visual. Esto reduce el cómputo visual a 55,5 GFLOPs por par de fotogramas (un 75,5 % menos que la codificación densa con poda, 226,7 GFLOPs).

El resultado es un modelo de 8B de la familia Qwen3-VL, con licencia Apache 2.0, orientado a video-text-to-text y video question answering, que mantiene el backbone de lenguaje y el stem de parches congelados y solo entrena adaptadores visuales de bajo rango (rank 32, alpha 64) sobre los 27 bloques visuales y los mergers DeepStack. Es relevante ahora porque demuestra que la percepción activa y dispersa puede mejorar la eficiencia sin sacrificar precisión en tareas de percepción fina (Perception Test, TOMATO, MotionBench) frente a métodos de poda de tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL-8B-Instruct) con LoRA rank-32 en bloques visuales y predictor de mirada recurrente (GazePredictor) |
| Parámetros totales | 8B (modelo base) + 2.719.265 parámetros del predictor de mirada; LoRA visual de 67,57 MiB |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoints en PyTorch bfloat16; sin GGUF/AWQ publicados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`vision_lora.pt` y `predictor.pt`, `weights_only=True`), sobre el base en safetensors de Hugging Face |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-8B-Instruct (revisión fijada `0c351dd01ed87e9c1b53cbc748cba10e6187ff3b`, 16,34 GiB en 14 archivos) y congela el modelo de lenguaje, el stem de parches y la codificación posicional de la rejilla del ViT. Sobre esa base se entrena en dos etapas: (1) un LoRA de rango 32 con alpha 64 aplicado a los 27 bloques visuales y a los mergers DeepStack (5.188 actualizaciones), y (2) un GazePredictor recurrente de 2.719.265 parámetros con `feature_dim = 2304`, que toma características de los bloques ViT [14, 8], `pixels = 16384` y α = 0.43 (10.000 actualizaciones). El predictor decide la colocación de la mirada antes de codificar, con un perfil de densidad de Cauchy mapeado mediante un flujo de densidad tipo Moser que preserva bordes.

La innovación clave es la percepción activa y dispersa: el muestreo foveado se realiza con 64 parches y 16 tokens visuales del LLM por par de fotogramas (intervalo nominal de 0,6 s), en lugar de codificar 256 parches densos y podar después. La adquisición es independiente de la pregunta, de modo que la representación de un clip se calcula una vez y se reutiliza para múltiples consultas sin reejecutar el codificador visual ni el predictor de mirada. Los datos de entrenamiento están publicados en el dataset Ocula-ASP/Ocula-Train; no se detalla en la información disponible el número de tokens ni la composición exacta del corpus, ni si hubo RLHF o DPO adicionales sobre el base.

## Capacidades

- Comprensión de vídeo y respuesta a preguntas sobre vídeo (video question answering), tanto de opción múltiple como abiertas.
- Percepción visual fina: OCR en vídeo (MME-VideoOCR), interacción objeto-acción y movimiento (MotionBench), razonamiento temporal (TempCompass, NExT-QA).
- Representación de vídeo reutilizable e independiente de la pregunta: una sola pasada de percepción por clip sirve para múltiples consultas.
- Percepción activa y dispersa con asignación de resolución guiada por mirada antes de la codificación.
- Capacidades heredadas de Qwen3-VL-8B-Instruct: generación de texto, razonamiento multimodal y comprensión de imagen (no verificadas de forma específica en esta adaptación).
- Soporte de tool calling / function calling: no disponible en la información proporcionada para esta adaptación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Análisis de vídeo de vigilancia o monitorización: el modelo percibe cada clip una sola vez y reutiliza la representación para múltiples preguntas (¿qué ocurre?, ¿qué objeto interactúa con quién?), lo que abarata el análisis multi-consulta sobre el mismo material.
- Moderación de contenido en plataformas de vídeo: la percepción dispersa de 64 parches por par de fotogramas permite procesar grandes volúmenes con 55,5 GFLOPs por par, un 75,5 % menos de cómputo visual que la codificación densa con poda.
- Indexación y búsqueda semántica de archivos audiovisuales: la representación independiente de la pregunta se calcula una vez por clip y se reutiliza para consultas de opción múltiple y abiertas, lo que encaja en pipelines de indexación por lotes.
- Asistencia a personas con discapacidad visual: descripción de acciones y de interacción fina con objetos en tiempo real, con 17,9 ms de muestreo y codificación visual más 0,9 ms de predicción de mirada por par de fotogramas en RTX 4090.
- Control de calidad industrial y lectura de etiquetas en vídeo: el rendimiento en MME-VideoOCR (49,31) y en Perception Test (68,53) permite responder preguntas sobre texto y detalles en secuencias grabadas en fábrica o almacén.
- Investigación en percepción activa: el checkpoint sirve como referencia reproducible (SHA-256 fijados, dataset y código publicados) para comparar estrategias de asignación de resolución frente a poda de tokens posterior.
- Análisis deportivo o de movimiento: MotionBench (56,46) y TOMATO (34,57) indican capacidad para describir movimiento y cambios temporales en secuencias, útil en análisis de gestos o trayectorias.

## Benchmarks y rendimiento

Evaluación sobre 39.141 preguntas en 12.993 clips de 8 benchmarks de video QA (64 parches nominales y 16 tokens visuales por par de fotogramas, α = 0.43, intervalo de 0,6 s).

| Método | Parches | Tokens | GFLOPs | HRVideoBench | MME-VideoOCR | Perception Test | TOMATO | MotionBench | TempCompass | NExT-QA | Video-MME |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dense Uniform | 256 | 4× | 226,7 | 51,50 | 56,32 | 69,05 | 33,56 | 57,75 | 72,59 | 81,78 | 68,26 |
| Average Pooling | 256 | 1× | 226,7 | 48,50 | 46,98 | 62,89 | 30,39 | 53,12 | 71,39 | 78,58 | 62,96 |
| EVS | 256 | 1× | 226,7 | 52,50 | 53,02 | 66,54 | 30,12 | 54,42 | 69,11 | 79,34 | 66,19 |
| V-CAST | 256 | 1× | 226,7 | 53,50 | 49,73 | 66,83 | 30,73 | 54,54 | 69,81 | 79,17 | 64,33 |
| OneVision | 64 | 1× | — | 48,00 | 44,51 | 60,31 | 28,37 | 52,65 | 69,30 | 79,26 | 58,96 |
| Ocula (Ours) | 64 | 1× | 55,5 | 50,50 | 49,31 | 68,53 | 34,57 | 56,46 | 70,25 | 80,09 | 62,30 |

Colocación de mirada con presupuesto fijo de 64 parches:

| Método | Parches | HRVideoBench | MME-VideoOCR | Perception Test | TOMATO | MotionBench | TempCompass | NExT-QA | Video-MME |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Uniform | 64 | 51,00 | 45,47 | 62,22 | 30,59 | 53,02 | 69,75 | 76,93 | 62,44 |
| Center | 64 | 49,00 | 46,36 | 66,79 | 33,83 | 55,64 | 69,49 | 79,16 | 61,37 |
| Random | 64 | 48,00 | 48,28 | 66,78 | 33,69 | 55,76 | 70,76 | 79,19 | 61,96 |
| Ocula (Ours) | 64 | 50,50 | 49,31 | 68,53 | 34,57 | 56,46 | 70,25 | 80,09 | 62,30 |

Eficiencia en streaming (RTX 4090, bfloat16, batch 1): 55,5 GFLOPs por par de fotogramas, 17,9 ms de muestreo y codificación visual, 0,9 ms de predicción de mirada y 141 ms por pregunta (2,5× más rápido que los 355 ms de Dense Uniform). Memoria pico en NVIDIA L40S (bfloat16, runtime CUDA Graph `fast`): 16,58 GiB asignados y 16,86 GiB reservados.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,58 GiB de memoria GPU pico asignada en L40S con bfloat16 y runtime CUDA Graph `fast`; el base ocupa 16,34 GiB en disco.
- GPU recomendadas: NVIDIA L40S (medición oficial), RTX 4090 (medición de latencia oficial). Por tamaño, encaja en A100 40/80 GB y H100; en GPUs de consumo de 24 GB (RTX 4090) requiere gestión cuidadosa de memoria.
- ¿Cabe en GPU de consumo? Sí en RTX 4090 (24 GB) para inferencia en bfloat16 según la medición de latencia; no se documentan cuantizaciones que permitan bajar de 16 GB.
- Opciones de despliegue: pipeline propio `hku-sail/Ocula` (`OculaPipeline`), con Python ≥ 3.11, PyTorch ≥ 2.8 y `transformers == 4.57.6`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 17,9 ms de muestreo y codificación visual por par de fotogramas, 0,9 ms de predicción de mirada y 141 ms por pregunta en RTX 4090 (bfloat16, batch 1).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque visual | Perception Test | NExT-QA | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| Ocula-Qwen3-VL-8B | 8B + 2,72 M predictor | no disponible | Percepción activa dispersa, 64 parches / 16 tokens | 68,53 | 80,09 | Apache 2.0 | Hugging Face + código hku-sail/Ocula |
| Qwen3-VL-8B-Instruct (base) | 8B | no disponible | Codificación densa | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| OneVision (referencia de 64 parches) | no disponible | no disponible | 64 parches, sin mirada | 60,31 | 79,26 | no disponible | no disponible |
| EVS (poda de tokens) | sobre base denso | no disponible | Poda posterior a codificación | 66,54 | 79,34 | no disponible | no disponible |

## Limitaciones y advertencias

- Compromisos del presupuesto disperso: con 64 parches, Ocula no supera a Dense Uniform en HRVideoBench (50,50 frente a 51,50) ni en Video-MME (62,30 frente a 68,26); la ventaja se concentra en percepción fina y eficiencia, no en todos los benchmarks.
- El modelo requiere el pipeline `hku-sail/Ocula` y versiones fijadas de PyTorch y transformers; no es un checkpoint autónomo cargable con `AutoModel` estándar.
- Inferencia desactivada en el Hub (`inference: false`): no hay demo alojada y las descargas registradas son 0, por lo que la validación comunitaria es aún nula.
- Riesgo de alucinación inherente al backbone Qwen3-VL; no se documentan evaluaciones de sesgo ni de robustez adversarial para esta adaptación.
- Idiomas soportados no documentados; el rendimiento multilingüe no está verificado.
- Longitud de contexto no disponible; el intervalo nominal de 0,6 s por par de fotogramas condiciona la resolución temporal.
- Licencia Apache 2.0 permite uso comercial, pero las dependencias (Qwen3-VL, pipeline propio) deben verificarse por separado.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware con menos de 16 GB de VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ocula-ASP/Ocula-Qwen3-VL-8B
- Página del proyecto: https://ocula-asp.github.io/
- Paper (arXiv:2612.02359): https://arxiv.org/abs/2612.02359
- Código: https://github.com/hku-sail/Ocula
- Checkpoint 4B: https://huggingface.co/Ocula-ASP/Ocula-Qwen3-VL-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/Ocula-ASP/Ocula-Train
- Colección: https://huggingface.co/collections/Ocula-ASP/ocula-6b115964a830efa7fab9bd80
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
