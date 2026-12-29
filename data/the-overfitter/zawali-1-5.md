# The-Overfitter/zawali-1.5

## Resumen

Zawali-1.5 es un modelo de lenguaje de 9.000 millones de parámetros publicado por The-Overfitter y derivado de Jais-3 (familia de modelos árabes de G42/Inception). Se construye mediante *task arithmetic* (fusión de pesos) combinando el checkpoint oficial Jais-3 SFT con un checkpoint de *continual pretraining* (CPT) especializado en darija argelina y arabizi, más capas de frontera aumentadas con ruido en los índices `[0, 1, 34, 35]`.

El objetivo es cubrir un hueco concreto: el árabe magrebí hablado (darija argelina en escritura árabe), el arabizi (árabe latinizado con numerales `3`, `7`, `9`, `5`) y el code-switching franco-árabe, manteniendo a la vez las capacidades de razonamiento, código e instrucciones del Jais-3 SFT original. La model card reporta mejoras medibles en NLL y chrF en tareas de traducción y generación en formato chat, así como una mejor alineación semántica entre lenguas en la capa 21.

Es relevante porque los modelos multilingües generalistas suelen degradarse ante variantes dialectales no estándar y ante texto ruidoso; Zawali-1.5 demuestra que una fusión de pesos bien calibrada puede mejorar el rendimiento en dialecto sin sacrificar el modelo base, con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Jais-3, `AutoModelForCausalLM` con `custom_code`) |
| Parametros totales | 8.999.178.240 (aproximadamente 9,0 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card usa float16 y bfloat16) |
| Idiomas soportados | ar, en, fr (con especialización en darija argelina y arabizi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 18,0 GB) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una fusión por *task arithmetic* entre el checkpoint oficial Jais-3 SFT y un checkpoint de CPT en darija/arabizi, con capas de frontera (`[0, 1, 34, 35]`) sometidas a aumento de ruido multidireccional. La model card describe el resultado como un `AutoModelForCausalLM` estándar de Hugging Face, aunque requiere `trust_remote_code=True` por el código personalizado asociado a la arquitectura Jais-3.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí se documenta la metodología de evaluación: ejemplos *held-out* con comprobación de fugas, plantilla de chat nativa de Jais-3 y una variante `arabizi_noisy` que aplica un 65 % de ruido ortográfico argelino a nivel de palabra. También se mide la alineación entre lenguas en la capa 21 con recuperación R@1 y *effective rank* (163,7–168,3), lo que indica que la fusión no provoca colapso de rango efectivo.

## Capacidades

- Generación de texto conversacional en darija argelina (escritura árabe), arabizi y code-switching franco-árabe.
- Traducción bidireccional entre arabizi, darija, inglés y francés, incluida entrada ruidosa.
- Razonamiento paso a paso mediante modo *thinking* activable (`enable_thinking=True`), con etiquetas think nativas de Jais-3.
- Respuestas directas y rápidas con `enable_thinking=False` para chat y traducción.
- Capacidades heredadas de Jais-3 SFT: razonamiento, generación de código y seguimiento de instrucciones.
- Soporte de plantilla de chat nativa y *system prompt* configurable.
- Capacidades multilingües en árabe, inglés y francés.
- No se documentan tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Atención al cliente en argelino: el modelo gestiona conversaciones multi-turno en darija y arabizi, incluyendo mensajes con ortografía inconsistente, gracias al entrenamiento específico con ruido ortográfico del 65 %.
- Traducción de contenido generado por usuarios: normalización y traducción al inglés de comentarios y reseñas escritos en arabizi, con mejor NLL (3,645 frente a 3,887) y chrF (31,75 frente a 27,08) que el SFT oficial.
- Localización de producto al magrebí: generación de textos de marketing y microcopy en darija argelina a partir de originales en inglés, usando `en2da` con chrF de 21,42.
- Moderación de contenido dialectal: clasificación y reformulación de mensajes en árabe magrebí y franco-árabe, aprovechando la alineación semántica entre lenguas medida en la capa 21 (R@1 de 0,985 en `darija > arabizi`).
- Asistente de código con interfaz en árabe: el modelo conserva las capacidades de código de Jais-3 SFT y permite explicar o comentar código en darija o árabe estándar.
- Búsqueda semántica multilingüe: uso de las representaciones de la capa 21 para recuperación entre darija, arabizi e inglés, con R@1 de 0,975 en `english > darija` y 0,830 en `english > arabizi`.
- Chatbot educativo con razonamiento visible: activando `enable_thinking=True` con `max_new_tokens >= 512`, el modelo muestra el razonamiento antes de responder, útil en tutoría de matemáticas o ciencias.

## Benchmarks y rendimiento

Resultados de la model card frente al Jais-3 SFT oficial (intervalos de confianza bootstrap del 95 %):

| Tarea | Metrica | Official SFT | Zawali-1.5 | Delta (IC 95 %) |
|---|---|---|---|---|
| `ar2en` (arabizi limpio a inglés) | NLL | 3,887 | 3,645 | -0,243 [-0,340, -0,156] |
| `ar2en_noisy` (arabizi ruidoso a inglés) | NLL | 4,211 | 3,933 | -0,278 [-0,354, -0,206] |
| `da2en` (darija a inglés) | NLL | 3,701 | 3,511 | -0,190 [-0,280, -0,107] |
| `en2da` (inglés a darija) | NLL | 4,294 | 4,017 | -0,277 [-0,342, -0,219] |
| `ar2en` | chrF | 27,08 | 31,75 | +4,67 [+0,581, +9,266] |
| `ar2en_noisy` | chrF | 18,19 | 21,31 | +3,12 [-0,812, +8,167] |
| `da2en` | chrF | 37,00 | 41,17 | +4,17 [-0,879, +9,605] |
| `en2da` | chrF | 20,45 | 21,42 | +0,97 [-2,900, +4,875] |

Alineación entre lenguas en la capa 21 (N = 200, azar R@1 = 0,005):

| Direccion | CPT R@1 | Official SFT R@1 | Zawali-1.5 R@1 |
|---|---|---|---|
| `darija > arabizi` | 0,915 | 0,950 | 0,985 |
| `english > darija` | 0,950 | 0,955 | 0,975 |
| `darija > english` | 0,860 | 0,925 | 0,925 |
| `arabizi > darija` | 0,835 | 0,840 | 0,890 |
| `english > arabizi` | 0,730 | 0,790 | 0,830 |
| `arabizi > english` | 0,420 | 0,635 | 0,615 |
| `arabizi_noisy > darija` | 0,515 | 0,520 | 0,560 |
| `arabizi_noisy > english` | 0,160 | 0,320 | 0,305 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- En float16, 9,0 B parámetros ocupan aproximadamente 18 GB de VRAM solo en pesos; con caché KV y margen de generación se recomienda contar con 20–24 GB.
- En bfloat16 el requisito es equivalente (18 GB de pesos) y se recomienda su uso en GPUs Ampere, Hopper o Blackwell (A100, H100, RTX 4090).
- En GPUs consumer: una RTX 4090 (24 GB) puede ejecutar el modelo en float16/bfloat16 con `device_map="auto"`; tarjetas de 16 GB requieren cuantización, no documentada en la model card.
- No se documentan cuantizaciones GGUF ni versiones para llama.cpp, Ollama o TGI.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `trust_remote_code=True`, con `device_map="auto"`; el tamaño de 18 GB es compatible con vLLM si se añade soporte para el código personalizado, aunque no está confirmado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zawali-1.5 | 9,0 B | no disponible | Darija argelina y arabizi sobre Jais-3 | Apache 2.0 | Hugging Face |
| Jais-3 SFT oficial | no disponible (familia Jais-3) | no disponible | Árabe generalista e inglés | no disponible en la información | Hugging Face |
| Checkpoint CPT darija/arabizi | no disponible | no disponible | CPT dialectal sin ajuste SFT | no disponible | no disponible |

La comparativa se limita a los dos puntos de referencia explícitos en la model card (Jais-3 SFT oficial y el checkpoint CPT). No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo hereda los sesgos del corpus de Jais-3 y del CPT en darija; no se documenta ninguna evaluación de sesgos.
- Riesgo de alucinación no cuantificado: no hay benchmarks de veracidad ni de tasas de alucinación.
- La evaluación se centra en traducción y alineación semántica; el rendimiento en razonamiento, código y matemáticas solo se afirma cualitativamente ("preserva las capacidades de Jais-3 SFT"), sin métricas.
- En `arabizi > english` y `arabizi_noisy > english`, Zawali-1.5 obtiene R@1 ligeramente inferior al SFT oficial (0,615 frente a 0,635; 0,305 frente a 0,320), por lo que la mejora no es uniforme en todas las direcciones.
- Los intervalos de confianza de chrF en `ar2en_noisy`, `da2en` y `en2da` cruzan el cero, así que esas mejoras no son estadísticamente concluyentes.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene revisarlo antes de desplegar en producción.
- La longitud de contexto no está documentada, lo que dificulta planificar cargas con entradas largas.
- Licencia Apache 2.0: permite uso comercial, pero deben cumplirse las obligaciones de atribución y aviso de cambios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/The-Overfitter/zawali-1.5
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
