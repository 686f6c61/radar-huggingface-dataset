# ridloabelian/nusaedu-qwen3-8b-gguf

## Resumen

NusaEdu-8B v1.0 (GGUF) es una versión cuantizada en formato GGUF del modelo NusaEdu-8B v1.0, un ajuste fino del modelo base Qwen/Qwen3-8B realizada por el desarrollador ridloabelian mediante un adaptador LoRA (ridloabelian/nusaedu-qwen3-8b-lora). El objetivo del proyecto es adaptar el modelo al dominio educativo en indonesio, mejorando la precisión en respuestas verificables y la pureza del razonamiento en ese idioma. La conversión a GGUF se realizó con llama.cpp release b13097, lo que permite su despliegue en entornos de inferencia local y en Ollama.

El modelo se distribuye bajo licencia Apache 2.0, heredada del modelo base Qwen3-8B. El repositorio ocupa 5,2 GB e incluye un archivo autónomo fusionado en cuantización Q4_K_M (4,68 GB), un adaptador LoRA en F16 (166,5 MB) y un Modelfile para Ollama. La model card reporta mejoras sustanciales en una evaluación sobre un conjunto no visto de 360 ejemplos, incluyendo un salto en precisión de respuesta verificable del 42,78% al 69,72% y en pureza de razonamiento en indonesio del 0,00% al 99,44%.

La relevancia del modelo radica en su especialización sectorial (educación) y lingüística (indonesio), un nicho poco cubierto por los ajustes finos de propósito general. Al estar basado en Qwen3-8B, conserva la arquitectura y las capacidades del modelo original, pero incorpora un comportamiento ajustado para el dominio educativo y la abstención calibrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B) |
| Parametros totales | 87.293.952 (dato reportado en safetensors del repo; discrepante con la denominación "8B" del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (archivo fusionado), F16 (adaptador LoRA) |
| Idiomas soportados | no disponibles (la model card menciona indonesio como idioma de especialización) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), adaptador LoRA en GGUF F16 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer Qwen3-8B mediante un adaptador LoRA, posteriormente fusionado y cuantizado a GGUF con llama.cpp b13097. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card únicamente referencia el dataset ridloabelian/nusaedu-bench, utilizado para la evaluación, no necesariamente para el entrenamiento.

La innovación destacable es la especialización en el dominio educativo en indonesio, con métricas que apuntan a un cambio de comportamiento: la "pureza de razonamiento en indonesio" pasa del 0,00% al 99,44%, lo que sugiere que el ajuste LoRA condiciona al modelo a razonar en ese idioma en lugar de hacerlo en inglés u otro idioma. También se reporta una mejora en la precisión de abstención (del 58,33% al 76,67%), indicando una calibración deliberada para no responder cuando no se dispone de información fiable.

## Capacidades

- Generación de texto en el dominio educativo, con especialización en indonesio.
- Razonamiento en indonesio (pureza reportada del 99,44% en el conjunto de evaluación).
- Respuestas verificables con mayor precisión (69,72% de exactitud en respuestas verificables).
- Abstención calibrada ante preguntas sin respuesta fiable (76,67% de precisión de abstención).
- Herencia de las capacidades del modelo base Qwen3-8B (generación de texto, razonamiento, código y matemáticas), aunque no se documentan explícitamente en la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; la especialización declarada es el indonesio.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Tutoría educativa automatizada en indonesio: el modelo puede mantener conversaciones de apoyo al estudiante en materias escolares, aprovechando su ajuste específico en el dominio educativo y su capacidad de razonar en indonesio.
- Generación de material didáctico: producción de explicaciones, ejercicios y soluciones en indonesio para plataformas de e-learning, con respuestas verificables y un comportamiento de abstención calibrado ante preguntas ambiguas.
- Evaluación automática de respuestas de estudiantes: el modelo puede comparar respuestas con criterios verificables y abstenerse cuando la respuesta no es evaluable con fiabilidad, reduciendo falsos positivos.
- Asistente de estudio con despliegue local: gracias al formato GGUF y al tamaño Q4_K_M (4,68 GB), puede ejecutarse en equipos de sobremesa con GPU de consumo mediante Ollama o llama.cpp, sin depender de servicios en la nube.
- Chatbot de atención a padres y alumnos: conversaciones multi-turno en indonesio sobre calendario escolar, trámites y dudas administrativas, con un comportamiento de abstención que evita inventar información institucional.
- Investigación en adaptación lingüística: el adaptador LoRA en F16 (166,5 MB) permite estudiar el efecto de un ajuste fino de dominio sobre un modelo base Qwen3-8B, reutilizando o combinando el adaptador con otros modelos.
- Prototipado rápido con Ollama: el comando `ollama run hf.co/ridloabelian/nusaedu-qwen3-8b-gguf:Q4_K_M` permite desplegar el modelo en un solo paso para pruebas de concepto.

## Benchmarks y rendimiento

La model card reporta resultados sobre un conjunto de evaluación no visto (`n = 360`), sin comparación con modelos similares:

| Metrica | Base | NusaEdu-8B v1.0 |
|---|---|---|
| Exact Verifiable Answer Acc | 42,78% | 69,72% |
| Bahasa Indonesia Reasoning Purity | 0,00% | 99,44% |
| Abstention Accuracy (`n = 60`) | 58,33% | 76,67% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para el archivo Q4_K_M (4,68 GB de pesos más overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en GPUs con al menos 8 GB de VRAM para Q4_K_M; el adaptador LoRA F16 (166,5 MB) requiere muy poca memoria adicional.
- Opciones de despliegue: Ollama (soporte nativo mediante el Modelfile incluido), llama.cpp (release b13097 o posterior), y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este formato, por lo que se requeriría el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Especializacion |
|---|---|---|---|---|---|
| NusaEdu-8B v1.0 (GGUF) | 8B (nominal) | no disponible | Apache 2.0 | GGUF | Educacion en indonesio |
| Qwen/Qwen3-8B | 8B | no disponible | Apache 2.0 | safetensors, GGUF | Proposito general |
| Modelos de ajuste fino en indonesio de proposito general | no disponible | no disponible | variable | variable | Indonesio general |

La comparativa directa con alternativas de la misma categoría (ajustes finos educativos en indonesio) no está disponible en la información proporcionada. El principal punto de referencia es el modelo base Qwen3-8B, del cual hereda arquitectura y licencia.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un ajuste sobre Qwen3-8B, puede heredar los sesgos del modelo base.
- Riesgo de alucinación: aunque la precisión de abstención mejora al 76,67%, sigue habiendo un 23,33% de casos en los que el modelo no se abstiene correctamente ante preguntas sin respuesta fiable.
- La especialización declarada es el indonesio; el rendimiento en castellano u otros idiomas no está documentado y podría degradarse respecto al modelo base.
- La longitud de contexto no se especifica en la información disponible; se desconoce si el ajuste LoRA preserva la ventana de contexto completa de Qwen3-8B.
- Existe una discrepancia entre la denominación "8B" del modelo y el dato de parámetros totales reportado en safetensors (87.293.952), que conviene verificar antes de dimensionar el despliegue.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen3-8B y del dataset de evaluación.
- El repositorio tiene pocas descargas (452) y cero likes, lo que indica una validación comunitaria limitada; no se han publicado evaluaciones independientes.
- El modelo se distribuye únicamente en GGUF; para despliegues con vLLM o TGI sería necesario convertir los pesos o usar el modelo base con el adaptador LoRA.

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/nusaedu-qwen3-8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusaedu-qwen3-8b-lora
- Dataset de evaluación: https://huggingface.co/datasets/ridloabelian/nusaedu-bench
- llama.cpp (release b13097): https://github.com/ggml-org/llama.cpp/releases/tag/b13097
- Ollama: https://ollama.com
