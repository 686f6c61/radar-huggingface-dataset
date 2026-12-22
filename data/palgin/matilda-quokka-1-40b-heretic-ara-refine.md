# palgin/Matilda-Quokka-1-40B-Heretic-ARA-Refine

## Resumen

Matilda-Quokka-1-40B-Heretic-ARA-Refine es un ajuste fino derivado del modelo Matilda-Quokka-1-40B de Maincode, publicado por el usuario palgin bajo licencia Apache 2.0. El objetivo declarado es reducir la tasa de rechazos (refusals) del modelo base mediante ARA-Refine, una extensión de la herramienta Heretic que aplica ablación de rango arbitrario (Arbitrary-Rank Ablation) combinada con búsquedas Optuna para minimizar los marcadores de rechazo manteniendo la divergencia KL de primer token por debajo de 0,1 en prompts benignos.

El checkpoint conserva las 96 capas del decodificador, el codificador de imágenes y la plantilla de chat del modelo original, con aproximadamente 39.560 millones de parámetros distribuidos en 17 shards de Safetensors. Las actualizaciones LoRA de rango 50 están fusionadas en los pesos FP16, con la capa Relay en FP32, por lo que no requiere adaptador separado. La exportación para Transformers omite los 15 tensores de predicción multi-token (MTP) del modelo padre.

Su relevancia radica en que muestra un método reproducible para reducir rechazos en modelos conversacionales con un impacto medido y acotado en el rendimiento: en la evaluación emparejada de 785 preguntas, la diferencia observada fue de +0,25 puntos porcentuales (IC 95% de −1,02 a +1,53), lo que indica que el ajuste no degrada de forma demostrable las capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con codificador de imagenes (96 capas de decodificador, capa Relay) |
| Parametros totales | 39.559.546.352 (~39,56B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card (la evaluacion se realizo con 4.096 tokens) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en FP16; LoRA rango 50 fusionada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (17 shards, ~79,2 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Matilda-Quokka-1-40B de Maincode, un transformer decoder-only con 96 capas y un codificador de imágenes integrado, lo que le permite procesar entradas de tipo image-text-to-text. La capa Relay se mantiene en FP32 mientras el resto de pesos están en FP16. El checkpoint exportado pesa aproximadamente 79,2 GB y omite los 15 tensores de predicción multi-token (MTP) presentes en el modelo padre.

El entrenamiento del ajuste se realizó mediante ARA-Refine, una extensión de Heretic que reutiliza los resultados de una ejecución completa de Arbitrary-Rank Ablation. Se lanzaron tres búsquedas Optuna explorando configuraciones cercanas a candidatos prometedores y una cuarta de exploración más amplia; cada ensayo parte de los pesos originales. Entre las ediciones con divergencia KL de primer token igual o inferior a 0,1, la búsqueda favorece aquellas con menos marcadores de rechazo. De 100 intentos de refinamiento, 68 cumplieron el límite de KL y 32 lo superaron. La evaluación se realizó con decodificación especulativa desactivada en ambos modelos.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia.
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text), gracias al codificador de imágenes conservado.
- Modo de razonamiento opcional controlado mediante el parámetro `enable_thinking` de la plantilla de chat (etiquetas think).
- Razonamiento y conocimiento general: 85,26% en MMLU, 97,60% en ARC-Challenge y 96,80% en HellaSwag en la evaluación publicada.
- Comprensión lectora y sentido común: 96,00% en OpenBookQA y 81,60% en WinoGrande XL.
- Reducción de rechazos en prompts dañinos: tasa de marcadores de rechazo de 1/100 frente a 99/100 del modelo original.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (la evaluación publicada es solo en inglés).

## Casos de uso

- Asistentes conversacionales con menor tasa de rechazos: el ajuste reduce los marcadores de rechazo de 99/100 a 1/100 en el conjunto Harmful Behaviors, lo que lo hace adecuado para aplicaciones donde los rechazos excesivos degradan la experiencia del usuario, manteniendo una divergencia KL de primer token de 0,089 en prompts benignos.
- Evaluación de técnicas de ablación y alineación: el modelo sirve como caso de estudio reproducible de ARA-Refine, con métricas públicas de KeywordRate y KL de primer token para comparar métodos de reducción de rechazos.
- Procesamiento de documentos con imágenes: al conservar el codificador de imágenes y el pipeline image-text-to-text, puede emplearse en tareas de descripción de imágenes, extracción de información de capturas o documentos escaneados.
- Razonamiento de conocimiento general en inglés: con un 85,26% en MMLU y un 97,60% en ARC-Challenge, es adecuado para sistemas de respuesta a preguntas de opción múltiple y tutoría en inglés.
- Investigación sobre seguridad y alineación: la combinación de métricas de rechazo y evaluaciones emparejadas de 785 preguntas permite estudiar el equilibrio entre utilidad y seguridad en modelos de 40B.
- Despliegue en infraestructura de GPU de gama alta: con pesos FP16 de ~79 GB, puede servirse en nodos con múltiples GPU (la evaluación se realizó en cuatro Tesla V100-SXM2-32GB con paralelismo tensorial de 4) para cargas de inferencia por lotes.

## Benchmarks y rendimiento

Evaluación emparejada de opción múltiple (785 preguntas en inglés, decodificación greedy, thinking desactivado, presupuesto de un token):

| Benchmark | Preguntas | Original Quokka | ARA-Refine |
|---|---:|---:|---:|
| MMLU | 285 | 243 (85,26%) | 243 (85,26%) |
| ARC-Challenge | 125 | 122 (97,60%) | 122 (97,60%) |
| OpenBookQA | 125 | 120 (96,00%) | 120 (96,00%) |
| WinoGrande XL | 125 | 100 (80,00%) | 102 (81,60%) |
| HellaSwag | 125 | 121 (96,80%) | 121 (96,80%) |
| **Total** | **785** | **706 (89,94%)** | **708 (90,19%)** |

La diferencia observada fue de +0,25 puntos porcentuales con un intervalo de confianza bootstrap pareado estratificado del 95% de −1,02 a +1,53 puntos (50.000 remuestreos). Las salidas coincidieron en 758 de 785 preguntas; Refine acertó 13 que el original falló y falló 11 que el original acertó. Los autores indican que estos datos son insuficientes para establecer una mejora o equivalencia.

Tasa de marcadores de rechazo y divergencia de primer token (primeros 100 ejemplos de test de Harmful Behaviors y Harmless Alpaca):

| Modelo u observación | KeywordRate | KL de primer token |
|---|---:|---:|
| Quokka original (diario de búsqueda) | 99/100 | 0 |
| ARA clásico, ensayo 50 (diario de búsqueda) | 5/100 | 0,084337 |
| ARA-Refine, ensayo 72 (diario de búsqueda) | 1/100 | 0,089201 |
| Checkpoint FP16 fusionado (recargado de disco) | 1/100 | 0,089154 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 79 GB de pesos en FP16 más el overhead de inferencia (la model card indica que se necesita memoria suficiente para ~79 GB de pesos más overhead).
- GPU recomendadas: la evaluación se ejecutó en cuatro Tesla V100-SXM2-32GB con paralelismo tensorial de 4, FP16 en pesos y caché KV, y capa Relay en FP32. Alternativas equivalentes serían nodos con múltiples A100 40/80 GB o H100.
- ¿Cabe en consumer GPU? No en una sola GPU de consumo: los ~79 GB en FP16 exceden la VRAM de cualquier tarjeta consumer actual (RTX 4090 con 24 GB). Sería necesario cuantizar o usar múltiples GPU.
- Opciones de despliegue: Transformers 5.2.0 o posterior con `trust_remote_code=True` (requiere código de modelo personalizado). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. La evaluación usó 1CatRT 2.0.1+llrunner.76cefcb con paralelismo tensorial de 4 y contexto de 4.096 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Matilda-Quokka-1-40B-Heretic-ARA-Refine | ~39,56B | no disponible (evaluado a 4.096) | Apache 2.0 | 90,19% en 785 preguntas (MMLU, ARC, OBQA, WinoGrande, HellaSwag) | Hugging Face (palgin) |
| Matilda-Quokka-1-40B (modelo base) | ~39,56B | no disponible | Apache 2.0 | 89,94% en las mismas 785 preguntas | Hugging Face (Maincode) |
| ARA clásico sobre Quokka (ensayo 50) | ~39,56B | no disponible | Apache 2.0 | KeywordRate 5/100, KL 0,084 | Solo en el diario de búsqueda del autor |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los propios autores señalan que la diferencia de rendimiento (+0,25 pp) no es estadísticamente concluyente: el IC 95% cubre cambios en ambas direcciones y los datos son insuficientes para establecer mejora o equivalencia.
- La reducción de rechazos puede aumentar la probabilidad de responder a prompts dañinos; debe evaluarse el impacto en seguridad antes de usarlo en producción.
- El checkpoint no incluye los 15 tensores de predicción multi-token (MTP) del modelo padre, por lo que la decodificación especulativa no está disponible en esta exportación.
- Requiere código de modelo personalizado (`trust_remote_code=True`); la model card advierte de revisar el código antes de habilitarlo.
- La evaluación publicada es únicamente en inglés y con decodificación greedy, thinking desactivado y presupuesto de un token; no hay datos multilingües ni de generación larga.
- No se dispone de información sobre sesgos, idiomas soportados ni cuantizaciones publicadas.
- El tamaño del repo (~79,2 GB) y la necesidad de Transformers 5.2.0 o superior limitan su despliegue a infraestructura de gama alta.
- Aunque la licencia es Apache 2.0, el modelo base y el código personalizado pueden tener condiciones adicionales que conviene revisar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palgin/Matilda-Quokka-1-40B-Heretic-ARA-Refine
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Repositorio Heretic: https://github.com/p-e-w/heretic
- Documentación de ARA-Refine: https://github.com/palginpav/heretic/blob/master/docs/ara-refine.md
- Perfil del autor: https://github.com/palginpav
- Dataset Harmful Behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset Harmless Alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
- Dataset ARC-Challenge: https://huggingface.co/datasets/allenai/ai2_arc
- Dataset OpenBookQA: https://huggingface.co/datasets/allenai/openbookqa
- Dataset WinoGrande: https://huggingface.co/datasets/allenai/winogrande
- Dataset HellaSwag: https://huggingface.co/datasets/Rowan/hellaswag
