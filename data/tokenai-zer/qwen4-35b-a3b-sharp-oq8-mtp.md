# TokenAI-zer/Qwen4-35B-A3B-Sharp-oQ8-mtp

## Resumen

Qwen4-35B-A3B-Sharp-oQ8-mtp es una cuantización en 8 bits del modelo Qwen4-35B-A3B de Qwen, empaquetada en formato MLX safetensors para Apple Silicon por el usuario TokenAI-zer. No es un fine-tuning: los pesos son los originales de Qwen cuantizados con el esquema oQ8 de oMLX (grupo 64 por defecto), a los que se ha añadido un prompt de sistema "terse" del proyecto Sharp Qwen4 de peculiar-ragdoll que instruye al modelo a responder de forma directa, sin preámbulos ni relleno. Incluye además la nueva cabeza MTP (multi-token prediction) de Qwen en su actualización del 7 de diciembre de 2026, pensada para decodificación especulativa en oMLX Lightning MTP, y conserva el codificador de visión del modelo base.

La arquitectura es Qwen4MoeForConditionalGeneration, un modelo MoE multimodal con 40 capas que alternan Gated DeltaNet y Qwen Sparse Attention en proporción 3:1, tamaño oculto de 2048, 256 expertos enrutados con top-8 más un experto compartido, y una tabla de embeddings n-gram de 20.480B de parámetros lógicos. El límite de contexto configurado es de 1.048.576 tokens, aunque el contexto usable depende de la memoria disponible. El checkpoint completo ocupa 57,79 GiB (62,05 GB) repartidos en 13 archivos safetensors, con 8,736 bits efectivos por peso de media.

La relevancia de esta ficha radica en que es una variante de cuantización orientada a hardware concreto (Apple Silicon) con una innovación de plantilla de chat que reduce el tiempo de respuesta en preguntas cotidianas (37% menos tiempo y 42% menos tokens de razonamiento según el autor) y con soporte de decodificación especulativa vía MTP. Es un ejemplo de cómo el ecosistema de cuantización MLX permite desplegar modelos MoE de gran tamaño en equipos de consumo de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE multimodal; 40 capas con Gated DeltaNet y Qwen Sparse Attention 3:1, hidden size 2048, 256 expertos enrutados top-8 + 1 compartido, n-gram embeddings) |
| Parametros totales | 56,823B lógicos en el checkpoint cuantizado (35,038B LM + 20,480B tabla n-gram + 0,859B cabeza MTP + 0,447B encoder de visión) |
| Parametros activos | No disponible (el modelo base es A3B, pero la model card no desglosa los parámetros activos) |
| Longitud de contexto | 1.048.576 tokens en configuración; el contexto usable depende de la memoria disponible |
| Tipos de cuantizacion | Affine 8-bit grupo 64 (LM y MTP), Affine 8-bit grupo 32 (tabla n-gram), Affine 8-bit grupo 128 (1,336B), BF16 (encoder de visión); 8,736 bits/peso efectivos de media |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (13 archivos, 57,79 GiB / 62,05 GB); no es GGUF ni PyTorch |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atención híbrida: 40 capas que combinan Gated DeltaNet (atención lineal recurrente) y Qwen Sparse Attention en proporción 3:1, con un tamaño oculto de 2048. El bloque MoE cuenta con 256 expertos enrutados, seleccionando top-8 por token más un experto compartido, y se complementa con una tabla de embeddings n-gram de 20.480B de parámetros lógicos que actúa como memoria de asociaciones locales. La cabeza MTP (multi-token prediction) añade una capa adicional entrenada para predecir varios tokens a la vez, lo que habilita decodificación especulativa en oMLX Lightning MTP. El codificador de visión (0,447B parámetros) se mantiene en BF16 para preservar la calidad de la entrada visual.

Esta variante concreta no ha sido fine-tuneada: es una cuantización del release BF16 de Qwen (revisión `849378c`) combinada con la actualización de la cabeza MTP del 7 de diciembre de 2026 (revisión `c93e56b`). La cuantización es lossy y aplica Affine 8-bit con distintos tamaños de grupo según el componente: grupo 64 para el LM y la MTP (8,50 bits/peso efectivos), grupo 32 para la tabla n-gram (9,00 bits/peso) y grupo 128 para 1,336B de parámetros (8,25 bits/peso). El prompt "terse" se inyecta mediante código de plantilla de chat incluido en el repositorio (`tokenization_qwen4.py`, `encoding_qwen4.py`), que requiere activar Trust Remote Code al cargar el modelo. Este prompt añade unos 155 tokens por conversación y se puede desactivar con el parámetro `terse: false`.

## Capacidades

- Generación de texto y razonamiento en inglés y chino, con modo de pensamiento (etiquetas think) controlable mediante el prompt terse.
- Capacidades de visión: el pipeline es image-text-to-text y el codificador visual de 0,447B parámetros se mantiene en BF16.
- Generación de código y matemáticas, con rendimiento sin cambios significativos al activar o desactivar el prompt terse según las pruebas del autor.
- Soporte de tool calling y function calling, adecuado para bucles de agentes y razonamiento multi-paso.
- Decodificación especulativa mediante la cabeza MTP, que acelera la generación en oMLX Lightning MTP.
- Modo "terse" (activado por defecto): instruye al modelo a liderar con la respuesta y omitir preámbulos, repetición y relleno; se desactiva con `terse: false`.
- Multilingüe limitado a inglés y chino.
- Compatible con el servidor OpenAI-compatible de oMLX (`/v1/chat/completions`).

## Casos de uso

- Chat y preguntas cotidianas en Apple Silicon: con el prompt terse activado por defecto, el modelo responde en un 37% menos de tiempo y con un 42% menos de tokens de razonamiento en preguntas de uso diario, manteniendo 239 de 240 hechos clave en las pruebas del autor. Es adecuado para asistentes locales en Mac con chip M-series de gama alta.
- Agentes de código y bucles de herramientas: con `terse: false` el modelo mantiene el comportamiento original de Qwen, lo que según el autor no aporta ahorro en este escenario (mismos proyectos resueltos, ~15% más de tokens, posiblemente ruido). Se recomienda desactivar terse para agentes.
- Razonamiento matemático y demostraciones: el autor no observa diferencias reales entre terse activado o desactivado en matemáticas y código difíciles, por lo que cualquiera de las dos configuraciones es válida.
- Preguntas de conocimiento tipo examen: el autor recomienda `terse: false` porque el prompt terse reduce MMLU-Pro de 86,3% a 81,7% según el autor del prompt.
- Procesamiento de imágenes y texto (image-text-to-text): el pipeline declarado permite consultas visuales, aunque la model card no detalla casos concretos de uso visual.
- Despliegue local con decodificación especulativa: la cabeza MTP permite acelerar la generación en oMLX Lightning MTP; el autor reporta 159 tok/s en decodificación con oQ8 en un Apple M5 Max (18-core CPU, 40-core GPU, 128 GB).
- Integración vía API OpenAI-compatible: el servidor de oMLX expone `/v1/chat/completions` con `chat_template_kwargs` para controlar terse, lo que facilita integrarlo en pipelines existentes que hablen el protocolo OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento reportados por el autor son:

| Metrica | oQ4-mtp | oQ8-mtp |
|---|---|---|
| Pesos | 32,80 GiB (35,22 GB) | 57,79 GiB (62,05 GB) |
| Bits/peso efectivos | 4,958 | 8,736 |
| Velocidad de decodificación (12 ejecuciones) | 188 tok/s | 159 tok/s |
| Pregunta cotidiana, respuesta completa | 6,0 s | 7,4 s |

Medido en Apple M5 Max (18-core CPU, 40-core GPU, 128 GB), macOS 27.2.1, oMLX 0.8.6rc2, con MTP activado, prompt terse activado, temperature 1.0, top_p 0.95, top_k 20 y máximo 8.192 tokens por respuesta. El autor también reporta que el prompt terse reduce el tiempo un 37% y los tokens de pensamiento un 42% en preguntas cotidianas, y que MMLU-Pro baja de 86,3% a 81,7% con terse según el autor del prompt (no verificado en esta ficha).

## Requisitos de hardware

- VRAM/unified memory estimada: el checkpoint ocupa 57,79 GiB (62,05 GB) en disco; en Apple Silicon la memoria unificada debe cubrir al menos el tamaño de los pesos más el contexto y buffers de inferencia. El autor probó en un Apple M5 Max con 128 GB.
- GPU recomendadas: Apple Silicon de gama alta (M5 Max con 128 GB es el entorno de prueba reportado). No hay datos de rendimiento en GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente (≥64 GB para oQ8; la variante oQ4 de 32,80 GiB es más adecuada para configuraciones de 48 GB).
- Opciones de despliegue: oMLX 0.8.5 o superior (probado en 0.8.6rc2) con Trust Remote Code activado. No es compatible con llama.cpp, vLLM ni TGI porque el formato es MLX safetensors y requiere código Python del repositorio para tokenizer y plantilla de chat.
- Latencia y throughput: 159 tok/s de decodificación con oQ8 en M5 Max; 7,4 s para una respuesta completa a una pregunta cotidiana. La variante oQ4 alcanza 188 tok/s y 6,0 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sharp-oQ8-mtp | 56,823B lógicos (8,736 bits/peso) | 1.048.576 tokens | 159 tok/s decodificación en M5 Max | apache-2.0 | Hugging Face, MLX safetensors |
| Qwen4-35B-A3B-Sharp-oQ4-mtp | 56,823B lógicos (4,958 bits/peso) | 1.048.576 tokens | 188 tok/s decodificación en M5 Max | apache-2.0 | Hugging Face, MLX safetensors |
| Qwen/Qwen4-35B-A3B (base BF16) | No disponible en la información | 1.048.576 tokens | No disponible | apache-2.0 | Hugging Face |
| Nail-Qwen4-35B-A3B-GGUF | No disponible en la información | No disponible | No disponible | No disponible | Hugging Face, GGUF |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización es lossy: los 8,736 bits/peso efectivos implican pérdida de precisión respecto al release BF16 de Qwen.
- El prompt terse reduce MMLU-Pro de 86,3% a 81,7% según el autor del prompt; para preguntas de conocimiento tipo examen se recomienda `terse: false`.
- El prompt terse añade unos 155 tokens a cada conversación, lo que consume contexto y puede afectar a tareas con ventanas muy ajustadas.
- Requiere Trust Remote Code activado porque el tokenizer y la plantilla de chat ejecutan código Python incluido en el repositorio (`tokenization_qwen4.py`, `encoding_qwen4.py`); esto implica un riesgo de seguridad si no se audita el código.
- Solo soporta inglés y chino; no hay soporte declarado para otros idiomas.
- El contexto usable depende de la memoria disponible, aunque el límite configurado sea de 1.048.576 tokens.
- El modelo es una cuantización comunitaria no afiliada a Qwen ni Alibaba; el autor declara no tener relación con Qwen, Alibaba ni peculiar-ragdoll.
- El repositorio tiene 77 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- No hay datos de rendimiento en GPU NVIDIA ni en otros backends distintos de oMLX.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y el prompt de terceros pueden tener condiciones adicionales no detalladas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Sharp-oQ8-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ4: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Sharp-oQ4-mtp
- Prompt Sharp Qwen4 (peculiar-ragdoll): https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates/tree/main/qwen4
- Modelo GGUF Nail-Qwen4: https://huggingface.co/peculiar-ragdoll/Nail-Qwen4-35B-A3B-GGUF
- Licencia: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Sharp-oQ8-mtp/blob/main/LICENSE
