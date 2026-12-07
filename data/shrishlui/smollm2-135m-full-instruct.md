# ShrishLui/smollm2-135m-full-instruct

## Resumen

Smollm2-135m-full-instruct es un ajuste fino del modelo SmolLM2-135M, un transformer decoder-only de 134,5 millones de parámetros desarrollado originalmente por Hugging Face. Este repositorio concreto, publicado por el usuario ShrishLui, contiene una versión afinada para instrucciones ("full-instruct") del modelo base, distribuida en formato safetensors con arquitectura llama. El modelo resuelve tareas de generación de texto ligera y experimentación con modelos de muy bajo coste computacional, pensado para entornos con recursos limitados.

La relevancia de este tipo de modelos radica en su huella mínima: con unos 135 millones de parámetros, puede ejecutarse en CPU, en GPUs de gama de entrada o incluso en dispositivos móviles y embebidos, lo que lo hace útil para prototipado rápido, clasificación de texto, generación asistida y pipelines de bajo consumo. No obstante, conviene señalar que este repositorio concreto no publica model card, licencia, idiomas ni resultados de evaluación, por lo que la información disponible es muy limitada.

El modelo se apoya en la familia SmolLM2 de Hugging Face, que en su versión oficial de 135M emplea una arquitectura transformer con atención de múltiples cabezas y una ventana de contexto de 8.192 tokens. Este ajuste fino concreto no documenta desviaciones respecto a esas especificaciones base, por lo que los datos de arquitectura y contexto se atribuyen al modelo original y no a una verificación directa del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia SmolLM2, formato llama) |
| Parametros totales | 134.515.008 (134,5 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en el repositorio; el modelo base SmolLM2-135M soporta 8.192 tokens |
| Tipos de cuantizacion | No disponible en el repositorio; el modelo base admite cuantización a FP16, INT8 e INT4 mediante herramientas estándar (llama.cpp, GPTQ, AWQ) |
| Idiomas soportados | No disponible en el repositorio; el modelo base SmolLM2 está entrenado principalmente en inglés |
| Licencia | No disponible en el repositorio; el modelo base SmolLM2 se publica bajo Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base SmolLM2-135M es un transformer decoder-only con normalización RMSNorm, activación SwiGLU, embeddings rotatorios (RoPE) y atención multi-cabeza estándar. Hugging Face entrenó la familia SmolLM2 sobre un corpus de varios billones de tokens con una mezcla de datos web (FineWeb-Edu), código y matemáticas, aplicando fases de ajuste supervisado y optimización por preferencias (DPO) en las variantes instruct. La versión de 135M es la más pequeña de la familia, diseñada para inferencia en dispositivos con recursos muy limitados.

Este repositorio concreto, "smollm2-135m-full-instruct" de ShrishLui, no documenta el proceso de ajuste fino: no se especifica el dataset de instrucciones utilizado, el número de pasos, la técnica de alineación (SFT, DPO, RLHF) ni si se partió del checkpoint base o del instruct oficial. Tampoco se detalla ninguna innovación técnica adicional (decodificación especulativa, atención lineal, mezcla de expertos). Toda la información arquitectónica procede del modelo base de Hugging Face y debe tratarse como referencia, no como verificación del ajuste publicado.

## Capacidades

- Generación de texto autoregresiva en inglés (idioma principal del modelo base), con calidad limitada por el tamaño de 135M parámetros.
- Respuesta a instrucciones simples gracias al ajuste "instruct", aunque sin documentación sobre el formato de prompt esperado.
- Razonamiento básico y tareas de sentido común de baja complejidad.
- Generación de código muy sencilla y completado de fragmentos cortos, sin garantías de corrección en tareas complejas.
- Operaciones aritméticas simples y resolución de problemas de un solo paso.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo "thinking" ni etiquetas think.
- No se documenta capacidad de visión, audio ni multimodalidad.
- Capacidades multilingües no confirmadas; el modelo base está centrado en inglés.

## Casos de uso

- Prototipado rápido de pipelines de NLP: permite validar arquitecturas de generación de texto en local sin GPU dedicada, gracias a sus 135M de parámetros y su formato safetensors.
- Clasificación y etiquetado de texto ligero: puede usarse como base para fine-tuning en tareas de clasificación de reseñas, detección de spam o categorización de tickets, con coste de entrenamiento muy bajo.
- Generación de texto en dispositivos embebidos o móviles: su reducido tamaño permite desplegarlo en CPU o en GPUs integradas para asistentes de texto offline.
- Completado de texto y autocompletado en editores: adecuado para sugerencias cortas en entornos con latencia estricta y sin conexión.
- Experimentación académica y docencia: sirve como modelo de referencia para estudiar ajuste fino, cuantización y evaluación de modelos pequeños sin grandes infraestructuras.
- Filtrado y preprocesado en pipelines de datos: puede generar resúmenes breves o reformatear texto en etapas previas a modelos mayores, reduciendo coste computacional.
- Base para ajuste fino con LoRA: al ser un modelo pequeño, permite iterar rápidamente en experimentos de alineación con datasets propios en una sola GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones del ajuste fino, y no se dispone de datos verificados de MMLU, HumanEval, GSM8K ni otras métricas para esta versión concreta. El modelo base SmolLM2-135M-Instruct de Hugging Face sí publica resultados en su model card oficial, pero no se trasladan aquí al no poder confirmarse que este ajuste los reproduzca.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 270 MB de pesos (134,5M parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, menos de 1 GB.
- VRAM estimada en INT8: en torno a 135 MB de pesos; en INT4, unos 70 MB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, GTX 1660, e incluso en GPUs integradas y CPU.
- GPU recomendadas para producción de bajo coste: T4, L4 o RTX 4090 si se busca máxima velocidad; para uso personal, cualquier GPU con 2 GB o más.
- Opciones de despliegue: transformers (PyTorch), llama.cpp, Ollama (previa conversión a GGUF), vLLM y TGI (con configuración ligera). El repositorio solo incluye safetensors, por lo que para llama.cpp u Ollama habría que convertir los pesos.
- Latencia y throughput estimados: no disponibles para este repositorio concreto; en un modelo de este tamaño se espera un throughput alto en GPU (cientos de tokens por segundo) y decenas de tokens por segundo en CPU, aunque son estimaciones generales no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ShrishLui/smollm2-135m-full-instruct | 134,5 M | No disponible (base: 8.192) | No disponible | Hugging Face (22 descargas) |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135 M | 8.192 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens | Apache 2.0 | Hugging Face, vLLM, Ollama |
| TinyLlama-1.1B-Chat | 1,1 B | 2.048 tokens | Apache 2.0 | Hugging Face, llama.cpp, Ollama |

El modelo de este repositorio compite directamente con el SmolLM2-135M-Instruct oficial de Hugging Face, que ofrece documentación completa, licencia clara y evaluación publicada. Frente a Qwen2.5-0.5B o TinyLlama-1.1B, este ajuste pierde en capacidad y contexto, pero gana en huella de memoria y velocidad de inferencia.

## Limitaciones y advertencias

- Ausencia total de model card: no se documenta licencia, idiomas, dataset de entrenamiento ni formato de prompt, lo que impide verificar el uso comercial permitido.
- Riesgo elevado de alucinación: con 135M de parámetros, el modelo tiende a inventar datos y a perder coherencia en respuestas largas.
- Ventana de contexto limitada (8.192 tokens en el modelo base, no confirmado en este ajuste), insuficiente para documentos extensos.
- Sesgos del corpus de entrenamiento del modelo base (mayoritariamente web en inglés), con posible infrarrepresentación de otros idiomas y culturas.
- Calidad limitada en razonamiento complejo, matemáticas avanzadas y generación de código de producción.
- Sin garantías de soporte de tool calling, agentes ni modos de razonamiento extendido.
- Repositorio con muy poca tracción (22 descargas, 0 likes) y actualizado por última vez en diciembre de 2026; no hay evidencia de mantenimiento.
- Para producción, se recomienda usar el SmolLM2-135M-Instruct oficial de Hugging Face, con licencia Apache 2.0 y documentación completa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ShrishLui/smollm2-135m-full-instruct
- Modelo base oficial SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Familia SmolLM2 de Hugging Face: https://huggingface.co/HuggingFaceTB
- Paper SmolLM2 (arXiv): https://arxiv.org/abs/2502.02737
- Blog de Hugging Face sobre SmolLM2: https://huggingface.co/blog/smollm2
- Repositorio llama.cpp para conversión a GGUF: https://github.com/ggerganov/llama.cpp
