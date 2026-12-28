# VGribAI/Tensor-1.6-silicon

## Resumen

Tensor-1.6-silicon es un modelo de lenguaje conversacional en inglés de 125.858.560 parámetros desarrollado por VGribAI. Está construido sobre la arquitectura Qwen3 con embeddings de entrada y salida atados (tied), y se distribuye como checkpoint completo en FP32 (un único archivo Safetensors de 480,1 MiB) junto con su tokenizador y plantilla de chat propios. Su objetivo explícito es responder de forma concisa a saludos y preguntas breves sin convertirlos en tutoriales, manteniendo la capacidad de dar respuestas más largas cuando el prompt lo requiere.

El modelo es el resultado de un ajuste supervisado (SFT) sobre ejemplos en inglés procedente de UltraData-SFT-2605 y SmolTalk2, seguido de una época adicional sobre 5.331 conversaciones curadas. Con 16 capas, anchura de 768 y 4.096 posiciones de contexto, está orientado a despliegues ligeros: inferencia en CPU, GPUs de consumo o entornos embebidos mediante llama.cpp (existe una release GGUF aparte).

Su relevancia actual es acotada pero concreta: demuestra que un modelo de ~126M puede afinarse de forma muy dirigida (greetings, instrucciones con restricciones, reescritura, resumen) con una licencia permisiva Apache 2.0 y un coste de entrenamiento mínimo (334 pasos de optimizador). Es un candidato útil para prototipado, fine-tuning posterior y despliegue en dispositivos con pocos recursos, no para tareas de razonamiento complejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 16 capas, anchura 768, feed-forward 2.048 |
| Parametros totales | 125.858.560 (embeddings de entrada y salida atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 posiciones (el último fine-tune usó secuencias de hasta 2.048 tokens) |
| Tipos de cuantizacion | no disponible en el repositorio principal; existe release GGUF separada para llama.cpp |
| Idiomas soportados | Ingles (segun metadatos de la model card; los metadatos del Hub no listan idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (un archivo FP32, 480,1 MiB); tokenizador y plantilla de chat incluidos |
| Vocabulario | 32.768 tokens, BPE a nivel de byte propio |
| Atencion | 6 cabezas de consulta, 2 cabezas de clave/valor (GQA), tamano de cabeza 128 |
| Biblioteca | transformers (>= 4.51.3), pipeline text-generation |

## Arquitectura y entrenamiento

Tensor-1.6-silicon emplea un decoder transformer estilo Qwen3 con 16 capas, dimensión de modelo 768, dimensión de feed-forward 2.048 y atención agrupada por consultas (6 cabezas de consulta frente a 2 de clave/valor, con tamaño de cabeza 128). El vocabulario es un BPE byte-level propio de 32.768 tokens, distinto del estándar de Qwen3, por lo que es obligatorio usar la plantilla de chat incluida y no el formato estándar de Qwen. El token `<|endoftext|>` (ID 0) cierra cada turno y funciona también como token de padding; en batcheo hay que pasar la máscara de atención.

El entrenamiento consistió en un primer ajuste supervisado con ejemplos en inglés de UltraData-SFT-2605 y SmolTalk2 (seguimiento de instrucciones, conocimiento general y código), continuado durante una época sobre 5.331 conversaciones: 2.400 de UltraChat 200k (preguntas y seguimientos), 1.150 de SmolTalk (instrucciones con restricciones), 850 de SmolTalk (reescritura), 600 de SmolTalk (resumen), 280 de SmolTalk (conversación cotidiana) y 51 ejemplos escritos a mano de saludos, presentaciones y despedidas. Solo las respuestas del asistente contribuyeron a la pérdida, y esta se promedió por conversación (promedio de la pérdida sobre los tokens de respuesta de cada conversación antes de promediar sobre el lote), de modo que una respuesta larga pesa igual que una corta. El run completo supuso 334 pasos de optimizador con una tasa de aprendizaje máxima de 6e-6.

## Capacidades

- Generación de texto conversacional en inglés: conversaciones de varios turnos mediante la plantilla de chat incluida.
- Seguimiento de instrucciones sencillas, incluidas instrucciones con restricciones.
- Reescribir y simplificar texto, y acortar o parafrasear respuestas.
- Resumen de textos breves, dentro de la ventana de 4.096 posiciones.
- Conocimiento general y algunas nociones de código, procedentes de UltraChat y SmolTalk en el ajuste SFT.
- Control de verbosidad: responde de forma concisa a saludos ("Hello!" -> "Hi! How can I help?") sin extender la respuesta a un tutorial.
- No dispone de soporte documentado de tool calling, function calling, agentes, modo de razonamiento extenso ni capacidades multimodales (visión o audio).

## Casos de uso

- Asistente embebido en dispositivos: con 126M de parámetros en FP32 (480,1 MiB) puede ejecutarse en CPU, Raspberry Pi o GPUs integradas para un asistente de diálogo local en inglés con latencia baja, según el ejemplo de la propia model card que corre en CPU.
- Clasificación y reescritura de texto en pipelines de datos: la proporción del ajuste dedicada a reescritura (850 ejemplos) y resumen (600) lo hace adecuado para tareas de normalización de texto dentro de flujos ETL, siempre con validación posterior.
- Protección contra respuestas infladas: en agentes que encadenan pasos, un modelo que cierra un saludo en una línea evita contaminar el contexto de siguientes llamadas con tutoriales largos; encaja como modelo de primera respuesta o de conversaciones triviales.
- Prototipado rápido de chatbots SFT: al ser un checkpoint pequeño y de licencia Apache 2.0, sirve como punto de partida (base weights) para fine-tuning específico de dominio con coste muy reducido (334 pasos, LR 6e-6 en el ajuste original).
- Generación de respuestas en entornos de CI/CD o pruebas unitarias: proporciona salidas deterministas (do_sample=False en el ejemplo) útiles para tests de plantillas de chat, tokenizadores y pipelines de transformers.
- Inferencia en local con llama.cpp: la release GGUF permite ejecutar el modelo en equipos sin GPU, útil para demos offline y entornos sin acceso a red.
- Generación de resúmenes breves y respuestas de seguimiento en herramientas de documentación interna, dentro del límite de 2.048–4.096 tokens y en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo cita una prueba local cualitativa: ante `[{role: "user", content: "Hello!"}]` la respuesta en su ejecución local fue `Hi! How can I help?`. También se documenta un fallo cualitativo: al pedirle simplificar una oración, repitió la oración.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo en FP32 ocupa 480,1 MiB de pesos; con estado de activaciones y caché KV para 4.096 posiciones (2 cabezas K/V, 16 capas, tamaño 128) el uso adicional es mínimo, del orden de decenas de MiB. La cuantización GGUF de la release separada reducirá esta huella, aunque el tamaño exacto no está disponible.
- GPU recomendadas: cualquiera con al menos ~1–2 GB de VRAM libre; cabe holgadamente en RTX 3060, RTX 4090, A100 y H100. No requiere gama alta.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo actual, y también en FPGA/SoC con suficiente memoria o en CPU pura (el ejemplo oficial corre en CPU con PyTorch).
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag en el Hub), llama.cpp vía la release GGUF de VGribAI/Tensor-1.6-silicon-GGUF. No hay documentación de despliegue específica de vLLM u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| Tensor-1.6-silicon (VGribAI) | 125.858.560 | 4.096 | Apache 2.0 | Inglés, SFT sobre UltraChat/SmolTalk, vocabulario BPE propio de 32.768 tokens, plantilla de chat propia |
| SmolLM2-135M (HuggingFace) | ~135M | no disponible en la información | Apache 2.0 (según conocimiento general, no verificado en esta búsqueda) | Tamaño y categoría comparables; también usado en SFT con SmolTalk; benchmarks no disponibles en la información de esta ficha |
| Qwen3-series small (referencia arquitectónica) | no disponible | no disponible | no disponible | Silicon usa arquitectura Qwen3 pero con vocabulario y plantilla propios, por lo que no es intercambiable con checkpoints Qwen3 estándar |
| SmolTalk2 / UltraChat 200k como datasets | n/a | n/a | no disponible | Fuentes de datos del SFT, no modelos comparables |

No se dispone de resultados de benchmarks de ninguno de los modelos comparados en la información proporcionada, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Alucinación: la propia model card advierte de que puede dar respuestas seguras pero incorrectas; conviene verificar afirmaciones factuales y ejecutar el código en un entorno seguro.
- Repeticiones: puede repetir párrafos y, en una prueba local, repitió una oración que se le pidió simplificar; los prompts cortos son un punto débil reconocido.
- Identidad inventada: puede inventarse un nombre para sí mismo.
- Idioma: entrenado y documentado únicamente en inglés; los metadatos del Hub no listan idiomas, pero la model card declara solo `en`. No hay evidencia de calidad multilingüe.
- Contexto: 4.096 posiciones como máximo, con el último fine-tune limitado a 2.048 tokens; las respuestas largas o conversaciones extensas quedan fuera de su régimen de entrenamiento.
- Plantilla de chat particular: no usar el formato estándar de Qwen; el prompt renderizado empieza por un salto de línea y termina cada turno con `<|endoftext|>` (ID 0). Un formato incorrecto degrada las respuestas.
- Licencia: Apache 2.0, permisiva para uso comercial con atribución y aviso de cambios; aun así, el modelo no está validado para producción crítica.
- Escala: con ~126M de parámetros, no es adecuado para razonamiento multi-paso, matemáticas avanzadas, código complejo ni tareas de agente; no hay soporte de tool calling.
- Madurez: 99 descargas y 0 likes en el Hub en el momento de la consulta; es un modelo reciente (creado el 2026-12-25) sin ecosistema ni validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VGribAI/Tensor-1.6-silicon
- Release GGUF (llama.cpp): https://huggingface.co/VGribAI/Tensor-1.6-silicon-GGUF
- Otros enlaces (paper, blog, repositorio de código, demo): no disponibles en la información proporcionada.
