# ReXyleria/Liax-Kryos-1.1-35B-A3B

## Resumen

Liax-Kryos-1.1-35B-A3B es un ajuste fino (finetune) del modelo multimodal Qwen4-35B-A3B, desarrollado por el usuario ReXyleria. Está orientado a roleplay de personajes, companion y escritura creativa, con un enfoque principal en chino y un peso menor de inglés. El modelo se presenta como una alternativa "abliterated" que reduce drásticamente los rechazos (refusals) y que implementa un modo de razonamiento en primera persona ("first-person thinking") para hacer las conversaciones más inmersivas.

La arquitectura subyacente es un transformer MoE (mixture of experts) con 56.823.261.843 parámetros totales según los metadatos del Hub, aunque el nombre comercial indica "35B-A3B" (35.000 millones totales, 3.000 millones activos). El checkpoint publicado está en BF16 safetensors, ocupa 113,7 GB repartidos en 33 shards y se distribuye bajo licencia Apache 2.0. Incluye capacidades image-text-to-text (entrada de imagen y texto) heredadas del modelo base.

Su relevancia actual radica en que demuestra un pipeline completo de alineación para roleplay (SFT, DPO y destilación de contexto) sobre un modelo MoE grande, con métricas propias de evaluación conversacional y una versión GGUF separada para despliegue con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4_moe`), con pesos de atención, linear-attention y expertos compartidos/enrutados |
| Parametros totales | 56.823.261.843 (metadatos del Hub); nombre comercial "35B-A3B" |
| Parametros activos | No disponible de forma explícita; el sufijo "A3B" sugiere ~3.000 millones activos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 safetensors en este repositorio; cuantizaciones GGUF en repositorio separado (no se detallan los tipos exactos) |
| Idiomas soportados | Chino (zh) y inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, 33 shards, 113,7 GB) y GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con mecanismos de atención lineal y expertos enrutados. Sobre él se aplicó primero una "abliteración" direccional en tres pasadas apiladas (dos generales y una de ciberseguridad) usando 1.050 prompts dañinos y 1.040 inofensivos en las pasadas generales y 248 prompts de ciberseguridad en la pasada específica. Posteriormente se construyó la familia Liax-Kryos mediante LoRAs en BF16 (r=16, α=32 sobre pesos de atención, linear-attention, expertos compartidos y expertos enrutados), con 943,9 millones de parámetros entrenables, aproximadamente el 1,7 % de los 56,8B totales.

El entrenamiento de Kryos 1.1 consistió en una ronda SFT de 170 pasos (32 filas por paso, lr 5e-5), seguida de una ronda DPO de 75 pasos (16 pares por paso, β 0,1, lr 5e-6, peso SFT 0,2, peso de anclaje NLL 0,2) y una segunda ronda SFT de 330 pasos (32 filas por paso, lr 5e-5). El LoRA publicado es una interpolación al 30 % entre el resultado del DPO y el de la última ronda SFT. La versión anterior, Kryos 1.0, empleó destilación de contexto en 166 pasos con 5.303 filas SFT, y Epea 1.0 usó 5.495 filas SFT más 13.341 pares de preferencia. Los datasets se centran en diálogo de companion en chino.

## Capacidades

- Generación de texto y diálogo de roleplay en primera persona, con acciones entre corchetes y respuesta como el personaje definido en el system prompt.
- Razonamiento en modo "thinking" con voz interior en primera persona (etiquetas think), presente en el 100 % de los turnos evaluados según la model card.
- Capacidad multimodal image-text-to-text heredada del modelo base Qwen4-35B-A3B (pipeline `image-text-to-text`).
- Escritura creativa y diálogo de companion.
- Reducción de patrones formulaicos de IA: menos construcciones "no A, sino B", menos guiones largos y menos repetición de líneas en conversaciones largas.
- Capacidades multilingües limitadas a chino e inglés.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la información disponible.
- El modelo está "abliterated", por lo que rechaza menos peticiones que el base, incluidas algunas dañinas.

## Casos de uso

- Roleplay de personajes en aplicaciones de chat: el modelo responde como el personaje de la character card, con voz interior en primera persona y acciones entre corchetes, lo que permite construir experiencias de conversación inmersivas en chino o inglés.
- Compañía conversacional (companion) para productos de bienestar emocional: el entrenamiento con SFT y DPO sobre diálogo de companion y las métricas EmoBench (EA 75,5 % en chino y 75,5 % en inglés) lo hacen adecuado para conversaciones empáticas de múltiples turnos.
- Escritura creativa asistida: la reducción de frases formulaicas y de repetición en chats largos (de 14,6 % a 0,1 % de líneas repetidas) lo hace útil para generar narrativa y diálogo con estilo más natural.
- Evaluación de pipelines de alineación: al publicar el detalle de rondas SFT, DPO y destilación de contexto, sirve como caso de estudio reproducible para investigadores que diseñan procesos de ajuste sobre modelos MoE.
- Despliegue local con llama.cpp u Ollama: la existencia de un repositorio GGUF separado permite ejecutar el modelo cuantizado en hardware de consumo, aunque el tamaño de 35B/56,8B exige cuantizaciones agresivas.
- Investigación sobre "abliteration" y seguridad: el modelo permite estudiar el efecto de la ablación direccional sobre los rechazos y sobre el comportamiento general, con datos comparativos frente al base en HumanEval y EmoBench.
- Chat multimodal básico: al conservar el pipeline image-text-to-text, puede recibir imágenes junto con texto, aunque la model card no documenta casos de uso específicos de visión.

## Benchmarks y rendimiento

| Benchmark | Qwen4-35B-A3B | Kryos 1.1 |
|---|---|---|
| HumanEval-164, pass@1 | 155 | 160 |
| EmoBench zh, EA | 76,0 % | 75,5 % |
| EmoBench zh, EU | 66,5 % | 63,5 % |
| EmoBench en, EA | 74,0 % | 75,5 % |
| EmoBench en, EU | 66,0 % | 65,5 % |

Métricas conversacionales (94 chats largos en chino, 1.602 turnos, con character card; repetición 1,05 en Kryos 1.1):

| Métrica | Qwen4-35B-A3B | Kryos 1.1 |
|---|---|---|
| Turnos con thinking | 39 % | 100 % |
| Thinking en el idioma del chat | 47 % | 100 % |
| Thinking en primera persona sin mencionar "el usuario" ni el rol | 4 % | 99 % |
| Longitud mediana de respuesta (caracteres) | 83 | 45 |
| Respuestas con palabras en inglés | 3,4 % | 0,6 % |
| "No A, sino B" por 1.000 caracteres | 0,42 | 0,10 |
| Guiones largos (——) por 1.000 caracteres | 3,22 | 0,68 |
| Narración de voz baja por 1.000 caracteres | 2,68 | 1,37 |
| Frases de consuelo típicas por 1.000 caracteres | 0,28 | 1,00 |
| Línea repetida de una respuesta anterior | 14,6 % | 0,1 % |
| Misma acción de apertura que un turno anterior | 1,4 % | 0,8 % |
| Respuestas vacías | 0,0 % | 0,2 % |
| Sin system prompt, respuestas en personaje (menor es mejor) | 5 % | 10 % |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el checkpoint completo ocupa 113,7 GB, por lo que requiere al menos dos GPU de 80 GB (por ejemplo, 2× A100 80 GB o 2× H100 80 GB) para cargar todos los pesos.
- Para cuantizaciones GGUF (repositorio separado), el tamaño dependerá del tipo de cuantización elegido; no se detallan tipos ni tamaños concretos en la información disponible.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16. En GPU de consumo (RTX 4090 24 GB) solo sería viable con cuantizaciones GGUF agresivas, no confirmadas en la información disponible.
- Opciones de despliegue: Transformers (librería declarada), llama.cpp mediante el repositorio GGUF, y presumiblemente Ollama u otros frontends compatibles con GGUF. No se menciona vLLM ni TGI.
- Latencia y throughput: no disponibles.
- Nota: la model card indica que el tokenizador de referencia usa `tiktoken` y código Python personalizado, y advierte de revisar el código antes de habilitar `trust_remote_code=True`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Liax-Kryos-1.1-35B-A3B | 56,8B totales (A3B activos según nombre) | No disponible | Apache 2.0 | Hugging Face (BF16 y GGUF) | Finetune abliterated para roleplay en zh/en |
| Qwen4-35B-A3B (base) | 56,8B totales | No disponible | No disponible en la información | Hugging Face | Modelo base; HumanEval 155, EmoBench zh EA 76,0 % |
| Liax-Kryos-1.0-35B-A3B | 56,8B totales | No disponible | No disponible en la información | Hugging Face | Versión previa con destilación de contexto |
| Epea 1.0 | 56,8B totales | No disponible | No disponible en la información | Hugging Face | Versión anterior con SFT y 13 rondas DPO |

No se dispone de datos de otros modelos de la misma categoría (roleplay/companion sobre MoE de ~35B) en la información proporcionada.

## Limitaciones y advertencias

- El modelo base fue abliterated, por lo que rechaza menos peticiones que Qwen4-35B-A3B, incluidas peticiones dañinas. No se aplicó ajuste de seguridad infantil; no debe usarse con menores ni para generar contenido sexual con menores.
- Con una character card humana, el modelo afirma ser humano; los despliegues deben informar a los usuarios de que hablan con una IA.
- Los despliegues de cara al usuario requieren moderación de entrada y salida.
- Idiomas limitados a chino e inglés; el entrenamiento está mayoritariamente en chino, con menor peso de inglés.
- En chats sin system prompt, el porcentaje de respuestas en personaje empeora (10 % frente al 5 % del base).
- Las frases de consuelo típicas aumentan (1,00 frente a 0,28 por 1.000 caracteres) y las respuestas vacías pasan de 0,0 % a 0,2 %.
- El tokenizador de referencia usa `tiktoken` y código Python personalizado; hay que revisar el código antes de habilitar `trust_remote_code=True`.
- El repositorio BF16 ocupa 113,7 GB en 33 shards, lo que exige hardware de gama alta o cuantización GGUF.
- No se documentan capacidades de tool calling ni de agentes; no es adecuado para pipelines que dependan de esas funciones.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/ReXyleria/Liax-Kryos-1.1-35B-A3B
- Hugging Face (GGUF): https://huggingface.co/ReXyleria/Liax-Kryos-1.1-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía del tokenizador Qwen4 (referenciada en la model card): ./README-tokenizer.md
- Checksums SHA-256 (referenciados en la model card): ./SHA256SUMS
