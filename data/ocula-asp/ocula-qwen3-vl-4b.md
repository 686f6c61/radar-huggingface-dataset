# Ocula-ASP/Ocula-Qwen3-VL-4B

## Resumen

Ocula-Qwen3-VL-4B es un adaptador de percepción visual sparse y activa para el modelo multimodal Qwen/Qwen3-VL-4B-Instruct, desarrollado por el grupo Ocula-ASP (autores vinculados a hku-sail). No es un modelo base nuevo: es un conjunto de pesos LoRA y un predictor de mirada (gaze predictor) que modifican cómo el codificador visual de Qwen3-VL-4B selecciona y muestrea la información de un vídeo, reduciendo el coste computacional por fotograma sin degradar la precisión en tareas de video-question-answering.

La propuesta técnica, descrita en el paper "Ocula: Active Sparse Perception Makes Better Visual Encoders" (arXiv:2612.02359), sustituye el muestreo uniforme de parches por un muestreo foveado guiado por mirada: de cada par de fotogramas se extraen 64 parches que se proyectan en 16 tokens visuales para el LLM, siguiendo un perfil de densidad de Cauchy (alpha = 0.43) mapeado mediante un flujo de densidad tipo Moser que preserva bordes. La adquisición es independiente de la pregunta: la representación del vídeo se calcula una vez por clip y se reutiliza en consultas posteriores.

Este checkpoint de 4B es la variante ligera de la familia Ocula (existe también una versión 8B). Su relevancia actual radica en que demuestra que un sesgo inductivo de atención visual sparse y guiado por mirada mejora a los baselines de muestreo uniforme, centrado y aleatorio en 7 de 8 benchmarks de vídeo, con la misma huella de tokens visuales (16 por par de fotogramas) y cabiendo en GPUs de 12-16 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL-4B-Instruct congelado) + LoRA rank-32 en los 24 bloques visuales y mergers DeepStack + GazePredictor de etapa 2 |
| Parametros totales | Base Qwen3-VL-4B (8,28 GiB en 12 archivos) + 55,31 MiB de LoRA visual + 9,89 MiB de predictor (2.587.169 parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-VL-4B-Instruct; no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (los artefactos publicados son pesos PyTorch en punto flotante; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (segun el campo language de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch checkpoint dictionaries (`weights_only=True` seguros): `vision_lora.pt` y `predictor.pt`, sobre la revision fijada `ebb281ec70b05090aa6165b016eac8ec08e71b17` de Qwen/Qwen3-VL-4B-Instruct |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-4B-Instruct con el language model, el patch stem y la codificación posicional de la rejilla del ViT congelados. Sobre esa base se añaden dos componentes entrenados: en la etapa 1, una LoRA de rango 32 (lora_alpha = 64) aplicada a los 24 bloques visuales y a los mergers DeepStack, con 5.188 actualizaciones; en la etapa 2, un GazePredictor de 2.587.169 parámetros (feature_dim = 2048, bloques ViT [14, 8], pixels = 16384, alpha = 0.43) entrenado durante 10.000 actualizaciones. El predictor decide dónde mirar dentro de cada par de fotogramas y el flujo de densidad tipo Moser preserva los bordes al remuestrear.

El mecanismo central es el muestreo foveado guiado por mirada: en lugar de procesar todos los parches de un fotograma, se seleccionan 64 parches según un perfil de densidad de Cauchy y se comprimen en 16 tokens visuales para el LLM por cada par de fotogramas, con un intervalo nominal de 0,6 s entre pares. La adquisición es question-independent: la representación del clip se obtiene una sola vez mediante `pipe.observe(video)` y se reutiliza en todas las preguntas posteriores con `pipe.ask(rep, ...)`. El entrenamiento se realizó sobre el dataset Ocula-ASP/Ocula-Train; no se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Comprensión de vídeo y video-question-answering (pipeline `video-text-to-text`).
- Percepción visual sparse y activa guiada por mirada, con presupuesto visual fijo de 64 parches y 16 tokens LLM por par de fotogramas.
- Adquisición de representación independiente de la pregunta, reutilizable en múltiples consultas sobre el mismo clip.
- Preguntas de opción múltiple con el parámetro `options` del pipeline (por ejemplo, etiquetas sobre cajas).
- Descripción de acciones principales e interacciones finas entre objetos.
- Reconocimiento de texto en vídeo (OCR de vídeo, evaluado en MME-VideoOCR).
- Razonamiento temporal y de movimiento (evaluado en TempCompass, MotionBench y NExT-QA).
- Capacidades heredadas de Qwen3-VL-4B-Instruct (generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües) sujetas a lo que el adaptador no modifica; no se detallan explícitamente en la información proporcionada.
- No se documenta modo thinking, audio ni visión de imagen estática como capacidades específicas de este adaptador.

## Casos de uso

- Análisis de vídeo de vigilancia o monitorización: el pipeline permite observar un clip una vez y lanzar múltiples preguntas sobre eventos, personas u objetos, reutilizando la representación con `pipe.ask`, lo que reduce el coste frente a reprocesar el vídeo por cada consulta.
- Indexación y búsqueda semántica de archivos de vídeo: al ser la adquisición independiente de la pregunta, se puede generar una representación por clip y almacenarla para responder consultas posteriores sin volver a decodificar el vídeo.
- Control de calidad en líneas de producción: el modelo reconoce etiquetas y texto en vídeo (MME-VideoOCR, 43,75), útil para verificar marcados como "FRAGILE" o "THIS SIDE UP" en cajas y productos.
- Asistencia a personas con discapacidad visual: descripción de la acción principal y de interacciones finas entre objetos en un clip, con preguntas de seguimiento sobre el mismo material.
- Análisis deportivo o de movimiento: MotionBench (56,29) y TempCompass (67,34) lo hacen adecuado para describir secuencias de movimiento y razonamiento temporal en clips cortos.
- Moderación de contenido en plataformas: clasificación de escenas y acciones en vídeos subidos, con preguntas de opción múltiple para categorizar contenido de forma consistente.
- Investigación en eficiencia multimodal: servir de base reproducible para comparar estrategias de muestreo visual (uniforme, centrado, aleatorio, foveado) con el mismo presupuesto de tokens, dado que el código y los pesos están publicados.

## Benchmarks y rendimiento

Resultados de precisión (%) en video QA sobre 39.141 preguntas de 12.993 clips, con presupuesto visual por defecto (64 parches y 16 tokens LLM por par de fotogramas, alpha = 0.43, intervalo nominal de 0,6 s). "Uniform" usa los pesos preentrenados de Qwen3-VL-4B-Instruct; "Center", "Random" y "Ocula" comparten el codificador visual adaptado.

| Metodo | Parches | Tokens | HRVideoBench | MME-VideoOCR | Perception Test | TOMATO | MotionBench | TempCompass | NExT-QA | Video-MME |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Uniform | 64 | 1x | 47,00 | 43,06 | 59,60 | 28,77 | 51,73 | **68,29** | 75,54 | 60,48 |
| Center | 64 | 1x | 47,50 | 43,06 | 65,02 | 32,14 | 56,21 | 67,34 | 78,11 | 60,15 |
| Random | 64 | 1x | 46,50 | 42,93 | 65,71 | 32,01 | 55,99 | 66,84 | 77,86 | 60,19 |
| **Ocula** | **64** | **1x** | **48,00** | **43,75** | **66,77** | **33,69** | **56,29** | 67,34 | **78,81** | **60,59** |

Ocula supera a Center en 7 de 8 benchmarks (empata en TempCompass), a Random en los 8 y a Uniform en 7 de 8 (pierde en TempCompass, 67,34 frente a 68,29). No se han publicado en la información disponible resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) para este adaptador.

## Requisitos de hardware

- VRAM estimada: 12-16 GiB según la model card, con `--runtime auto` (CUDA Graphs) o `--runtime reference`. El modelo base ocupa 8,28 GiB en 12 archivos, más 55,31 MiB de LoRA y 9,89 MiB de predictor.
- GPU recomendadas: tarjetas de 12-16 GiB de VRAM como mínimo; no se especifican modelos concretos (A100, H100, RTX 4090) en la información proporcionada.
- Cabe en GPU de consumo: sí, según el rango de 12-16 GiB indicado por el autor.
- Opciones de despliegue: pipeline propio `hku-sail/Ocula` (`OculaPipeline.from_pretrained`), con requisitos Python >= 3.11, PyTorch >= 2.8 y transformers == 4.57.6; también demo por línea de comandos (`python -m scripts.demo --model 4B`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; solo se indica el intervalo nominal de 0,6 s entre pares de fotogramas y el presupuesto de 64 parches / 16 tokens por par.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque visual | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocula-Qwen3-VL-4B | Base 4B + LoRA + predictor | No disponible | Muestreo foveado guiado por mirada, 64 parches / 16 tokens por par | Apache-2.0 | Hugging Face, GitHub, paper |
| Qwen3-VL-4B-Instruct (Uniform) | 4B | No disponible | Muestreo uniforme de parches | Apache-2.0 | Hugging Face |
| Ocula-Qwen3-VL-8B | Base 8B + LoRA + predictor | No disponible | Mismo esquema que el 4B | Apache-2.0 | Hugging Face |

La comparación directa con Qwen3-VL-4B-Instruct en la misma configuración de muestreo (fila Uniform) muestra que Ocula mejora en 7 de 8 benchmarks con idéntico presupuesto de tokens. No se dispone de comparación con otros modelos de video QA de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo funciona con la revisión fijada de Qwen/Qwen3-VL-4B-Instruct (`ebb281ec70b05090aa6165b016eac8ec08e71b17`); no es un modelo autónomo y requiere cargar el base.
- Idiomas: solo inglés según la model card; no se documenta soporte multilingüe para este adaptador.
- Pérdida en TempCompass frente a Uniform (67,34 frente a 68,29), por lo que el muestreo sparse no es universalmente superior.
- El presupuesto visual está fijado (64 parches / 16 tokens por par de fotogramas); no se documenta cómo ajustarlo ni su impacto en precisión.
- Riesgo de alucinación inherente a los modelos de lenguaje y visión; no se han publicado evaluaciones específicas de sesgo o robustez en la información disponible.
- El modelo tiene un uso muy acotado a comprensión de vídeo; no se documentan capacidades de tool calling, agentes o visión de imagen estática específicas de este adaptador.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-4B-Instruct (también Apache-2.0 según la model card).
- El repositorio tiene 33 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación reciente (creado en diciembre de 2026) sin validación comunitaria amplia.
- Requiere un stack específico (Python >= 3.11, PyTorch >= 2.8, transformers 4.57.6) que puede no estar disponible en todos los entornos de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ocula-ASP/Ocula-Qwen3-VL-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Checkpoint 8B: https://huggingface.co/Ocula-ASP/Ocula-Qwen3-VL-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/Ocula-ASP/Ocula-Train
- Colección: https://huggingface.co/collections/Ocula-ASP/ocula-6b115964a830efa7fab9bd80
- Paper (arXiv): https://arxiv.org/abs/2612.02359
- Código: https://github.com/hku-sail/Ocula
- Página del proyecto: https://ocula-asp.github.io/
