# Vortexal2/Nanbeige4.3-3B-Vision

## Resumen

Nanbeige4.3-3B-Vision es un modelo multimodal de tipo image-text-to-text desarrollado por Vortexal2 que añade capacidad de visión al modelo de lenguaje Nanbeige4.3-3B mediante un conector pequeño de 23,6 millones de parámetros. El modelo base de lenguaje permanece sin cambios bit a bit; el conector une un codificador visual SigLIP 2 (google/siglip2-so400m-patch16-naflex, unos 0,4B de parámetros) a Nanbeige4.3-3B, de modo que el chat solo de texto, el uso de herramientas y el modo de razonamiento se comportan igual que en el original.

El modelo está pensado para dar al LLM la capacidad de "ver" imágenes: se le pasa una imagen y se le hacen preguntas sobre ella. La versión publicada es una vista previa: capta la idea general de una imagen, pero falla a menudo en los detalles, el conteo y la lectura de texto. El entrenamiento se realizó sobre el dataset HuggingFaceM4/FineVision y solo se ajustó el conector, con 1.000 pasos de entrenamiento.

Es relevante porque demuestra un enfoque de bajo coste para dotar de visión a un LLM existente sin reentrenar el modelo de lenguaje, con cuantizaciones GGUF listas para llama.cpp. El modelo está bajo licencia Apache 2.0 y soporta únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM Nanbeige4.3-3B + codificador visual SigLIP 2 (siglip2-so400m-patch16-naflex) + conector de 23,6M de parámetros |
| Parametros totales | 4,6B (Nanbeige4.3-3B + codificador visual de 0,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el ejemplo de llama.cpp usa -c 16384) |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q6_K, Q8_0; mmproj en F16 y F32; safetensors en bfloat16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (9,2 GB), GGUF (2,8 GB Q4_K_M, 3,7 GB Q6_K, 4,4 GB Q8_0), mmproj GGUF (0,8 GB F16, 1,7 GB F32) |

## Arquitectura y entrenamiento

El modelo combina el LLM Nanbeige4.3-3B, que se mantiene sin modificar bit a bit, con un codificador visual SigLIP 2 (siglip2-so400m-patch16-naflex) de unos 0,4B de parámetros. Entre ambos se entrena únicamente un conector de 23,6 millones de parámetros que proyecta las representaciones visuales al espacio del modelo de lenguaje. La resolución de imagen es arbitraria, hasta aproximadamente 512 × 512 píxeles, lo que se traduce en 64–256 tokens de imagen.

El entrenamiento se realizó sobre el dataset HuggingFaceM4/FineVision, con 1.000 pasos de ajuste del conector. La model card reporta la evolución del rendimiento a lo largo del entrenamiento (39, 500, 750 y 1.000 pasos), con puntuaciones que seguían subiendo al detenerse el entrenamiento. No se indica el número total de tokens de entrenamiento ni si hubo RLHF/DPO. El conector se entrenó y probó con el modo de razonamiento desactivado (enable_thinking: false); activar el razonamiento con imágenes no ha sido probado.

## Capacidades

- Generación de texto e image-text-to-text: responde preguntas sobre una imagen, describe escenas y objetos principales.
- Comprensión visual básica: identifica el objeto o escena principal, aunque falla en detalles, conteo y lectura de texto.
- Chat solo de texto con el mismo comportamiento que Nanbeige4.3-3B original.
- Soporte de tool calling / function calling heredado del modelo base.
- Soporte de agentes y razonamiento multi-paso heredado del modelo base (modo thinking disponible en texto; no probado con imágenes).
- Capacidad multilingüe limitada al inglés.
- Procesamiento de una imagen por mensaje (configuración de entrenamiento); la imagen puede ir antes o después de la pregunta.
- Tamaño de imagen flexible hasta ~512 × 512 píxeles (64–256 tokens de imagen).

## Casos de uso

- Descripción rápida de imágenes: dado que capta la idea general de una escena, es adecuado para generar descripciones breves de fotos en aplicaciones de catalogación o accesibilidad básica, con la advertencia de que puede omitir detalles.
- Preguntas y respuestas visuales de baja exigencia: útil en prototipos de asistentes que responden preguntas generales sobre una foto (por ejemplo, "¿qué hay en esta imagen?"), aprovechando que el modelo base no ve nada sin el conector.
- Clasificación aproximada de escenas: puede nombrar el objeto o escena principal, lo que sirve para etiquetado preliminar de imágenes en pipelines de datos que luego se revisan manualmente.
- Integración en llama.cpp para despliegue local: los GGUF Q4_K_M (2,8 GB) y el mmproj F16 (0,8 GB) permiten ejecutar el modelo en equipos con recursos moderados mediante llama-server, con unas 0,3 s por imagen y respuesta corta en NVIDIA DGX Spark.
- Experimentación e investigación con conectores visuales: al mantener el LLM intacto y entrenar solo 23,6M de parámetros, es un caso de estudio útil para investigar adaptadores de visión de bajo coste.
- Chat multimodal con herramientas en inglés: al conservar el tool calling del modelo base, puede integrarse en flujos donde el texto y las herramientas funcionan igual que en Nanbeige4.3-3B y la imagen aporta contexto adicional.

## Benchmarks y rendimiento

Resultados sobre 180 preguntas de archivos excluidos del entrenamiento (60 de VQAv2, 60 de TextVQA y 60 de TallyQA), decodificación greedy, Q8_0 + visión F16 mediante llama.cpp. Una respuesta cuenta como correcta si coincide con la referencia tras pasar a minúsculas y eliminar puntuación y artículos.

| Modelo / paso | VQAv2 | TextVQA | TallyQA | Total |
|---|---|---|---|---|
| Nanbeige4.3-3B solo (sin imagen) | 0 % | 0 % | 0 % | 0 % |
| Este modelo, tras 39 pasos | 23,3 % | 6,7 % | 13,3 % | 14,4 % |
| Este modelo, tras 500 pasos | 35,0 % | 10,0 % | 13,3 % | 19,4 % |
| Este modelo, tras 750 pasos | 38,3 % | 6,7 % | 31,7 % | 25,6 % |
| Este modelo, tras 1.000 pasos (esta versión) | 41,7 % | 13,3 % | 36,7 % | 30,6 % |

La model card indica que modelos de visión de este tamaño diseñados específicamente obtienen puntuaciones muy superiores y que las puntuaciones seguían subiendo al detenerse el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M (2,8 GB) + mmproj F16 (0,8 GB) ≈ 3,6 GB de pesos; Q8_0 (4,4 GB) + mmproj F16 (0,8 GB) ≈ 5,2 GB; safetensors en bfloat16 (9,2 GB) requiere más memoria.
- GPU recomendadas: la model card cita pruebas en NVIDIA DGX Spark; no se especifican otras GPU.
- Cabe en GPU de consumo: sí, con las cuantizaciones GGUF (Q4_K_M o Q6_K) y el mmproj F16, aunque la model card no detalla modelos concretos de GPU de consumo.
- Opciones de despliegue: llama.cpp (llama-server, probado con build e571a69 del 10 de diciembre de 2026) y transformers (probado con transformers 5.24). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: aproximadamente 0,3 s por imagen y respuesta corta con Q8_0 + visión F16 en NVIDIA DGX Spark mediante llama.cpp. No se dan cifras de throughput.

## Comparativa con modelos similares

No se han publicado comparativas con modelos concretos en la información disponible. La model card solo señala que modelos de visión de este tamaño diseñados específicamente obtienen puntuaciones muy superiores en las mismas tareas. No se dispone de datos de alternativas comparables (parámetros, contexto, licencia) en la información proporcionada.

## Limitaciones y advertencias

- Es una vista previa: capta la idea general de la imagen, pero a menudo falla en detalles, omite cosas, cuenta mal y lee poco texto.
- En descripciones largas puede inventar detalles (alucinación) o repetirse.
- Rendimiento bajo en lectura de texto en imágenes (TextVQA 13,3 %) y en conteo (TallyQA 36,7 %).
- Solo soporta inglés; no hay capacidades multilingües.
- El conector se entrenó y probó con el modo de razonamiento desactivado (enable_thinking: false); activar el razonamiento con imágenes no ha sido probado.
- Entrenado con una imagen por mensaje; el soporte de múltiples imágenes no está garantizado.
- Resolución de imagen limitada a ~512 × 512 píxeles (64–256 tokens de imagen).
- El bucle de generación de transformers del modelo base tiene un problema de caché KV que mezcla las dos pasadas por sus capas; la model card indica que el generate del modelo usa un bucle propio para evitarlo.
- Licencia Apache 2.0 permite uso comercial, pero el rendimiento limitado y la naturaleza de vista previa desaconsejan su uso en producción sin validación.
- La model card anuncia una "V2" con visión "adecuada", lo que implica que esta versión es transitoria.

## Enlaces

- Hugging Face: https://huggingface.co/Vortexal2/Nanbeige4.3-3B-Vision
- Modelo base de lenguaje: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUF oficiales del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Codificador visual SigLIP 2: https://huggingface.co/google/siglip2-so400m-patch16-naflex
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceM4/FineVision
