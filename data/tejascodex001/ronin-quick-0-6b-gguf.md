# Tejascodex001/ronin-quick-0.6b-GGUF

## Resumen

Ronin Quick 0.6B es un modelo de clasificación de intenciones en inglés, derivado de Qwen/Qwen3-0.6B y afinado mediante LoRA por el usuario Tejascodex001. Su objetivo es interpretar frases cortas dictadas por voz a un asistente para macOS llamado Ronin y asignar cada frase a una de 19 etiquetas (una letra de la A a la S) que representan acciones rápidas del sistema: subir o bajar volumen, silenciar, ajustar brillo, controlar reproducción multimedia, cambiar entre modelos de IA (Claude, DeepSeek) o descartar la petición como pregunta, tarea, trabajo en una aplicación o charla trivial.

El modelo no conversa ni ejecuta acciones: únicamente devuelve una letra con su probabilidad asociada. Está empaquetado en formato GGUF de 8 bits para su uso con llama.cpp y suma 596.049.920 parámetros con una ventana de contexto heredada del modelo base, 32.768 tokens. Su relevancia práctica reside en que demuestra un patrón habitual en asistentes de voz locales: un modelo pequeño de clasificación de intenciones como router previo a un LLM mayor, con umbral de confianza (0,84-0,89) para evitar acciones erróneas.

La ficha se apoya exclusivamente en la información publicada en el repositorio de Hugging Face; los apartados que dependen de datos no publicados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-0.6B), afinado con LoRA y fusionado |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen3-0.6B soporta 32.768 tokens) |
| Tipos de cuantizacion | 8 bits (GGUF q8_0) |
| Idiomas soportados | inglés (inglés-hindi funciona de forma irregular) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer denso de la familia Qwen3. Sobre el modelo base se aplicó un afinado con LoRA en aproximadamente 9.500 frases en inglés generadas artificialmente y etiquetadas por DeepSeek, sin uso de grabaciones reales ni conversaciones de usuarios. Posteriormente los adaptadores se fusionaron y el resultado se convirtió a GGUF de 8 bits.

La tarea es de clasificación mediante generación restringida a un token: el prompt solicita explícitamente una carta (A-S) y la recomendación de inferencia es `max_tokens: 1`, `temperature: 0`, `logprobs: true`, `top_logprobs: 20` y desactivación del modo de razonamiento (`enable_thinking: false`, es decir, se recomienda no activar las etiquetas think que emplea Qwen3). La probabilidad asociada a la letra elegida actúa como puntuación de confianza. En la model card se menciona que el entrenamiento se ajustó a una plantilla fija, por lo que la formulación del prompt debe respetarse.

## Capacidades

- Clasificación de intenciones sobre 19 etiquetas (A-S) definidas en un prompt fijo.
- Salida de un único token (una letra) acompañado de logprobs para medir la confianza.
- Reconocimiento de comandos de sistema: volumen, silencio, brillo y control de reproducción multimedia.
- Selección de modelo de IA destino (Claude 1, Claude 2, DeepSeek, "list", "usual").
- Clasificación de frases que no son comandos rápidos: preguntas, tareas, trabajo en aplicaciones o archivos, y charla trivial.
- Tratamiento de amalgamas fonéticas típicas de ASR en inglés (`clot`, `cloud` para Claude; `deep sick`, `dipsik`, `deep sea` para DeepSeek).
- Capacidad multilingüe muy limitada: inglés únicamente, con aceptación parcial de inglés-hindi.
- No conversa, no ejecuta acciones y no dispone de tool calling, agentes ni visión.

## Casos de uso

- Enrutado de voz en un asistente de escritorio para macOS: Ronin Quick clasifica cada frase dictada y devuelve la letra de acción; el asistente ejecuta después el control real. Es adecuado porque 596 millones de parámetros con GGUF q8_0 caben en CPU y su salida de un solo token minimiza la latencia percibida en la fase de clasificación.
- Desambiguación de comandos ambiguos o con jerga de ASR: el modelo reconoce variantes como `cloud` o `deep sea` gracias al entrenamiento específico con esas transcripciones; útil en pipelines donde el reconocedor comete esos errores frecuentes.
- Filtro previo (gate) antes de un LLM mayor: las frases clasificadas como P (pregunta), Q (cosa), R (trabajo) o S (charla) se envían a un modelo de lenguaja grande, mientras que A-O se resuelven localmente, reduciendo coste y latencia.
- Control multimedia en escritorio sin conexión: acciones de play, pause, next, previous resueltas por el modelo local en GGUF, sin depender de servicios en la nube.
- Ajuste de brillo y volumen por voz en entornos accesibilidad: frases como "my eyes hurt from this bright screen" se clasifican como F (dimmer) con probabilidad 0,91, lo que permite automatizar ajustes de pantalla a usuarios con problemas de visión.
- Validación de umbral de confianza en producción: la salida con `logprobs` permite aplicar un umbral (0,84-0,89 según la model card) para descartar clasificaciones dudosas; útil como ejemplo de diseño de guardarraíles para pipelines de voz.
- Integración con llama.cpp en entornos macOS: `llama-server -m ronin-quick-0.6b-q8_0.gguf` expone un endpoint compatible con OpenAI, por lo que ya está preparado para despliegues sencillos sin GPU dedicada.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la propia model card y miden aciertos y acciones erróneas dentro del sistema Ronin (con comprobación posterior de palabras simples y umbral de confianza de 0,84-0,89).

| Prueba (inglés salvo indicación) | Entendido | Acciones erróneas |
|---|---|---|
| Prueba nueva, 214 frases | 80 de 81 | 0 |
| Prueba propia de Ronin, 194 frases | 97 de 104 | 0 |
| Muchos tipos de hablantes, algo de inglés-hindi, 248 frases | 150 de 160 | 1 |
| Frases difíciles, algo de inglés-hindi, 227 frases | 97 de 105 | 7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 596 millones de parámetros en q8_0 el peso ronda los 0,6 GB, por lo que la inferencia cabe en unos 1-1,5 GB de memoria en total contando el contexto.
- GPU recomendadas: no disponible. Dado el tamaño, cualquier GPU con 2 GB o más de VRAM es suficiente en la práctica; la model card no lista GPU concretas.
- GPU de consumo: cabe previsiblemente en cualquier GPU de consumo con 4 GB o más (RTX 3060, RTX 4090, Apple Silicon), pero no hay mediciones publicadas.
- Opciones de despliegue: llama.cpp (`llama-server -m ronin-quick-0.6b-q8_0.gguf`), compatible con endpoints OpenAI (`endpoints_compatible`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y rendimiento: no disponibles. La model card indica que las pruebas se ejecutaron en una GPU en la nube y que la velocidad en un Mac no se ha medido todavía.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Naturaleza | Licencia |
|---|---|---|---|---|
| Ronin Quick 0.6B | 596M | no disponible (base: 32.768) | Clasificador de intenciones afinado desde Qwen3-0.6B | Apache-2.0 |
| Qwen3-0.6B | 0.6B | 32.768 | LLM generalista | Apache-2.0 |
| Qwen3-1.7B | 1.7B | 32.768 | LLM generalista | Apache-2.0 |

No hay resultados de benchmarking comparables publicados. Ronin Quick 0.6B no es un LLM de uso general, sino un clasificador especializado; la comparación significativa es frente a su modelo base Qwen3-0.6B, del que hereda arquitectura y licencia, y frente a otros tamaños de la familia Qwen3.

## Limitaciones y advertencias

- Solo inglés. El inglés mezclado con hindi funciona a veces y a menudo de forma incorrecta.
- Frases muy cortas o raras ("volume please", "pause can you hear me") pueden leerse mal; el propio autor cita que "i can barely hear it" produce unmute en lugar de louder con probabilidad 0,79.
- Riesgo de acciones erróneas cuando no se aplica comprobación posterior ni umbral de confianza; el autor recomienda usar el modelo solo para acciones fácilmente reversibles.
- Dependencia fuerte de la plantilla del prompt: si se cambia la formulación, la asignación de letras puede degradarse.
- Entrenamiento exclusivamente sintético (frases generadas y etiquetadas por DeepSeek); no se han usado grabaciones reales, lo que puede introducir sesgos propios del generador y de la distribución de frases inventadas.
- Licencia Apache-2.0: permite uso comercial y modificación, siempre que se cumplan las obligaciones de atribución y aviso de cambios; se debe revisar también la licencia del modelo base Qwen3-0.6B (también Apache-2.0).
- Riesgo de alucinación no aplica en el sentido de generación libre, pero sí de clasificación incorrecta cuando la confianza es baja; la model card aconseja ignorar respuestas por debajo de 0,84.
- No hay mediciones de rendimiento en macOS, el entorno objetivo declarado del asistente.

## Enlaces

- [Hugging Face: Tejascodex001/ronin-quick-0.6b-GGUF](https://huggingface.co/Tejascodex001/ronin-quick-0.6b-GGUF)
- [Modelo base: Qwen/Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B)
