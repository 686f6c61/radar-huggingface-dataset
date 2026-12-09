# ridloabelian/nusaedu-qwen3-8b-gguf

## Resumen

NusaEdu-8B v1.0 (GGUF) es una cuantización en formato GGUF del modelo NusaEdu-8B v1.0, un ajuste fino mediante LoRA sobre Qwen/Qwen3-8B orientado al dominio educativo y al idioma indonesio. Lo publica el usuario ridloabelian en Hugging Face y está pensado para su uso con llama.cpp y Ollama, con una licencia Apache 2.0 heredada del modelo base.

El modelo resuelve un problema concreto: adaptar un modelo generalista de 8.000 millones de parámetros al razonamiento y la respuesta verificable en indonesio dentro de contextos educativos, reduciendo la deriva hacia el inglés y mejorando la precisión en respuestas de tipo exacto. Según la model card, el ajuste eleva la precisión de respuesta verificable del 42,78 % al 69,72 % en un conjunto no visto de 360 ejemplos, y la pureza de razonamiento en indonesio del 0,00 % al 99,44 %.

La relevancia actual reside en que ofrece un artefacto listo para desplegar en local (un GGUF Q4_K_M de 4,68 GB más un adaptador LoRA en F16 de 166,5 MB), con un flujo de un solo comando en Ollama. No obstante, el repositorio tiene cero descargas y cero likes en el momento de la consulta, y el campo de idiomas aparece como no disponible en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B); no se detalla en la model card |
| Parametros totales | 87.293.952 según safetensors del repo; la nomenclatura del modelo indica 8B (dato no coherente, ver limitaciones) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF standalone fusionado) y F16 (adaptador LoRA en GGUF) |
| Idiomas soportados | indonesio (según tags y model card); lista oficial de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp release b13097); el modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer decoder-only de la familia Qwen3, y se especializa mediante un adaptador LoRA (ridloabelian/nusaedu-qwen3-8b-lora) entrenado para el dominio educativo indonesio. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; únicamente documenta el proceso de conversión a GGUF con llama.cpp release b13097 y la fusión del adaptador en el fichero Q4_K_M.

La innovación destacable no está en la arquitectura, sino en el objetivo del ajuste: maximizar la precisión de respuestas verificables y la pureza del razonamiento en indonesio, además de mejorar la abstención ante preguntas sin respuesta. La evaluación reportada se realizó sobre un conjunto no visto de 360 ejemplos, con un subconjunto específico de 60 ejemplos para medir la abstención.

## Capacidades

- Generación de texto en indonesio con razonamiento orientado a contextos educativos.
- Respuestas de tipo exacto y verificable, con una precisión reportada del 69,72 % en el conjunto de evaluación no visto.
- Razonamiento en indonesio con una pureza reportada del 99,44 %, lo que reduce la mezcla con inglés.
- Abstención calibrada: 76,67 % de acierto al declinar responder en 60 casos diseñados para ello.
- Compatibilidad con llama.cpp y Ollama mediante el fichero GGUF y el Modelfile incluido.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible; el pipeline declarado es text-generation.

## Casos de uso

- Tutoría educativa en indonesio: el modelo puede mantener explicaciones paso a paso en indonesio gracias a su pureza de razonamiento del 99,44 %, lo que evita respuestas mezcladas con inglés en un aula donde el alumnado solo domina la lengua local.
- Generación de preguntas y ejercicios con respuesta verificable: su precisión del 69,72 % en respuestas exactas lo hace adecuado para producir ítems de evaluación con solución comprobable, por ejemplo en plataformas de práctica adaptativa.
- Despliegue local en centros educativos con hardware modesto: el GGUF Q4_K_M de 4,68 GB cabe en GPU de consumo y permite ejecutar el modelo con Ollama mediante un solo comando, sin depender de servicios en la nube.
- Filtrado y abstención en asistentes de consulta: la mejora en abstención (del 58,33 % al 76,67 %) resulta útil en sistemas de preguntas y respuestas donde es preferible no responder antes que inventar, como bases de conocimiento escolar.
- Evaluación comparativa de ajustes LoRA: el repositorio incluye tanto el modelo fusionado como el adaptador LoRA en F16 (166,5 MB), lo que permite reproducir la fusión, aplicar el adaptador sobre otras cuantizaciones o auditar el ajuste.
- Investigación sobre alineación lingüística: sirve como caso de estudio de cómo un ajuste LoRA sobre un modelo multilingüe puede desplazar la distribución de idioma del razonamiento hacia una lengua concreta, con métricas antes y después publicadas.
- Prototipado rápido con llama.cpp: el formato GGUF y la versión concreta de conversión (b13097) facilitan la integración en pipelines de inferencia en CPU o GPU sin conversión adicional.

## Benchmarks y rendimiento

| Metrica | Base (Qwen3-8B + LoRA sin ajustar, según model card) | NusaEdu-8B v1.0 | Conjunto |
|---|---:|---:|---|
| Exact Verifiable Answer Accuracy | 42,78 % | 69,72 % | n = 360 |
| Bahasa Indonesia Reasoning Purity | 0,00 % | 99,44 % | no disponible |
| Abstention Accuracy | 58,33 % | 76,67 % | n = 60 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantización Q4_K_M (fichero de 4,68 GB más overhead de contexto y caché KV); el adaptador LoRA F16 añade unos 0,2 GB si se aplica por separado.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para Q4_K_M; para mayor contexto o precisión, GPU de 16-24 GB (RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores (RTX 3060 Ti, RTX 4060, RTX 3070, RTX 4070 y superiores); también es viable en CPU con llama.cpp, aunque con menor throughput.
- Opciones de despliegue: Ollama (comando `ollama run hf.co/ridloabelian/nusaedu-qwen3-8b-gguf:Q4_K_M`), llama.cpp (release b13097 o posterior), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NusaEdu-8B v1.0 (GGUF) | 8B (nominal) | no disponible | Apache 2.0 | GGUF Q4_K_M, LoRA F16 | Ajuste LoRA para educación en indonesio; métricas propias publicadas |
| Qwen/Qwen3-8B | 8B | no disponible | Apache 2.0 | safetensors y GGUF | Modelo base multilingüe generalista; sin especialización educativa |
| Modelos indonesios de 7-8B (p. ej. variantes Sahabat-AI, Merak) | 7-8B | no disponible | variable | safetensors, GGUF | Especializados en indonesio; comparación directa no disponible en la información proporcionada |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los únicos datos numéricos publicados son las métricas internas del propio ajuste frente a su punto de partida.

## Limitaciones y advertencias

- Incoherencia en el recuento de parámetros: los metadatos de safetensors indican 87.293.952 parámetros, mientras que el nombre del modelo y el modelo base apuntan a 8.000 millones; conviene verificar el contenido real del repositorio antes de confiar en la cifra.
- El repositorio registra cero descargas y cero likes, y fue creado y actualizado el mismo día; no hay evidencia de uso en producción ni validación independiente de las métricas.
- Las métricas de la model card proceden del autor y no se han replicado de forma externa; el conjunto de evaluación (n = 360) es pequeño y específico del dominio.
- Riesgo de alucinación: aunque la abstención mejora hasta el 76,67 %, sigue habiendo un 23,33 % de fallo en los casos de abstención, por lo que no debe usarse como fuente de verdad sin verificación.
- El ajuste está orientado al indonesio; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior al del modelo base.
- La longitud de contexto no se especifica; no debe asumirse la del modelo base sin comprobación.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3-8B conviene revisar también las condiciones del modelo base y citar la autoría original.
- El campo de idiomas aparece como no disponible en los metadatos de Hugging Face, lo que dificulta el filtrado automático y la trazabilidad.
- La conversión se realizó con una versión concreta de llama.cpp (b13097); versiones muy anteriores podrían no cargar el GGUF correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaedu-qwen3-8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusaedu-qwen3-8b-lora
- Repositorio llama.cpp (conversión GGUF): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
