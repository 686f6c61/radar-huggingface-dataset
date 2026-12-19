# SDLC-Corp/SDLC-Forge-0.6B

## Resumen

SDLC-Forge-0.6B es un modelo de lenguaje de 0,6 mil millones de parámetros desarrollado por SDLC Corp, especializado en ingeniería de IA y desarrollo de software. Se trata de un fine-tune mediante LoRA de Qwen3-0.6B, entrenado con respuestas generadas por DeepSeek-V3 seleccionadas del dataset nebius/DeepSeek-V3-Infinity-Instruct-0625. El modelo cubre temas como integración de LLM, RAG, fine-tuning, MLOps, APIs backend, DevOps, seguridad y agentes de IA, en lugar de conversación generalista.

Su relevancia radica en ofrecer un asistente técnico ligero (596 millones de parámetros, licencia Apache-2.0) que puede ejecutarse en CPU de portátil o GPU de consumo, con builds GGUF para Ollama, LM Studio y llama.cpp, además de compatibilidad con vLLM y transformers. Es una vista previa de la familia SDLC-Forge; el autor ha anunciado un futuro SDLC-Forge-8B. El modelo está orientado a respuestas directas (sin modo de razonamiento explícito) y solo soporta inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (base Qwen3-0.6B) |
| Parámetros totales | 596.049.920 (0,6B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; longitud de entrenamiento 1024 tokens (el modelo base soporta entradas más largas) |
| Tipos de cuantización | GGUF (builds publicados en SDLC-Corp/SDLC-Forge-0.6B-GGUF, p. ej. Q8_0); otras cuantizaciones no especificadas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF para llama.cpp/Ollama/LM Studio |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer causal decoder-only con modo de razonamiento opcional en el modelo base. El fine-tune se realizó con LoRA (rango 16, alpha 32, aplicado a todas las capas lineales), tasa de aprendizaje 0,0002 con schedule coseno y 3% de warmup, batch efectivo de 8, longitud máxima de secuencia de 1024 tokens. El entrenamiento se detuvo de forma temprana en el paso 25 de 64 (aproximadamente 200 de las 502 conversaciones), con pérdida en held-out de 1,435 y precisión de token del 67,7%. Todo el entrenamiento se ejecutó en una CPU Intel Core i5-13420H (8 núcleos), sin GPU.

Los datos de entrenamiento consisten en 502 conversaciones con respuestas escritas por DeepSeek-V3, filtradas del dataset nebius/DeepSeek-V3-Infinity-Instruct-0625 (CC-BY-4.0). El filtrado exigió que tanto pregunta como respuesta correspondieran a temas de IA e ingeniería de software, solo en inglés, deduplicadas y comprobadas contra SDLC-Bench para evitar contaminación. Se añadieron 16 ejemplos cortos para enseñar al modelo a presentarse correctamente. Los temas cubiertos incluyen integración de LLM, machine learning clásico, deep learning, cloud y DevOps, APIs backend, fine-tuning y Hugging Face, seguridad, RAG y búsqueda vectorial, NLP y voz, frontend, visión por computador, ingeniería de datos, MLOps, proceso SDLC y testing, arquitectura de software y agentes de IA. El modelo fue entrenado con respuestas directas, por lo que se recomienda desactivar el modo de razonamiento del modelo base (etiquetas think) mediante `enable_thinking=False` o el sufijo `/no_think`.

## Capacidades

- Generación de texto técnico en inglés sobre ingeniería de IA y software: integración de LLM, RAG, fine-tuning, MLOps, DevOps, APIs backend, seguridad y arquitectura.
- Generación y explicación de código en el contexto de esos temas (estilo heredado de las respuestas de DeepSeek-V3).
- Conversación multi-turno con plantilla de chat (chat template de Qwen3).
- Respuestas directas sin cadena de razonamiento visible (modo thinking del base desactivado por recomendación del autor).
- Capacidad de presentarse de forma controlada (16 ejemplos específicos de auto-presentación).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni otras modalidades.
- Capacidades multilingües limitadas al inglés; no se declara soporte de otros idiomas.

## Casos de uso

- Asistente técnico en documentación de proyectos: el modelo puede responder preguntas frecuentes sobre integración de LLM, RAG o fine-tuning en inglés, con respuestas directas y concisas, adecuado para incrustar en portales de documentación o wikis internas.
- Generación de ejemplos de código en pipelines de desarrollo: puede producir snippets de APIs backend, scripts de MLOps o configuraciones de despliegue en inglés, útil como autocompletado o borrador en editores y revisiones.
- Chatbot de soporte para equipos de ingeniería: al ejecutarse en CPU o GPU de consumo y con plantilla conversacional, sirve para asistentes internos que resuelven dudas sobre cloud, DevOps o testing sin depender de APIs externas.
- Prototipado rápido de asistentes técnicos: gracias a su tamaño (596M parámetros) y a la licencia Apache-2.0, permite experimentar con fine-tunes adicionales o evaluar prompts en local antes de escalar a modelos mayores.
- Despliegue en entornos con recursos limitados: con builds GGUF y Ollama (`ollama run hf.co/SDLC-Corp/SDLC-Forge-0.6B-GGUF:Q8_0`) puede ejecutarse en portátiles sin GPU para tareas de consulta técnica offline.
- Servidor compatible con OpenAI: mediante `vllm serve SDLC-Corp/SDLC-Forge-0.6B` se expone una API compatible con OpenAI, lo que facilita integrarlo en herramientas existentes que ya consumen ese formato.
- Educación y formación en ingeniería de IA: puede usarse como modelo de demostración para explicar conceptos de RAG, fine-tuning o MLOps en inglés, con la ventaja de ser pequeño y auditable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados en SDLC-Bench están "coming soon" y solo reporta métricas de entrenamiento: pérdida en held-out de 1,435 y precisión de token del 67,7% en el paso 25 de 64.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en fp16/bf16 (tamaño del repo), alrededor de 0,6-0,7 GB en cuantización Q8_0 y menos en cuantizaciones menores (no se publican builds específicos más allá de GGUF).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GPUs de consumo como RTX 3060, RTX 4060 o superiores. También puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo; también en CPU de portátil (el propio autor entrenó en un i5-13420H).
- Opciones de despliegue: transformers, vLLM (`vllm serve`), llama.cpp, Ollama, LM Studio, text-generation-inference (tag `text-generation-inference` en el Hub) y endpoints compatibles con OpenAI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDLC-Forge-0.6B | 0,6B | No disponible (entrenado a 1024) | Ingeniería de IA y software, inglés | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3-0.6B (base) | 0,6B | No disponible en esta ficha | Modelo generalista multilingüe con modo thinking | Apache-2.0 | Hugging Face |
| DeepSeek-V3 (profesor) | Muy superior (MoE de gran escala) | No disponible en esta ficha | Modelo frontera generalista | No disponible en esta ficha | Hugging Face |

La comparación directa con alternativas del mismo tamaño y enfoque específico de ingeniería de IA no está disponible en la información proporcionada. Frente a su base Qwen3-0.6B, SDLC-Forge-0.6B sacrifica multilingüismo y modo de razonamiento a cambio de especialización en temas técnicos de IA y software en inglés.

## Limitaciones y advertencias

- Entrenado solo en inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Entrenamiento muy limitado: solo 502 conversaciones y parada temprana en el paso 25 de 64 (unos 200 ejemplos vistos), lo que puede provocar sobreajuste a esos temas y escasa generalización fuera de ellos.
- Riesgo de alucinación en detalles técnicos concretos (versiones de librerías, APIs, configuraciones) por el tamaño reducido del modelo y la naturaleza destilada de los datos.
- Modo thinking del modelo base desactivado por recomendación; si se activa, el comportamiento puede degradarse porque el fine-tune se hizo con respuestas directas.
- Longitud de entrenamiento de 1024 tokens; aunque el base soporta contextos mayores, el fine-tune no fue entrenado para ellos, por lo que el rendimiento en contextos largos es incierto.
- Licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento provienen de nebius/DeepSeek-V3-Infinity-Instruct-0625 (CC-BY-4.0), por lo que conviene revisar las obligaciones de atribución de ese dataset.
- Es una vista previa ("lightweight preview") de la familia SDLC-Forge; el autor planea un SDLC-Forge-8B, por lo que este modelo puede quedar obsoleto.
- Sin benchmarks publicados todavía (SDLC-Bench "coming soon"), lo que impide validar su rendimiento frente a alternativas.
- No se documenta soporte de tool calling, agentes ni multimodalidad; no debe asumirse su disponibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SDLC-Corp/SDLC-Forge-0.6B
- Builds GGUF: https://huggingface.co/SDLC-Corp/SDLC-Forge-0.6B-GGUF
- Benchmark SDLC-Bench: https://huggingface.co/datasets/SDLC-Corp/SDLC-Bench
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo profesor DeepSeek-V3: https://huggingface.co/deepseek-ai/DeepSeek-V3
- Dataset de entrenamiento: https://huggingface.co/datasets/nebius/DeepSeek-V3-Infinity-Instruct-0625
- Web del desarrollador: https://sdlccorp.com
