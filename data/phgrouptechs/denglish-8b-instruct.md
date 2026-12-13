# phgrouptechs/Denglish-8B-Instruct

## Resumen

Denglish-8B-Instruct es un adaptador LoRA entrenado sobre `unsloth/llama-3-8b-Instruct` por el usuario phgrouptechs, orientado a tareas de tutoría lingüística: explicaciones en vietnamita de ejercicios de aprendizaje de inglés y alemán. No se trata de un checkpoint autónomo de 8B, sino de un adaptador PEFT que debe cargarse sobre el modelo base de Meta para funcionar. El repositorio incluye pesos en safetensors, un build GGUF (artefacto separado) y un manifiesto de entrenamiento con los splits utilizados.

El modelo hereda la arquitectura transformer decoder-only de Llama 3 8B, con 8.030.261.248 parámetros totales y una ventana de contexto de 8.192 tokens (la estándar de Llama 3 8B). Su relevancia es acotada: se trata de un ajuste fino de nicho con un conjunto de entrenamiento muy reducido (384 ejemplos de entrenamiento y 43 de evaluación), lo que limita su generalización y lo hace adecuado solo para prototipado o experimentación controlada.

La licencia es la Llama 3 de Meta, lo que impone restricciones de uso comercial y obligaciones de atribución. El adaptador declara soporte para vietnamita, inglés y alemán, aunque la calidad fuera del ámbito de tutoría vietnamita-inglés/alemán no está validada por benchmarks públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), adaptador LoRA sobre `unsloth/llama-3-8b-Instruct` |
| Parametros totales | 8.030.261.248 (modelo base); el adaptador LoRA añade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (heredada de Llama 3 8B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; existe build GGUF como artefacto separado |
| Idiomas soportados | vietnamita (vi), ingles (en), aleman (de) |
| Licencia | Llama 3 (Meta Llama 3 license) |
| Formato de pesos | safetensors (PEFT/LoRA), GGUF (build separado) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3 8B Instruct, un transformer decoder-only con atención multi-cabeza agrupada (GQA), RoPE y activación SwiGLU, entrenado originalmente por Meta con aproximadamente 15 billones de tokens. El ajuste fino se realizó mediante LoRA (Low-Rank Adaptation) usando la librería PEFT, con el modelo base cargado a través de la versión de Unsloth. No se especifican en la información disponible el rango del adaptador, el alpha, el learning rate ni el número de épocas.

Los datos de entrenamiento consisten en 384 ejemplos para el split de entrenamiento y 43 para evaluación, centrados en explicaciones en vietnamita de tareas de aprendizaje de inglés y alemán. No se documenta la composición del dataset, si hubo RLHF/DPO ni técnicas de alineación adicionales. El autor advierte explícitamente que los tamaños de split no constituyen un benchmark de calidad. El repositorio incluye un `training_manifest.json` con el modelo base y los splits registrados, aunque su contenido no se detalla en la información proporcionada.

## Capacidades

- Generación de texto conversacional en vietnamita, inglés y alemán, orientada a explicaciones didácticas.
- Tutoría lingüística: explicación de tareas de aprendizaje de inglés y alemán con respuestas en vietnamita.
- Generación de correcciones textuales (con advertencia del autor de que requieren revisión humana).
- Soporte de plantilla de chat del tokenizador base de Llama 3 Instruct.
- No soporta visión, OCR, reconocimiento de voz, síntesis de voz ni puntuación de pronunciación; el autor indica que estas funciones requieren componentes separados.
- Soporte de tool calling / function calling: no documentado en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo thinking explícito: no disponible.

## Casos de uso

- Prototipado de un tutor de idiomas vietnamita-inglés/alemán: el adaptador puede generar explicaciones en vietnamita de ejercicios de gramática o vocabulario, útil para validar la viabilidad de un producto antes de invertir en un modelo mayor o en datos adicionales.
- Asistente de refuerzo escolar en Vietnam: integrado en una aplicación educativa, puede responder dudas sobre tareas de inglés y alemán con explicaciones en la lengua materna del estudiante, aprovechando los 8.192 tokens de contexto para conversaciones multi-turno.
- Generación de material didáctico de bajo riesgo: borradores de explicaciones gramaticales o ejemplos de frases que un profesor revisa antes de publicar, dado que el autor advierte que las correcciones generadas necesitan revisión.
- Evaluación interna de adaptadores LoRA: como caso de estudio de fine-tuning con datasets pequeños (384 ejemplos), sirve para comparar metodologías de ajuste sobre Llama 3 8B en entornos de investigación.
- Chatbot de práctica escrita: conversación textual en inglés o alemán con retroalimentación en vietnamita, sin componentes de audio, adecuado para práctica de lectura y escritura.
- Despliegue ligero en entornos con recursos limitados: al ser un adaptador LoRA sobre un 8B cuantizable, puede servirse con llama.cpp u Ollama usando el build GGUF, reduciendo el coste frente a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base Llama 3 8B: aproximadamente 16 GB en FP16; en torno a 8-10 GB en cuantización de 8 bits; aproximadamente 5-6 GB en cuantización de 4 bits (Q4_K_M).
- El adaptador LoRA añade una sobrecarga mínima de memoria (típicamente decenas o pocos cientos de MB, no especificado).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto completo; RTX 4090 (24 GB) para FP16 o 8 bits; RTX 3090/4080 (16-24 GB) para 8 bits; RTX 3060 12 GB o superiores para 4 bits.
- Cabe en GPU de consumo: sí, en cuantización 4 bits en GPUs con 6 GB o más; en FP16 requiere al menos 16 GB.
- Opciones de despliegue: transformers + PEFT (carga del adaptador), llama.cpp u Ollama mediante el build GGUF, vLLM con soporte de adaptadores LoRA, TGI con LoRA.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Denglish-8B-Instruct (este) | 8B base + LoRA | 8.192 | Llama 3 | safetensors, GGUF | Adaptador de nicho, dataset de 384 ejemplos |
| Llama 3 8B Instruct (base) | 8B | 8.192 | Llama 3 | safetensors, GGUF | Modelo generalista de Meta, sin especialización en tutoría |
| Adaptadores de tutoría de idiomas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de referencias públicas verificables en la información proporcionada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este adaptador con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un checkpoint autónomo: requiere cargar `unsloth/llama-3-8b-Instruct` y aplicar el LoRA con PEFT; el acceso al modelo base está sujeto a la licencia de Meta.
- Dataset de entrenamiento muy reducido (384 ejemplos de entrenamiento, 43 de evaluación), lo que implica riesgo elevado de sobreajuste y generalización limitada; el propio autor advierte que estos tamaños no son un benchmark de calidad.
- Sin capacidades multimodales: no procesa imágenes, audio ni pronunciación; cualquier función de OCR, ASR, TTS o puntuación de pronunciación requiere componentes externos.
- Riesgo de alucinación en correcciones lingüísticas y puntuaciones: el autor recomienda revisión humana, especialmente en escritura manual, acentos y evaluaciones de alto impacto.
- Idiomas limitados a vietnamita, inglés y alemán; el rendimiento fuera de ese ámbito no está validado.
- Licencia Llama 3: restricciones de uso comercial, obligaciones de atribución y cláusulas de uso aceptable de Meta que deben revisarse antes de un despliegue en producción.
- Sin datos públicos de benchmarks, por lo que no es posible verificar su calidad frente a alternativas.
- El build GGUF, si se publica, es un artefacto separado y puede no estar sincronizado con la versión actual del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/phgrouptechs/Denglish-8B-Instruct
- Modelo base: https://huggingface.co/unsloth/llama-3-8b-Instruct
- Licencia Llama 3: https://llama.meta.com/llama3/license/
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio Unsloth: https://github.com/unslothai/unsloth
