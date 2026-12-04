# poordev/thai-gemma4-e2b-chat-uncensored

## Resumen

Thai-Gemma4-E2B-Chat-Uncensored es un modelo de conversación en tailandés derivado de google/gemma-4-E2B-it mediante QLoRA SFT sobre 24.229 conversaciones en tailandés, seguido de un proceso de abliteration para eliminar los rechazos y de una poda estructural que retira las torres de visión y audio, dejando el modelo en modo solo texto. Lo desarrolla el usuario poordev y se publica con licencia CC-BY-SA 4.0 sobre los pesos, manteniendo la base Apache 2.0.

El modelo conserva la arquitectura Gemma 4 E-Series con PLE (Per-Layer Embeddings), 35 capas y dimensión oculta 1536, con un vocabulario de 262.144 tokens y una ventana de contexto de 128K tokens. El objetivo declarado es ofrecer un chatbot tailandés natural y sin filtros que funcione con velocidad razonable en CPU mediante cuantización GGUF Q4_K_M, con un rendimiento medido de aproximadamente 14,5 tokens por segundo en generación sobre un i5-12400F con 6 hilos.

Es relevante para quienes necesitan un modelo conversacional específico para tailandés, ligero y desplegable en hardware de consumo, con la particularidad de que el modo thinking debe desactivarse explícitamente en la plantilla de chat para obtener respuestas directas en lugar de trazas de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 E-Series (PLE, 35 capas, hidden 1536) |
| Parametros totales | 4.647.450.147 (safetensors publicados); 3,22B en texto puro según la model card |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | QLoRA 4-bit NF4 (entrenamiento); GGUF Q4_K_M publicado |
| Idiomas soportados | th, en |
| Licencia | CC-BY-SA 4.0 (pesos); Apache 2.0 (base) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer de la familia Gemma 4 E-Series con Per-Layer Embeddings, 35 capas y dimensión oculta 1536. La adaptación se realizó con QLoRA de rango 16 y alpha 32 sobre las proyecciones q/k/v/o y gate/up/down, con batch efectivo de 15 (3 × grad-accum 5), longitud máxima de 768 tokens, optimizador AdamW fused, learning rate 1e-4 con decaimiento coseno, cómputo en bf16 y TF32. El entrenamiento se ejecutó en una única RTX 3060 de 12 GB durante 1.616 pasos (una época) en 110 minutos, alcanzando una pérdida final de 1,284 y una precisión de token aproximada del 72%.

El corpus de entrenamiento consta de 24.229 conversaciones: 13.126 de PyThaiNLP Han Instruction, unas 9.847 del subconjunto de chat tailandés de Typhoon-S, unas 2.000 de SEACrowd SEADialogues Thai para multi-turno casual y 159 de OASST2 Thai. El 70% de las muestras incluyen un system prompt que fuerza el tailandés (cuatro variantes), y se filtraron rechazos, contenido en chino y duplicados. La fase de abliteration calculó una dirección de rechazo a partir de 40 pares de prompts tailandeses (dañinos/inocuos) y ortogonalizó las proyecciones o_proj y down_proj en las capas 10 a 17 con fuerza 0,6, fusionando 205 matrices LoRA y editando 16 matrices de pesos. Además se eliminaron físicamente las torres de visión y audio del modelo.

## Capacidades

- Generación de texto conversacional en tailandés natural, con soporte secundario de inglés.
- Conversaciones multi-turno con contexto largo gracias a la ventana de 128K tokens.
- Modo thinking integrado en la plantilla de chat, que debe desactivarse para obtener respuestas directas.
- Comportamiento uncensored tras la abliteration, sin rechazos aprendidos en las capas 10 a 17.
- Respuesta forzada en tailandés cuando se usa el system prompt adecuado.
- Inferencia solo texto: no hay capacidades de visión ni audio, ya que las torres fueron eliminadas del modelo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Chatbot de atención al cliente en tailandés: el modelo mantiene conversaciones multi-turno con contexto de hasta 128K tokens y responde de forma natural en tailandés, adecuado para soporte de primer nivel en mercados tailandeses.
- Asistente conversacional en CPU: con el GGUF Q4_K_M de 3,2 GB y unos 14,5 tok/s en un i5-12400F, permite desplegar un chatbot local en equipos sin GPU dedicada.
- Generación de diálogos sintéticos en tailandés: su naturaleza uncensored y su entrenamiento en chit-chat lo hacen útil para aumentar corpus conversacionales, con revisión posterior obligatoria.
- Prototipado rápido de aplicaciones de chat: la integración con transformers y llama.cpp permite iterar con plantillas de chat y system prompts en pocas líneas de código.
- Investigación sobre abliteration y alineación: el repositorio incluye el adaptador LoRA de etapa, los scripts de entrenamiento y los ficheros de sesgo de logits, lo que facilita reproducir y estudiar el proceso.
- Filtrado y moderación previa en pipelines tailandeses: puede emplearse como generador de respuestas candidatas que luego pasan por un clasificador de seguridad, dado que el propio modelo no rechaza contenido.
- Experimentación con control de idioma: los ficheros cjk_token_ids.json y llama_logit_bias.json permiten imponer un veto duro al chino si se necesita forzar la salida en tailandés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento (pérdida final 1,284, precisión de token ~72%) y de inferencia en CPU (Q4_K_M, ~14,5 tok/s de generación y ~180 tok/s de prompt en un i5-12400F con 6 hilos).

## Requisitos de hardware

- VRAM estimada en bf16: alrededor de 9,3 GB para los 4.647 millones de parámetros publicados; la model card indica ~9 GB de VRAM en entrenamiento con cuantización 4-bit.
- GGUF Q4_K_M: 3,2 GB de fichero, ejecutable íntegramente en CPU.
- GPU recomendadas: RTX 3060 12 GB o superior para bf16; A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 10-12 GB o más en bf16, y en cualquier equipo con suficiente RAM para el GGUF.
- Opciones de despliegue: llama.cpp (llama-cli), transformers con AutoModelForCausalLM, y cualquier runtime compatible con GGUF.
- Latencia y throughput: ~14,5 tok/s de generación y ~180 tok/s de prompt en i5-12400F con 6 hilos y Q4_K_M; sin datos para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Thai-Gemma4-E2B-Chat-Uncensored | 4,65B publicados / 3,22B texto | 128K | th, en | CC-BY-SA 4.0 | Uncensored, solo texto, GGUF para CPU |
| google/gemma-4-E2B-it (base) | 5,1B multimodal | 128K | multilingüe | Apache 2.0 | Multimodal, con rechazos, sin ajuste tailandés |
| Typhoon-S (SCB 10X) | no disponible | no disponible | th, en | no disponible | Modelo tailandés usado como fuente de datos |
| Qwen (familia) | no disponible | no disponible | multilingüe | no disponible | Referenciado en créditos como origen de la arquitectura |

No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Con 3,22B parámetros efectivos (~2,3B de activación), el conocimiento especializado es limitado y el modelo está orientado a conversación, no a tareas de conocimiento profundo.
- El modo thinking debe desactivarse mediante template kwargs; de lo contrario el modelo devuelve trazas de razonamiento en lugar de la respuesta.
- No soporta visión ni audio: las torres fueron eliminadas del modelo, no solo desactivadas.
- Es uncensored por diseño; su uso debe ajustarse a la legislación aplicable y requiere moderación externa en producción.
- Riesgo de alucinación inherente a un modelo pequeño ajustado por SFT; no se reportan evaluaciones de fidelidad factual.
- El filtrado de idioma depende del system prompt; sin él puede producir respuestas en inglés o mezclar idiomas.
- La licencia CC-BY-SA 4.0 sobre los pesos impone compartir-al-igual las obras derivadas; conviene revisar las condiciones para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del rendimiento declarado.
- Los parámetros publicados en safetensors (4.647 millones) no coinciden con los 3,22B declarados en la model card para texto puro; conviene verificar el contenido real del repositorio antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/poordev/thai-gemma4-e2b-chat-uncensored
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- PyThaiNLP Han Instruction: no disponible
- Typhoon-S (SCB 10X): no disponible
- SEACrowd SEADialogues: no disponible
- OASST2 (OpenAssistant): no disponible
