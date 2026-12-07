# PelaAI/KnowLine-4B-Gen3

## Resumen

KnowLine-4B-Gen3 es la tercera entrega de la familia KnowLine de PelaAI, un modelo de decisión de 4B parámetros diseñado para responder preguntas tipadas sobre un estado dado (texto o conversación) devolviendo distribuciones de probabilidad sobre las opciones, en lugar de generar texto libre. Se construye mediante un fine-tuning LoRA (rango 32, alpha 64, solo el modelo de lenguaje) sobre Qwen/Qwen3.5-4B, con los pesos fusionados en bf16. El modelo no genera tokens de forma autorregresiva: realiza un forward pass por pregunta y lee la probabilidad del token de etiqueta de cada opción.

La propuesta encaja en la categoría de "System One": decisiones rápidas, deterministas y calibradas para pipelines de agentes, enrutamiento y clasificación estructurada. Admite hasta 64 preguntas tipadas por estado (sí/no, elección entre k opciones, puntuación sobre rúbrica) y mantiene la misma interfaz de servicio que Gen1 y Gen2, de modo que los clientes existentes solo necesitan cambiar el nombre del modelo.

Es relevante ahora porque compite en el Decision Index 0.3 público con modelos mucho mayores (Perplexity Decider v1.1 de 27B obtiene 62,25 frente a los 63,11 de este 4B) y porque su formato de salida probabilístico facilita la integración en sistemas que necesitan umbrales de confianza y calibración, no texto generado. La licencia Apache-2.0 y el formato bf16 estándar facilitan su despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B) con fine-tuning LoRA fusionado; incluye torre de visión y cabeza MTP heredadas del modelo base |
| Parametros totales | 4.659.865.088 (4,66B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 en la release; FP8 al cargar con SGLang; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Inglés, chino simplificado, chino tradicional |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de 4,66B parámetros con torre de visión y cabeza de predicción multi-token (MTP) según la model card. El ajuste consiste en un LoRA SFT de rango 32 y alpha 64 aplicado únicamente al modelo de lenguaje, posteriormente fusionado en los pesos bf16. La configuración, el tokenizer y la plantilla de chat son idénticos a los de Gen1 y Gen2, lo que garantiza compatibilidad de servicio.

La innovación principal no está en la arquitectura sino en el paradigma de inferencia: en lugar de decodificación autorregresiva, se ejecuta un forward pass por pregunta y se extrae la probabilidad del token de etiqueta correspondiente a cada opción. Esto elimina la generación de texto, reduce la latencia y permite obtener directamente una distribución calibrada. El modelo soporta tres tipos de pregunta (sí/no, elección entre k opciones y puntuación sobre rúbrica) con hasta 64 preguntas por estado. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Clasificación y decisión estructurada: responde preguntas tipadas devolviendo una distribución de probabilidad sobre las opciones, sin generar texto.
- Soporte de hasta 64 preguntas por estado, con tipos `noul` (sí/no), `choice` (elección entre k) y puntuación sobre rúbrica.
- Entrada multimodal texto e imagen (pipeline image-text-to-text heredado del modelo base).
- Capacidades de agente y automatización web: evaluación en Mind2Web con selección de elementos y operación balanceada.
- Razonamiento y conocimiento general evaluado vía C-Eval (79,2 en categorías macro).
- Multilingüe en inglés, chino simplificado y chino tradicional.
- Salida calibrada: Brier score en torno a 0,31-0,33 y ECE en torno a 0,07-0,08 según la metodología del board.
- Compatibilidad de interfaz con clientes Jev existentes (solo cambia la URL base) y con Gen1/Gen2 (solo cambia el nombre del modelo).
- Servido mediante SGLang con endpoint `/v1/systemone` o mediante un servidor basado solo en transformers.

## Casos de uso

- Enrutamiento y triaje en atención al cliente: el modelo recibe el estado de la conversación y responde preguntas como "¿debe ofrecerse un reembolso?" o "¿cuál es el tono del cliente?" con una distribución de probabilidad, lo que permite aplicar umbrales de confianza antes de derivar a un humano.
- Automatización RPA y operación web: con los resultados de Mind2Web (selección de elemento en torno a 91-93 y operación balanceada en torno a 97), puede elegir el elemento objetivo entre candidatos de una página para flujos de automatización de interfaz.
- Moderación y clasificación de contenido: al devolver probabilidades por etiqueta en un solo forward pass, encaja en pipelines de alto throughput donde se necesita clasificar miles de elementos por segundo sin generación de texto.
- Evaluación de agentes y rúbricas: el tipo de pregunta "score on a rubric" permite puntuar respuestas o trayectorias de agentes de forma consistente y calibrada, útil en sistemas de evaluación automática.
- Decisión en pipelines multi-paso: al soportar hasta 64 preguntas tipadas por estado, puede actuar como componente de decisión dentro de un agente mayor, resolviendo en una sola llamada múltiples cuestiones sobre el mismo contexto.
- Clasificación multilingüe en inglés y chino: adecuado para productos con base de usuarios en mercados anglófonos y chinos, incluyendo chino tradicional.
- Filtrado y priorización en retrieval: la puntuación alta en "Retrieval & routing" (70,9) sugiere uso para decidir qué documento o ruta recuperar antes de invocar un modelo generativo mayor.

## Benchmarks y rendimiento

Resultados autoevaluados por el autor, no verificados por terceros.

| Benchmark | KnowLine-4B-Gen3 | KnowLine-4B-Gen2 | Perplexity Decider v1.1 (27B) | Jev 1.13 |
|---|---|---|---|---|
| Decision Index 0.3 público | 63,11 | 62,54 | 62,25 | 57,96 |
| Decision Index 0.3 completo | No puntuado aún | No puntuado aún | 62,75 | 60,11 |
| C-Eval (4 categorías, macro) | 79,2 | 78,6 | No disponible | No disponible |

Puntuaciones por área del Decision Index 0.3 público:

| Área | Gen3 | Gen2 | Perplexity Decider v1.1 (27B) | Jev 1.13 |
|---|---|---|---|---|
| Knowledge & reasoning | 43,9 | 42,7 | 52,0 | 53,9 |
| Language | 64,8 | 63,3 | 67,5 | 59,2 |
| Retrieval & routing | 70,9 | 71,3 | 61,3 | 55,4 |
| Tools & agents | 86,6 | 86,6 | 78,9 | 75,1 |
| Arts & taste | 49,8 | 50,2 | 47,0 | 39,1 |

Mind2Web (splits oficiales de test, protocolo simplificado del autor):

| Split | Gen3 selección de elemento | Gen3 operación (balanceada) | Gen2 selección de elemento | Gen2 operación (balanceada) |
|---|---|---|---|---|
| test_task (Cross-Task) | 92,7 | 97,0 | 92,9 | 97,0 |
| test_website (Cross-Website) | 91,3 | 97,3 | 90,8 | 97,3 |
| test_domain (Cross-Domain) | 91,8 | 97,2 | 91,7 | 97,4 |

Calibración: Brier score en torno a 0,31-0,33 (aproximadamente tercero de 114 modelos del board) y ECE en torno a 0,07-0,08 (mediana del board 0,084).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9,3 GB solo para pesos, más overhead de activaciones y KV cache; el tamaño del repo es de 9,3 GB.
- Con SGLang en FP8 al cargar, el consumo de pesos se reduce aproximadamente a la mitad (en torno a 4,7 GB), más overhead.
- GPU recomendadas: A100 o H100 para producción con SGLang; RTX 4090 (24 GB) suficiente para bf16 en una sola GPU.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB o más en bf16, y en 8 GB con cuantización adicional no documentada.
- Opciones de despliegue: SGLang 0.5.21 con endpoint `/v1/systemone` (recomendado, FP8 al cargar), o `knowline_server.py` con backend transformers (más lento, bf16). Requiere transformers 5.12.1.
- Latencia y throughput: no disponibles de forma explícita; al no generar texto y hacer un forward pass por pregunta, la latencia es sustancialmente menor que la de un modelo generativo equivalente, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | DI 0.3 público | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KnowLine-4B-Gen3 | 4,66B | No disponible | 63,11 | Apache-2.0 | Pesos en Hugging Face |
| KnowLine-4B-Gen4 | 4B | No disponible | 64,90 | No disponible en la información | Pesos en Hugging Face |
| Perplexity Decider v1.1 | 27B | No disponible | 62,25 | No disponible | Board |
| Clef | 27B | No disponible | 61,71 | No disponible | Board |
| Jev 1.13 | API | No disponible | 57,96 | No disponible | API |
| ezjev 4B s2 | 4B | No disponible | 50,82 | No disponible | Board |

Frente a modelos de su mismo tamaño en el board, KnowLine-4B-Gen3 supera en más de 12 puntos al mejor modelo ≤5B listado (ezjev 4B s2, 50,82). Frente a modelos de 27B como Perplexity Decider v1.1, la diferencia es de menos de un punto en el suite público, aunque el modelo grande gana en conocimiento y razonamiento (52,0 frente a 43,9) mientras KnowLine gana en retrieval y routing (70,9 frente a 61,3) y en tools y agents (86,6 frente a 78,9).

## Limitaciones y advertencias

- Todos los resultados de benchmarks son autoevaluados por el autor y no han sido verificados por terceros.
- El Decision Index 0.3 completo incluye tests privados que solo ejecutan los mantenedores; el modelo aún no tiene puntuación completa.
- El rendimiento en conocimiento y razonamiento es bajo en términos absolutos (43,9), muy por debajo de modelos de 27B como Perplexity Decider v1.1 (52,0) y Jev 1.13 (53,9).
- La evaluación en Mind2Web usa un protocolo simplificado (selección entre el objetivo y hasta 5 candidatos), más fácil que el original; no es comparable con el leaderboard oficial.
- Idiomas limitados a inglés y chino (simplificado y tradicional); no se declara soporte de castellano.
- La longitud de contexto no está documentada en la información disponible.
- El modelo no genera texto: no es adecuado para tareas generativas, solo para decisión y clasificación sobre opciones predefinidas.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Qwen3.5-4B para usos comerciales.
- Riesgo de alucinación en las probabilidades: aunque la calibración es buena (ECE en torno a 0,07-0,08), no es perfecta y conviene aplicar umbrales en producción.
- El modelo se declara independiente y no afiliado a TypeSafe ni a Jev; la compatibilidad con clientes Jev es de interfaz, no de respaldo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PelaAI/KnowLine-4B-Gen3
- Versión anterior Gen2: https://huggingface.co/PelaAI/KnowLine-4B-Gen2
- Versión Gen1: https://huggingface.co/PelaAI/KnowLine-4B-Gen1
- Versión Gen4: https://huggingface.co/PelaAI/KnowLine-4B-Gen4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Guía de inferencia (INFERENCE.md): referenciada en la model card, disponible en el repositorio del modelo
- README en chino (README.zh.md): referenciado en la model card, disponible en el repositorio del modelo
