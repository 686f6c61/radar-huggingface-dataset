# Outlier-Ai/outlier-flagship-qwen36-35b-a3b-v1

## Resumen

`outlier-flagship-qwen36-35b-a3b-v1` es un checkpoint de investigación publicado por Outlier-Ai, un artefacto derivado del modelo base Qwen/Qwen3.6-35B-A3B mediante técnicas de destilación y adaptadores LoRA. Se trata de un modelo de mezcla de expertos (MoE) con 34.660.610.752 parámetros totales, almacenado en formato safetensors con un repositorio de 349,4 GB. La model card lo etiqueta explícitamente como experimental y documenta un fallo de entrenamiento, además de calificarlo como "superseded" (reemplazado) dentro de la línea de productos del autor.

El modelo no forma parte de la oferta comercial actual de Outlier-Ai y se conserva únicamente por motivos de reproducibilidad e histórico. La propia model card indica que los números internos citados provienen de experimentos internos y no de las pruebas de lanzamiento oficiales, y que cualquier afirmación técnica de revisiones anteriores de la ficha debe considerarse provisional. Esto lo convierte en un objeto de estudio más que en una opción de despliegue en producción.

Su relevancia actual es limitada: sirve como referencia de linaje técnico dentro de la familia Outlier y como ejemplo documentado de un intento de destilación sobre una arquitectura MoE de Qwen que no llegó a graduarse. Para evaluaciones prácticas conviene acudir a los modelos sucesores que la propia ficha enlaza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), tipo `qwen3_5_moe_text` |
| Parametros totales | 34.660.610.752 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio contiene safetensors; la model card menciona variantes de cuantización no especificadas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.6-35B-A3B, una arquitectura de mezcla de expertos de la familia Qwen 3.5/3.6, según la etiqueta `qwen3_5_moe_text`. El autor aplicó técnicas de destilación y adaptadores LoRA sobre dicho modelo base, aunque la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La etiqueta `training-failure-documented` indica que el proceso de entrenamiento registró un fallo que el autor consideró relevante documentar, lo que refuerza el carácter de artefacto de investigación y no de modelo pulido.

No se dispone de información sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, enrutamiento de expertos concreto) más allá de la designación MoE y del uso de destilación y LoRA. La model card advierte que el repositorio puede contener adaptadores experimentales, superposiciones o variantes de cuantización que no llegaron al producto comercial, por lo que la arquitectura efectiva de los pesos publicados podría diferir del modelo base en aspectos no documentados.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado `text-generation` y la etiqueta `conversational`.
- Razonamiento y generación de código heredados del modelo base Qwen3.6-35B-A3B, si bien no se documentan evaluaciones propias.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Reproducibilidad de experimentos de destilación sobre MoE: el checkpoint permite reproducir el linaje de entrenamiento documentado por Outlier-Ai y comparar el estado de los adaptadores LoRA con el modelo base Qwen3.6-35B-A3B.
- Estudio de fallos de entrenamiento: la etiqueta `training-failure-documented` lo convierte en material útil para analizar qué configuraciones de destilación sobre arquitecturas MoE producen degradaciones o divergencias.
- Investigación académica sobre adaptadores LoRA en modelos de 35B: sirve como punto de partida para experimentos controlados de ajuste fino, dado que el modelo base y la licencia Apache 2.0 permiten su uso académico.
- Generación de texto en inglés para prototipos internos: puede emplearse en entornos de laboratorio para tareas de generación y conversación en inglés, siempre con validación humana y sin expectativas de rendimiento de producción.
- Comparación de linajes dentro de la familia Outlier: útil para trazar la evolución entre este checkpoint y los modelos sucesores (Nano 4B, Lite 9B, Quick 26B, Core 27B) documentados en la model card.
- Docencia y divulgación técnica: como ejemplo real de model card que documenta un fracaso de entrenamiento y el reemplazo de un modelo por versiones posteriores, útil en cursos sobre ciclo de vida de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los números citados en revisiones anteriores provenían de experimentos internos y no de pruebas de lanzamiento, y que deben considerarse provisionales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 34,66 mil millones de parámetros totales, una carga en precisión completa (bf16) requeriría del orden de 69 GB solo para pesos, antes de caché KV y overhead; una cuantización a 4 bits reduciría el requisito a aproximadamente 18-20 GB, aunque el autor no publica variantes cuantizadas verificadas.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, un despliegue en bf16 encajaría en A100 80 GB o H100 80 GB; en cuantización 4 bits podría caber en una RTX 4090 de 24 GB, pero sin garantía del autor.
- ¿Cabe en GPU de consumo? Probablemente en RTX 4090 o RTX 3090 con cuantización agresiva, aunque no está verificado ni documentado.
- Opciones de despliegue: no disponibles en la información proporcionada. El formato safetensors es compatible con vLLM, TGI y transformers, pero no se documenta soporte para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Estado |
|---|---|---|---|---|
| outlier-flagship-qwen36-35b-a3b-v1 | 34,66 B (MoE) | no disponible | Apache 2.0 | Artefacto de investigación, reemplazado |
| Qwen/Qwen3.6-35B-A3B (modelo base) | 35 B (MoE) | no disponible | no disponible en la información | Modelo base oficial de Qwen |
| Outlier Core 27B | 27 B | no disponible | no disponible en la información | Nivel por defecto actual de Outlier-Ai |
| Outlier Vision 35B-A3B | 35 B (MoE, multimodal) | no disponible | no disponible en la información | Nivel multimodal actual de Outlier-Ai |

La comparación con el modelo base es la más directa: este checkpoint parte de Qwen3.6-35B-A3B y añade adaptadores de destilación y LoRA, pero la model card no publica métricas que permitan cuantificar la ganancia o pérdida frente al original. Los modelos sucesores de Outlier-Ai se ofrecen como alternativas recomendadas por el propio autor.

## Limitaciones y advertencias

- Modelo marcado como "superseded": el propio autor recomienda no usarlo y dirigir a los niveles actuales de Outlier-Ai.
- Artefacto de investigación con fallo de entrenamiento documentado (`training-failure-documented`), lo que implica riesgo de comportamientos degradados no caracterizados.
- Los números de rendimiento citados en revisiones anteriores de la ficha son provisionales y provienen de experimentos internos, no de pruebas de lanzamiento.
- Idiomas soportados limitados al inglés; no se documenta cobertura multilingüe.
- Longitud de contexto no disponible, lo que impide planificar cargas con ventanas largas.
- Posible presencia de adaptadores experimentales, superposiciones o variantes de cuantización no graduadas, según advierte la model card.
- Riesgo de alucinación no cuantificado; sin benchmarks publicados no puede estimarse su fiabilidad.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la recomendación explícita del autor de no usarlo en producción desaconsejan cualquier despliegue real.
- Sesgos conocidos: no disponible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/outlier-flagship-qwen36-35b-a3b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Sitio del autor: https://outlier.host/
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 35B-A3B: https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B (variante Outlier): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Qwen3-Coder-30B-A3B (variante Outlier): https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
