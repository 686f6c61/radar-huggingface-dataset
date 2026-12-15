# TokenAI-zer/Qwen4-35B-A3B-Sharp-oQ4-mtp

## Resumen

Qwen4-35B-A3B-Sharp-oQ4-mtp es una cuantización en 4 bits del modelo Qwen4-35B-A3B de la familia Qwen, empaquetada en formato MLX para Apple Silicon por el usuario TokenAI-zer. No es un ajuste fino: los pesos son los originales de Qwen, cuantizados con el esquema oQ4 de oMLX (grupo por defecto de 64) a partir de la revisión BF16, e incluye la cabeza MTP (multi-token prediction) actualizada por Qwen el 7 de diciembre de 2026 para decodificación especulativa.

El modelo añade una plantilla de chat "Sharp" (procedente de Sharp Qwen4 de peculiar-ragdoll) que introduce una instrucción breve para que el modelo responda de forma concisa, sin preámbulos ni relleno. Según las mediciones del autor, esto reduce el tiempo de finalización un 47% y los tokens de razonamiento un 55% en preguntas cotidianas, con un interruptor `terse` que permite desactivarlo. La arquitectura subyacente es un MoE multimodal (Qwen4MoeForConditionalGeneration) con 40 capas, hidden size 2048, 256 expertos enrutados con top-8 más un experto compartido, y una ventana de contexto declarada de 1.048.576 tokens.

Es relevante porque ofrece una vía práctica de ejecutar un modelo MoE de gran tamaño con visión y decodificación especulativa en equipos Apple Silicon, con un checkpoint de 32,80 GiB (35,22 GB) repartido en 7 ficheros safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE multimodal; 40 capas: Gated DeltaNet y Qwen Sparse Attention en proporción 3:1; hidden size 2048) |
| Parámetros totales | 56,823B lógicos en el checkpoint (35,038B en el modelo de lenguaje, 20,480B en la tabla de embeddings n-gram, 0,859B en la cabeza MTP, 0,447B en el codificador de visión) |
| Parámetros activos | No disponible (el nombre indica A3B, pero no se detalla el recuento exacto de parámetros activos) |
| Longitud de contexto | 1.048.576 tokens en la configuración; el contexto usable depende de la memoria disponible |
| Tipos de cuantización | oMLX oQ4 (Affine 4-bit grupo 64, Affine 4-bit grupo 32, Affine 8-bit grupo 64, Affine 6-bit grupo 64, Affine 8-bit grupo 128, BF16 para el codificador de visión); 4,958 bits/peso efectivos en el conjunto del checkpoint |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (7 ficheros, 32,80 GiB / 35,22 GB); no es GGUF ni PyTorch |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas que combinan Gated DeltaNet y Qwen Sparse Attention en una proporción 3:1, con un tamaño oculto de 2048. El bloque MoE cuenta con 256 expertos enrutados, selección top-8 y un experto compartido adicional. El checkpoint incluye además una tabla de embeddings n-gram de 20,480B parámetros lógicos y un codificador de visión de 0,447B parámetros en BF16, lo que habilita el pipeline image-text-to-text.

La cuantización se realizó con el esquema oQ4 de oMLX desde la revisión BF16 (`849378c`), con grupo por defecto de 64. La cabeza MTP (1 capa, revisión `c93e56b` del 7 de diciembre de 2026) está cuantizada en Affine 4-bit con grupo 64 y permite decodificación especulativa mediante oMLX Lightning MTP. El autor indica explícitamente que no se realizó ningún ajuste fino: los pesos son los de Qwen, y la única modificación funcional es la plantilla de chat "Sharp" con el interruptor `terse`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento de varios pasos y modo de pensamiento (etiquetas think), con un modo conciso `terse` activado por defecto que reduce los tokens de razonamiento.
- Comprensión de imágenes y texto (image-text-to-text) mediante el codificador de visión incluido.
- Decodificación especulativa con cabeza MTP para acelerar la inferencia en oMLX.
- Generación de código y matemáticas (según la model card, el modo `terse` no afecta de forma significativa a tareas de código y matemáticas difíciles).
- Conversaciones multi-turno con contexto muy largo (hasta 1.048.576 tokens declarados, sujeto a memoria).
- Soporte de plantillas de chat configurables mediante `chat_template_kwargs` (por ejemplo, `terse: false`).
- No se menciona soporte explícito de tool calling o function calling en la información proporcionada.

## Casos de uso

- Asistente de preguntas y respuestas en local para Apple Silicon: el modelo responde en inglés o chino con respuestas concisas por defecto, lo que reduce el tiempo de finalización un 47% en preguntas cotidianas según las mediciones del autor.
- Atención al cliente automatizada en inglés o chino: la ventana de contexto de hasta 1.048.576 tokens permite mantener conversaciones multi-turno con historial extenso, siempre que la memoria del equipo lo permita.
- Análisis de imágenes con descripción textual: el pipeline image-text-to-text y el codificador de visión integrado permiten tareas de pregunta-respuesta sobre imágenes.
- Generación de código en flujos de trabajo con agentes: la model card recomienda `terse: false` para bucles de herramientas y agentes de código, ya que en sus pruebas no hubo ahorro y el modo conciso añadió aproximadamente un 15% más de tokens.
- Razonamiento matemático y demostraciones: el modelo mantiene el rendimiento en tareas difíciles independientemente del modo `terse`, según la model card.
- Despliegue de inferencia acelerada con decodificación especulativa: la cabeza MTP incluida permite usar oMLX Lightning MTP para aumentar el throughput de decodificación (188 tok/s medidos en un M5 Max con esta variante).
- Evaluación de conocimiento tipo examen: la model card recomienda desactivar `terse` en preguntas de conocimiento tipo examen, ya que el autor de la plantilla reporta una caída en MMLU-Pro del 86,3% al 81,7%.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye únicamente mediciones internas del autor:

| Medición | Valor |
|---|---|
| Velocidad de decodificación (oQ4-mtp, 12 ejecuciones, M5 Max) | 188 tok/s |
| Velocidad de decodificación (oQ8-mtp, 12 ejecuciones, M5 Max) | 159 tok/s |
| Pregunta cotidiana, respuesta completa (oQ4-mtp) | 6,0 s |
| Pregunta cotidiana, respuesta completa (oQ8-mtp) | 7,4 s |
| Reducción de tiempo con plantilla Sharp (preguntas cotidianas) | 47% |
| Reducción de tokens de pensamiento con plantilla Sharp | 55% |
| Retención de hechos clave en prueba del autor | 239 de 240 |
| MMLU-Pro con plantilla Sharp (reportado por el autor de la plantilla) | 81,7% frente a 86,3% sin ella |

El test de velocidad se realizó el 15 de diciembre de 2026 en un Apple M5 Max (CPU de 18 núcleos, GPU de 40 núcleos, 128 GB), macOS 27.2.1, oMLX 0.8.6rc2, con cuatro prompts (código, relato corto, demostración y explicación), tres ejecuciones cada uno, temperatura 1.0, top_p 0.95, top_k 20, MTP activado y plantilla terse activada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 32,80 GiB (35,22 GB) en disco; la memoria necesaria para inferencia es superior y depende del contexto y de la caché KV.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente; el autor probó en un Apple M5 Max con 128 GB.
- No está pensado para GPU NVIDIA: el formato es MLX safetensors y la librería es mlx, no GGUF ni PyTorch.
- Opciones de despliegue: oMLX 0.8.5 o superior (probado en 0.8.6rc2) con Trust Remote Code activado, ya que el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio (`tokenization_qwen4.py`, `encoding_qwen4.py`).
- Decodificación especulativa: disponible mediante oMLX Lightning MTP con la cabeza MTP incluida.
- Throughput medido: 188 tok/s de decodificación en M5 Max con esta variante oQ4-mtp; 159 tok/s con la variante oQ8-mtp.
- Latencia en pregunta cotidiana: 6,0 s para la respuesta completa con oQ4-mtp.
- No se dispone de estimaciones de VRAM para otras configuraciones de hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato | Velocidad de decodificación |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sharp-oQ4-mtp (este) | 56,823B lógicos en checkpoint (35,038B LM) | 1.048.576 tokens | oQ4, 4,958 bits/peso efectivos | Apache 2.0 | MLX safetensors | 188 tok/s (M5 Max) |
| Qwen4-35B-A3B-Sharp-oQ8-mtp | No disponible | No disponible | oQ8, 8,736 bits/peso efectivos | Apache 2.0 | MLX safetensors | 159 tok/s (M5 Max) |
| Nail-Qwen4-35B-A3B-GGUF | No disponible | No disponible | GGUF (no especificada) | No disponible | GGUF | No disponible |
| Qwen4-35B-A3B (base) | No disponible | No disponible | BF16 (revisión de origen) | Apache 2.0 (según este repo) | No disponible | No disponible |

La variante oQ8-mtp ocupa 57,79 GiB (62,05 GB), es más fiel al BF16 original y más lenta (159 tok/s frente a 188 tok/s). Nail-Qwen4-35B-A3B-GGUF usa la misma plantilla Sharp pero en formato GGUF, orientado a otros motores de inferencia. No se dispone de datos de benchmarks comparativos entre estas variantes.

## Limitaciones y advertencias

- La cuantización es con pérdida: el checkpoint tiene 4,958 bits/peso efectivos y puede degradar la calidad respecto al BF16 original.
- La plantilla Sharp reduce el rendimiento en preguntas de conocimiento tipo examen: el autor de la plantilla reporta MMLU-Pro del 81,7% frente al 86,3% sin ella; se recomienda `terse: false` en esos casos.
- En bucles de agentes y código, el modo `terse` no aporta ahorro y añade aproximadamente un 15% más de tokens según las pruebas del autor.
- La plantilla añade unos 155 tokens a cada conversación.
- El modelo solo soporta inglés y chino; no se declaran otros idiomas.
- Requiere Trust Remote Code activado, lo que implica ejecutar código Python del repositorio (`tokenization_qwen4.py`, `encoding_qwen4.py`); es un riesgo de seguridad a considerar en producción.
- Requiere oMLX 0.8.5 o superior y está limitado a Apple Silicon; no es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- El contexto usable real depende de la memoria disponible, aunque la configuración declare 1.048.576 tokens.
- El autor no está afiliado a Qwen, Alibaba ni peculiar-ragdoll; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- No se han publicado datos sobre sesgos, tasas de alucinación ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la plantilla Sharp tienen sus propias condiciones que conviene verificar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Sharp-oQ4-mtp
- Licencia: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Sharp-oQ4-mtp/blob/main/LICENSE
- Variante oQ8-mtp: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Sharp-oQ8-mtp
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Plantilla Sharp Qwen4 (peculiar-ragdoll): https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates/tree/main/qwen4
- Modelo GGUF con la misma plantilla: https://huggingface.co/peculiar-ragdoll/Nail-Qwen4-35B-A3B-GGUF
