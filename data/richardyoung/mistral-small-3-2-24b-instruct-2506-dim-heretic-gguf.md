# richardyoung/Mistral-Small-3.2-24B-Instruct-2506-DiM-heretic-GGUF

## Resumen

Este repositorio contiene una cuantización en formato GGUF del modelo Mistral-Small-3.2-24B-Instruct-2506-DiM-heretic, un derivado de la familia Mistral Small 3.2 de 24 mil millones de parámetros que ha sido sometido a un proceso de "abliteration" (eliminación de rechazos o *heretic*) y posteriormente cuantizado con imatrix para su uso en llama.cpp y Ollama. El autor de esta conversión es richardyoung, que publica el resultado bajo licencia Apache 2.0 y con acceso restringido en Hugging Face.

El modelo base subyacente es Mistral Small 3.2 24B Instruct (versión de junio de 2025), un transformer denso de aproximadamente 23.570 millones de parámetros entrenado por Mistral AI. La variante "DiM-heretic" modifica el comportamiento de alineación del modelo original para reducir las negativas a responder, lo que lo orienta a investigación sobre seguridad y análisis de sesgos más que a despliegues comerciales convencionales.

La relevancia de esta ficha radica en que combina tres capas de transformación (abliteration, cuantización GGUF e imatrix) sobre un modelo instructivo de tamaño medio, lo que permite ejecutarlo en hardware de consumo con pérdida de calidad controlada. No obstante, al tratarse de un derivado no oficial, carece de garantías de calidad, evaluación formal o soporte por parte de Mistral AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral Small 3.2) |
| Parametros totales | 23.572.403.200 (23,57 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral Small 3.2 soporta 128k tokens, dato no confirmado para este derivado) |
| Tipos de cuantizacion | GGUF (variantes tipicas de llama.cpp: Q2_K a Q8_0, segun repo; no se detalla la lista exacta) |
| Idiomas soportados | en (segun metadatos del repo) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer denso decoder-only de la familia Mistral Small 3.2, con 23,57 mil millones de parámetros. El modelo original fue entrenado por Mistral AI con un pipeline de preentrenamiento seguido de ajuste supervisado y optimización por preferencias (DPO/RLHF), orientado a instrucciones y conversación. Sobre esa base, el autor aplicó una técnica de "abliteration" (denominada "heretic" en el nombre) que consiste en identificar y modificar las direcciones de activación asociadas al comportamiento de rechazo, de forma análoga a trabajos previos como *Refusal in LLMs is mediated by a single direction*.

Posteriormente, el modelo resultante se cuantizó a GGUF usando matrices de importancia (imatrix), una técnica que calibra los pesos de cuantización con un corpus representativo para reducir la degradación en precisiones bajas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni los hiperparámetros del proceso de abliteration en la información proporcionada. Tampoco se documentan innovaciones arquitectónicas adicionales (atención lineal, decodificación especulativa, etc.) más allá de las propias del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento general e instrucciones complejas, heredado del modelo instructivo base.
- Generación de código y resolución de problemas técnicos (capacidad del modelo base, no evaluada en este derivado).
- Matemáticas y razonamiento lógico de nivel medio-alto (capacidad del modelo base).
- Comportamiento "uncensored": responde a peticiones que el modelo original rechazaría, por efecto de la abliteration.
- Soporte de plantillas de chat conversacionales en formato GGUF (compatible con llama.cpp y Ollama).
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en los metadatos del repo.
- Capacidades multilingües limitadas según metadatos (solo "en" declarado), aunque el modelo base Mistral Small 3.2 soporta varios idiomas.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteration afecta a la tasa de rechazos y a la calidad de las respuestas, comparándolo con el modelo original en experimentos controlados.
- Análisis de sesgos y robustez: sirve para generar respuestas a prompts sensibles en entornos de laboratorio y medir la deriva respecto al modelo alineado.
- Despliegue local en estaciones de trabajo: al estar en GGUF, se puede ejecutar con llama.cpp u Ollama en equipos con GPU de consumo, útil para prototipos offline sin dependencia de la nube.
- Evaluación de cuantizaciones: el repo permite comparar variantes GGUF con y sin imatrix frente al modelo en fp16 para medir la pérdida de calidad por cuantización.
- Generación de texto creativo sin filtros: escritura de ficción, guiones o contenido que el modelo original rechazaría por sus políticas de seguridad.
- Red teaming de sistemas: uso como generador adversarial para probar clasificadores de contenido y filtros de moderación en pipelines de producción.
- Docencia e investigación académica: estudio de las técnicas de abliteration e imatrix sobre un modelo de 24B como caso práctico reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según cuantización GGUF):
  - Q4_K_M: ~14-15 GB.
  - Q5_K_M: ~17-18 GB.
  - Q6_K: ~20 GB.
  - Q8_0: ~25-26 GB.
  - FP16: ~47 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4-Q6; A100 40/80 GB o H100 para FP16 y Q8.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantizaciones Q4-Q6; en GPUs de 16 GB solo con Q3 o inferiores, con degradación notable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; no se garantiza soporte en vLLM o TGI al ser un GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán de la GPU y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Mistral-Small-3.2-24B-heretic GGUF) | 23,57 B | no disponible | Apache 2.0 | GGUF, acceso restringido | Derivado no oficial con abliteration |
| Mistral Small 3.2 24B Instruct (original) | 23,57 B | 128k (segun modelo base) | Apache 2.0 | Safetensors, acceso abierto | Modelo alineado oficial de Mistral AI |
| Qwen2.5-32B-Instruct | 32,5 B | 128k | Apache 2.0 | Safetensors, GGUF | Alternativa densa de mayor tamaño |
| Gemma 3 27B Instruct | 27 B | 128k | Gemma license | Safetensors, GGUF | Restricciones de uso comercial propias |

## Limitaciones y advertencias

- Modelo derivado no oficial: no ha sido validado por Mistral AI ni por un proceso de evaluación formal; la calidad puede degradarse respecto al original.
- La abliteration elimina salvaguardas: puede generar contenido dañino, sesgado o inexacto sin advertirlo; no apto para aplicaciones de cara al público sin moderación adicional.
- Riesgo elevado de alucinación, especialmente en cuantizaciones bajas (Q2/Q3) y en el modelo abliterado en general.
- Idiomas: metadatos declaran solo inglés; el rendimiento multilingüe no está garantizado.
- Licencia Apache 2.0 declarada en el repo, pero el modelo base y la cadena de derivados deben verificarse antes de uso comercial; el acceso está restringido (gated) y requiere aceptar condiciones.
- Contexto: no se confirma la ventana de 128k del modelo base en esta conversión GGUF; conviene validarla empíricamente.
- Sin soporte de tool calling documentado; no recomendable para pipelines de agentes sin pruebas previas.
- Repo con muy pocas descargas (158) y sin likes: baja validación comunitaria.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-DiM-heretic-GGUF
- Modelo base del derivado: https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-DiM-heretic
- Mistral Small 3.2 (modelo original de Mistral AI): https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
