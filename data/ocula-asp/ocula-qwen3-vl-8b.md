# Ocula-ASP/Ocula-Qwen3-VL-8B

## Resumen

Ocula-Qwen3-VL-8B es un adaptador multimodal desarrollado por Ocula-ASP que introduce un mecanismo de percepción visual activa y dispersa sobre el modelo base Qwen3-VL-8B-Instruct. En lugar de codificar densamente todos los fotogramas de un vídeo y podar tokens a posteriori, el modelo utiliza un predictor de mirada recurrente que asigna resolución espacial antes de la codificación visual, guiado por un perfil de densidad de Cauchy. El resultado es una representación de vídeo adquirida una sola vez por clip y reutilizable para múltiples consultas, sin reejecutar el codificador visual.

El sistema se compone de dos artefactos: un LoRA de rango 32 sobre los 27 bloques visuales y los mergers DeepStack del ViT, y un predictor de mirada de 2,72 millones de parámetros que opera en 0,9 ms. El presupuesto de cómputo visual se reduce a 55,5 GFLOPs por par de fotogramas, un 75,5 % menos que la codificación densa con poda de tokens (226,7 GFLOPs), manteniendo 64 parches y 16 tokens visuales para el LLM por par de fotogramas.

La relevancia del modelo reside en su eficiencia en streaming: con un intervalo nominal de 0,6 s entre pares de fotogramas, responde cada pregunta en 141 ms sobre una RTX 4090, frente a los 355 ms del enfoque denso uniforme. Está pensado para comprensión de vídeo en tiempo real y respuesta a preguntas sobre vídeo con presupuestos de cómputo ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL-8B-Instruct) con LoRA visual y predictor de mirada recurrente |
| Parametros totales | 8B (modelo base) + 2.719.265 (predictor) + LoRA de 67,57 MiB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch checkpoint dictionary (`vision_lora.pt`, `predictor.pt`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct con revisión fijada (`0c351dd01ed87e9c1b53cbc748cba10e6187ff3b`), manteniendo congelados el modelo de lenguaje, el patch stem y la codificación posicional de la rejilla del ViT. Sobre esa base se añaden dos componentes entrenados: un LoRA de rango 32 con `lora_alpha = 64` aplicado a los 27 bloques visuales y a los mergers DeepStack (5.188 actualizaciones), y un `GazePredictor` de 2.719.265 parámetros con `feature_dim = 2304`, bloques ViT `[14, 8]`, `pixels = 16384` y `alpha = 0.43` (10.000 actualizaciones).

La innovación central es la percepción activa y dispersa: un perfil de densidad de Cauchy mapeado mediante un flujo de densidad de tipo Moser con preservación de bordes asigna resolución espacial antes de la codificación. El muestreo foveado guiado por mirada emplea 64 parches y 16 tokens visuales del LLM por par de fotogramas. La adquisición es independiente de la pregunta: la representación se obtiene una vez por clip y se reutiliza para consultas de opción múltiple y abiertas sin volver a ejecutar el codificador visual ni el predictor de mirada.

## Capacidades

- Comprensión de vídeo y respuesta a preguntas sobre vídeo (video question answering), tanto de opción múltiple como abiertas.
- Percepción visual activa y dispersa con asignación de resolución guiada por mirada.
- Reutilización de la representación de vídeo entre múltiples consultas sobre el mismo clip.
- Procesamiento multimodal de vídeo y texto con tokens visuales reducidos (16 por par de fotogramas).
- Capacidad de razonamiento visual sobre acciones, interacción de objetos y texto en escena (evaluado en MME-VideoOCR).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Vigilancia y análisis de vídeo en tiempo real: el modelo procesa pares de fotogramas cada 0,6 s con 17,9 ms de muestreo y codificación visual más 0,9 ms de predicción de mirada, lo que permite responder consultas en streaming sobre una RTX 4090 con 141 ms por pregunta.
- Respuesta a preguntas sobre vídeo en plataformas de contenido: al adquirir la representación una sola vez por clip, se pueden lanzar múltiples preguntas (opción múltiple y abiertas) sin recalcular el codificador visual, reduciendo coste en escenarios de indexación y búsqueda.
- Análisis de documentos y escenas con texto (OCR de vídeo): evaluado en MME-VideoOCR, adecuado para extraer etiquetas, rótulos y texto en escena en grabaciones, con la salvedad de que escenas con texto denso disperso pueden requerir presupuestos espaciales mayores.
- Asistentes de accesibilidad para descripción de vídeo: el pipeline `observe`/`ask` permite describir la acción principal e interacciones finas de objetos en un clip, útil para generar descripciones automáticas bajo demanda.
- Monitorización de procesos industriales o deportivos: la percepción guiada por mirada concentra resolución en regiones relevantes, adecuada para seguimiento de movimiento y análisis de interacción objeto-persona en secuencias.
- Investigación en eficiencia multimodal: sirve como referencia reproducible para estudiar asignación de cómputo visual antes de la codificación frente a poda posterior de tokens, con checkpoints y dataset de entrenamiento publicados.
- Despliegue en entornos con VRAM limitada: con 16,58 GiB de memoria GPU pico en L40S en bfloat16, puede ejecutarse en GPUs de 24 GB o superiores para cargas de vídeo moderadas.

## Benchmarks y rendimiento

Evaluado sobre 39.141 preguntas en 12.993 clips de 8 benchmarks de video QA (64 parches y 16 tokens visuales por par de fotogramas, `alpha = 0.43`, intervalo nominal de 0,6 s).

| Metodo | Parches | Tokens | GFLOPs | HRVideoBench | MME-VideoOCR | Perception Test | TOMATO | MotionBench | TempCompass | NExT-QA | Video-MME |
| --- | ---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Dense Uniform | 256 | 4x | 226.7 | 51.50 | 56.32 | 69.05 | 33.56 | 57.75 | 72.59 | 81.78 | 68.26 |
| Average Pooling | 256 | 1x | 226.7 | 48.50 | 46.98 | 62.89 | 30.39 | 53.12 | 71.39 | 78.58 | 62.96 |
| Medoid Selection | 256 | 1x | 226.7 | 50.50 | 49.93 | 66.18 | 31.20 | 55.14 | 70.70 | 79.75 | 63.96 |
| Random Drop | 256 | 1x | 226.7 | 51.50 | 49.66 | 66.93 | 29.51 | 53.95 | 69.18 | 79.51 | 64.15 |
| EVS | 256 | 1x | 226.7 | 52.50 | 53.02 | 66.54 | 30.12 | 54.42 | 69.11 | 79.34 | 66.19 |
| DivPrune | 256 | 1x | 226.7 | 53.00 | 50.55 | 66.51 | 30.80 | 55.07 | 69.18 | 79.57 | 65.48 |
| V-CAST | 256 | 1x | 226.7 | 53.50 | 49.73 | 66.83 | 30.73 | 54.54 | 69.81 | 79.17 | 64.33 |
| AutoGaze | 144 | 1x | — | 49.50 | 43.20 | 58.06 | 25.00 | 48.34 | 58.42 | 76.33 | 53.85 |
| OneVision | 64 | 1x | — | 48.00 | 44.51 | 60.31 | 28.37 | 52.65 | 69.30 | 79.26 | 58.96 |
| Ocula (Ours) | 64 | 1x | 55.5 | 50.50 | 49.31 | 68.53 | 34.57 | 56.46 | 70.25 | 80.09 | 62.30 |

Colocación de mirada con presupuesto fijo de 64 parches:

| Metodo | Parches | Tokens | HRVideoBench | MME-VideoOCR | Perception Test | TOMATO | MotionBench | TempCompass | NExT-QA | Video-MME |
| --- | ---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Uniform | 64 | 1x | 51.00 | 45.47 | 62.22 | 30.59 | 53.02 | 69.75 | 76.93 | 62.44 |
| Center | 64 | 1x | 49.00 | 46.36 | 66.79 | 33.83 | 55.64 | 69.49 | 79.16 | 61.37 |
| Random | 64 | 1x | 48.00 | 48.28 | 66.78 | 33.69 | 55.76 | 70.76 | 79.19 | 61.96 |
| Ocula (Ours) | 64 | 1x | 50.50 | 49.31 | 68.53 | 34.57 | 56.46 | 70.25 | 80.09 | 62.30 |

Eficiencia en streaming (RTX 4090, bfloat16, batch size 1): 55,5 GFLOPs por par de fotogramas (75,5 % menos FLOPs visuales que la codificación densa con poda), 17,9 ms de muestreo y codificación visual, 0,9 ms de predicción de mirada y 141 ms por pregunta (2,5x más rápido que los 355 ms de Dense Uniform). Memoria pico en NVIDIA L40S (bfloat16, runtime CUDA Graph `fast`): 16,58 GiB asignada (16,86 GiB reservada).

## Requisitos de hardware

- VRAM estimada para inferencia: 16,58 GiB pico en bfloat16 con runtime CUDA Graph `fast` (medido en L40S); el modelo base ocupa 16,34 GiB en 14 archivos, más 67,57 MiB del LoRA y 10,40 MiB del predictor.
- GPU recomendadas: NVIDIA L40S (medición oficial), RTX 4090 (mediciones de latencia y throughput), A100 y H100 por capacidad de memoria.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB o más (RTX 4090, RTX 3090) en bfloat16; en GPUs de 16 GB requeriría cuantización, no documentada en la información disponible.
- Opciones de despliegue: pipeline propio `hku-sail/Ocula` (`OculaPipeline.from_pretrained`), con Python >= 3.11, PyTorch >= 2.8 y `transformers == 4.57.6`. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: 17,9 ms de muestreo y codificación visual por par de fotogramas, 0,9 ms de predicción de mirada y 141 ms por pregunta en RTX 4090 (bfloat16, batch size 1); intervalo nominal de 0,6 s entre pares de fotogramas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque visual | Licencia | Disponibilidad |
| --- | ---: | --- | --- | --- | --- |
| Ocula-Qwen3-VL-8B | 8B + 2,72M predictor | no disponible | Percepción activa dispersa (64 parches, 16 tokens) | apache-2.0 | Hugging Face (adaptador) |
| Qwen3-VL-8B-Instruct | 8B | no disponible | Codificación densa estándar | no disponible en la información | Hugging Face |
| OneVision | no disponible | no disponible | 64 parches, 1x tokens | no disponible | Referencia en paper |
| AutoGaze | no disponible | no disponible | 144 parches, 1x tokens | no disponible | Referencia en paper |
| EVS / DivPrune / V-CAST | no disponible | no disponible | Poda de tokens posterior a codificación (256 parches) | no disponible | Referencia en paper |

En los benchmarks reportados, Ocula supera a OneVision y AutoGaze en Perception Test (68,53), TOMATO (34,57), MotionBench (56,46) y NExT-QA (80,09), y queda por debajo de Dense Uniform en HRVideoBench (50,50 frente a 51,50), MME-VideoOCR (49,31 frente a 56,32) y Video-MME (62,30 frente a 68,26), con un coste de 55,5 GFLOPs frente a 226,7.

## Limitaciones y advertencias

- Compromiso del presupuesto disperso: codifica 64 parches (16 tokens visuales) por par de fotogramas con independencia de la pregunta; tareas dominadas por texto denso en escena disperso en muchas regiones o detalle global fino en vídeos largos pueden requerir presupuestos de 128 a 256 parches, ajustables en línea.
- Idiomas: la model card solo declara inglés (`en`); el rendimiento multilingüe no está documentado.
- Longitud de contexto: no disponible en la información proporcionada.
- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; aplicable el riesgo habitual de los modelos generativos multimodales.
- Licencia apache-2.0, que permite uso comercial, pero el modelo base Qwen3-VL-8B-Instruct mantiene su propia licencia, no detallada en la información disponible.
- El repositorio contiene solo los adaptadores (0,1 GB); es necesario descargar el modelo base fijado en la revisión indicada (16,34 GiB) para la inferencia.
- La inferencia requiere el paquete `hku-sail/Ocula` y versiones concretas de Python, PyTorch y transformers; no se documenta compatibilidad con otros runtimes.
- El campo `inference: false` en la model card indica que el modelo no se ejecuta mediante la inferencia estándar de Hugging Face, sino a través del pipeline propio.

## Enlaces

- Hugging Face: https://huggingface.co/Ocula-ASP/Ocula-Qwen3-VL-8B
- Página del proyecto: https://ocula-asp.github.io/
- Paper (arXiv:2612.02359): https://arxiv.org/abs/2612.02359
- Código: https://github.com/hku-sail/Ocula
- Checkpoints 4B: https://huggingface.co/Ocula-ASP/Ocula-Qwen3-VL-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/Ocula-ASP/Ocula-Train
- Colección: https://huggingface.co/collections/Ocula-ASP/ocula-6b115964a830efa7fab9bd80
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
