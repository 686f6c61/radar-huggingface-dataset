# TokenAI-zer/Qwen4-35B-A3B-Sharp-oQ8-mtp

## Resumen

Qwen4-35B-A3B-Sharp-oQ8-mtp es una cuantización en 8 bits (formato oQ8 de oMLX) del modelo Qwen4-35B-A3B de Qwen, empaquetada para Apple Silicon por el usuario TokenAI-zer. No se trata de un fine-tuning: los pesos son los originales de Qwen, cuantizados, a los que se ha añadido el prompt de sistema "terse" de Sharp Qwen4 (de peculiar-ragdoll) y la nueva cabeza MTP (multi-token prediction) publicada por Qwen el 7 de diciembre de 2026, que oMLX Lightning MTP utiliza para decodificación especulativa.

El modelo es un MoE multimodal (image-text-to-text) con 40 capas que alternan Gated DeltaNet y Qwen Sparse Attention en proporción 3:1, tamaño oculto de 2048, 256 expertos enrutados con top-8 más un experto compartido, y una tabla de embeddings n-gram de 20.480B de parámetros lógicos. La ventana de contexto configurada es de 1.048.576 tokens, aunque el contexto usable depende de la memoria disponible. El checkpoint ocupa 57,79 GiB (62,05 GB) repartidos en 13 ficheros safetensors, con 8,736 bits efectivos por peso.

Su relevancia radica en que ofrece una versión lista para ejecutar en Mac con Apple Silicon (requiere oMLX 0.8.5 o superior y Trust Remote Code activado), con decodificación especulativa MTP, visión integrada y un modo "terse" activable que, según las pruebas del autor, reduce un 37% el tiempo de respuesta y un 42% los tokens de razonamiento en preguntas cotidianas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration: 40 capas (Gated DeltaNet y Qwen Sparse Attention, 3:1), hidden size 2048, 256 expertos enrutados top-8 + 1 experto compartido, embeddings n-gram |
| Parámetros totales | 56,823B lógicos en el checkpoint cuantizado (35,038B LM + 20,480B tabla n-gram + 0,859B cabeza MTP + 0,447B encoder de visión) |
| Parámetros activos | No disponible (el nombre indica A3B, pero la model card no detalla el recuento activo) |
| Longitud de contexto | 1.048.576 tokens en config; el contexto usable depende de la memoria disponible |
| Tipos de cuantización | oQ8 de oMLX: Affine 8-bit con grupos de 64 (60,78% de los pesos), grupos de 32 (36,04%), grupos de 128 (2,35%) y BF16 para el encoder de visión (0,83%); 8,736 bits efectivos por peso |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (13 shards, 57,79 GiB / 62,05 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE híbrido de Qwen (Qwen4MoeForConditionalGeneration) con 40 capas que combinan Gated DeltaNet y Qwen Sparse Attention en una proporción 3:1, tamaño oculto de 2048 y 256 expertos enrutados con top-8 más un experto compartido. Incluye una tabla de embeddings n-gram de 20.480B de parámetros lógicos, una cabeza MTP de 1 capa (actualización de Qwen del 7 de diciembre de 2026, revisión `c93e56b`, cuantizada en Affine 8-bit con grupo 64) y un encoder de visión de 0,447B en BF16.

Este repositorio no aplica fine-tuning: los pesos son los de Qwen4-35B-A3B cuantizados desde la release BF16 (revisión `849378c`). La única modificación funcional es la plantilla de chat, que incorpora un prompt "terse" (de Sharp Qwen4, de peculiar-ragdoll) que instruye al modelo a responder directamente, sin preámbulos ni relleno, y que añade unos 155 tokens a cada conversación. El prompt se puede desactivar con el parámetro `terse: false`, que restaura exactamente la plantilla original de Qwen. La cabeza MTP permite decodificación especulativa mediante oMLX Lightning MTP.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Comprensión de imágenes (pipeline image-text-to-text, encoder de visión incluido).
- Modo "terse" activado por defecto: respuestas directas sin preámbulo, con menos tokens de razonamiento (el autor reporta 42% menos tokens de thinking y 37% menos tiempo en preguntas cotidianas).
- Decodificación especulativa mediante la cabeza MTP (1 capa) compatible con oMLX Lightning MTP.
- Capacidad de desactivar el prompt "terse" por petición (`chat_template_kwargs: {"terse": false}`) o de forma permanente en los ajustes de oMLX.
- Soporte de conversaciones multi-turno con ventana de contexto de hasta 1.048.576 tokens en configuración.
- No hay información disponible sobre tool calling, function calling ni capacidades de agente específicas en la documentación proporcionada.

## Casos de uso

- Asistente de preguntas y respuestas en local sobre Mac: el modelo responde en 7,4 s de media a preguntas cotidianas en oQ8 (6,0 s en oQ4) según las mediciones del autor en un M5 Max, con el modo terse activado por defecto para reducir latencia y tokens de salida.
- Análisis de imágenes en escritorio: al incluir encoder de visión y pipeline image-text-to-text, puede describir o interpretar capturas, diagramas o documentos escaneados sin salir del equipo.
- Chat multi-turno con contexto muy largo: la ventana configurada de 1.048.576 tokens permite cargar documentos extensos o historiales largos, siempre que la memoria unificada del Mac lo permita.
- Agentes de código en local: el autor recomienda `terse: false` para bucles de agentes y tool loops, ya que en sus pruebas no hubo ahorro y el modo terse añadió aproximadamente un 15% más de tokens.
- Razonamiento matemático y demostraciones: en las pruebas del autor (prompt de proof) el modelo mantiene rendimiento con o sin terse; útil para resolver problemas paso a paso en local.
- Evaluación de conocimiento tipo examen: con `terse: false` para evitar la caída de MMLU-Pro que el autor del prompt reporta (de 86,3% a 81,7% con terse activado).
- Prototipado de aplicaciones MLX: al ser un repositorio MLX safetensors con servidor compatible con la API de OpenAI en oMLX, sirve para integrar el modelo en flujos de desarrollo en Apple Silicon mediante peticiones HTTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones propias de velocidad y calidad:

| Medición | oQ4-mtp | oQ8-mtp |
|---|---|---|
| Peso en disco | 32,80 GiB (35,22 GB) | 57,79 GiB (62,05 GB) |
| Bits efectivos por peso | 4,958 | 8,736 |
| Velocidad de decodificación (12 ejecuciones) | 188 tok/s | 159 tok/s |
| Pregunta cotidiana, respuesta completa | 6,0 s | 7,4 s |

Prueba de velocidad de la cabeza MTP (Apple M5 Max, 18 núcleos CPU, 40 núcleos GPU, 128 GB, macOS 27.2.1, oMLX 0.8.6rc2, 4 prompts, 3 ejecuciones, temperatura 1.0, top_p 0.95, top_k 20, MTP activado, prompt terse activado, máximo 8.192 tokens):

| Velocidad de decodificación (tok/s) | Media | Código | Proof | Story | Explanation | Borradores MTP aceptados |
|---|---|---|---|---|---|---|
| oQ4, cabeza anterior | 166 | 180 | 168 | 158 | 159 | 72% |
| oQ4, cabeza nueva | No disponible (la tabla está truncada en la información proporcionada) | — | — | — | — | — |

El autor reporta además que con el modo terse se conservaron 239 de 240 hechos clave en su prueba, y que el autor del prompt de Sharp Qwen4 reporta una caída de MMLU-Pro de 86,3% a 81,7% al activarlo.

## Requisitos de hardware

- El checkpoint ocupa 57,79 GiB (62,05 GB) en disco; para inferencia en memoria unificada se necesita espacio para los pesos más la caché KV, que crece con el contexto (hasta 1.048.576 tokens en configuración).
- Diseñado específicamente para Apple Silicon con oMLX 0.8.5 o superior (probado en 0.8.6rc2) y Trust Remote Code activado.
- Las mediciones del autor se hicieron en un Apple M5 Max con 18 núcleos de CPU, 40 de GPU y 128 GB de memoria unificada.
- No hay información sobre requisitos en GPU NVIDIA ni sobre despliegue con vLLM, llama.cpp, Ollama o TGI; el formato es MLX safetensors, no GGUF ni PyTorch.
- Velocidad de decodificación medida: 159 tok/s en oQ8 y 188 tok/s en oQ4 (M5 Max, 12 ejecuciones).
- Existe una variante oQ4-mtp de 32,80 GiB (35,22 GB) para equipos con menos memoria, más rápida pero con menor fidelidad respecto a BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sharp-oQ8-mtp | 56,823B lógicos (cuantizado oQ8, 8,736 bits/peso) | 1.048.576 tokens (config) | 159 tok/s decode en M5 Max; 7,4 s por pregunta cotidiana | Apache 2.0 | Hugging Face, formato MLX |
| Qwen4-35B-A3B-Sharp-oQ4-mtp | 56,823B lógicos (cuantizado oQ4, 4,958 bits/peso) | 1.048.576 tokens (config) | 188 tok/s decode en M5 Max; 6,0 s por pregunta cotidiana | Apache 2.0 | Hugging Face, formato MLX |
| Qwen4-35B-A3B (original) | No detallado en la información disponible | No detallado | No disponible | Apache 2.0 | Hugging Face, BF16 |
| Nail-Qwen4-35B-A3B-GGUF | No detallado | No detallado | No disponible | No disponible | Hugging Face, GGUF |

No hay datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización es lossy: oQ8 se acerca a BF16 pero no es idéntico, y la variante oQ4 pierde más fidelidad.
- El modo terse está activado por defecto y reduce el rendimiento en preguntas de conocimiento tipo examen: el autor del prompt reporta MMLU-Pro de 86,3% a 81,7%; se recomienda `terse: false` para esos casos.
- En agentes de código y bucles de herramientas el modo terse no aporta ahorro y puede añadir aproximadamente un 15% más de tokens según las pruebas del autor.
- El prompt terse añade unos 155 tokens a cada conversación.
- Solo soporta inglés y chino.
- Requiere Trust Remote Code activado porque el tokenizador y el renderizado de chat ejecutan código Python del repositorio (`tokenization_qwen4.py`, `encoding_qwen4.py`), lo que implica revisar ese código antes de confiar en él.
- Requiere oMLX 0.8.5 o superior; no es compatible con GGUF, PyTorch, vLLM, llama.cpp ni Ollama según la información disponible.
- El contexto usable de 1.048.576 tokens depende de la memoria disponible; en la práctica estará limitado por la RAM unificada del equipo.
- El autor no está afiliado a Qwen, Alibaba ni peculiar-ragdoll; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- El recuento de parámetros activos no está verificado en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Sharp-oQ8-mtp
- Licencia: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Sharp-oQ8-mtp/blob/main/LICENSE
- Variante oQ4: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Sharp-oQ4-mtp
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Plantillas Sharp Qwen4 (peculiar-ragdoll): https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates/tree/main/qwen4
- Modelo GGUF Nail-Qwen4: https://huggingface.co/peculiar-ragdoll/Nail-Qwen4-35B-A3B-GGUF
