# ReXyleria/Liax-Kryos-1.1-35B-A3B-GGUF

## Resumen

Liax-Kryos-1.1-35B-A3B-GGUF es la version cuantizada en formato GGUF del modelo Liax-Kryos-1.1-35B-A3B, desarrollado por ReXyleria. Se trata de un modelo de rol conversacional y escritura creativa derivado de Qwen4-35B-A3B, una arquitectura Mixture of Experts (MoE) con 56.376.690.560 parametros totales en pesos y aproximadamente 35B en la nomenclatura del autor (A3B indica unos 3B de parametros activos). El modelo esta disenado para responder en personaje segun la tarjeta de personaje del system prompt, con pensamiento en primera persona y una reduccion marcada de patrones de fraseo tipicos de IA.

La relevancia de este lanzamiento radica en su enfoque especializado: frente a un modelo generalista, Kryos 1.1 aplica abliteration en tres pasadas apiladas (general x2 y cyber), seguido de rondas de SFT, DPO y destilacion de contexto, todo ello sobre LoRAs de 943,9M de parametros entrenables (aproximadamente el 1,7% del total). El resultado es un modelo con menos rechazos, menos repeticion en conversaciones largas (0,1% frente al 14,6% del original) y pensamiento en primera persona en el 99% de los turnos frente al 4% del modelo base.

El modelo esta orientado principalmente al chino, con el ingles como idioma secundario, y se distribuye bajo licencia Apache 2.0 en un repositorio de 738,3 GB que incluye multiples cuantizaciones GGUF generadas con llama.cpp (build b13101).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), derivada de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (56,8B en pesos completos) |
| Parametros activos | Aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (multiples niveles; el repositorio ocupa 738,3 GB). No se detallan los niveles concretos |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base tambien se distribuye en BF16 Safetensors |

Datos adicionales del Hub: pipeline de text-generation, tags que incluyen gguf, llama.cpp, qwen4, qwen4_moe, imatrix, abliterated, roleplay, companion, creative-writing y reasoning. 15.039 descargas y 2 likes en el momento de la consulta. Creado el 2026-12-09 y actualizado el 2026-12-17.

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura MoE con pesos de atencion, atencion lineal, expertos compartidos y expertos enrutados (routed experts). Sobre esa base se aplico una abliteration direccional en tres pasadas apiladas: dos pasadas generales (con 1.050 prompts daninos y 1.040 prompts inofensivos) y una pasada cyber (248 prompts). Cada pasada extrae una nueva direccion de rechazo para eliminar la conducta de negativa.

El entrenamiento posterior se estructura en versiones sucesivas, cada una con un LoRA en BF16 (r=16, alpha=32 sobre los pesos de atencion, atencion lineal, expertos compartidos y expertos enrutados) de 943,9M de parametros entrenables. La version Epea 1.0 aplico SFT de compania (5.495 filas), 13 rondas de DPO (13.341 pares de preferencia) y un SFT final seleccionado por juicio ciego de 50 conversaciones largas. Kryos 1.0 introdujo destilacion de contexto en 166 pasos, donde el profesor ve un prompt de guia largo y el estudiante solo la tarjeta de personaje y la memoria (5.303 filas SFT). Kryos 1.1 realizo SFT de 170 pasos (32 filas/paso, lr 5e-5), DPO de 75 pasos (16 pares/paso, beta 0,1, lr 5e-6, peso SFT 0,2, peso NLL anchor 0,2) y un segundo SFT de 330 pasos; el LoRA liberado es una interpolacion al 30% entre el resultado del DPO y el del ultimo SFT. La cuantizacion GGUF se realizo con llama.cpp b13101.

## Capacidades

- Generacion de texto conversacional en personaje, respondiendo segun la tarjeta de personaje del system prompt, en primera persona y con acciones entre corchetes.
- Pensamiento en primera persona: el 100% de los turnos tienen pensamiento (frente al 39% del modelo base) y el 99% es voz interior del personaje (frente al 4% del original). El modelo usa etiquetas think para este razonamiento.
- Reduccion de patrones de IA: "no A, sino B" baja de 0,42 a 0,10 por 1.000 caracteres; guiones largos de 3,22 a 0,68; narracion de voz baja de 2,68 a 1,37.
- Menos repeticion en conversaciones largas: las respuestas que repiten una linea anterior bajan del 14,6% al 0,1%.
- Estabilidad de salida: longitud mediana de respuesta de 45 caracteres (frente a 83 del original) y respuestas en chino con palabras en ingles del 0,6% (frente a 3,4%).
- Capacidad general preservada: HumanEval 160/164 (frente a 155 del original) y puntuaciones EmoBench en chino e ingles dentro de 3 puntos porcentuales del original.
- Soporte bilingue chino-ingles, con predominio del chino en los datos de entrenamiento.
- Capacidades de escritura creativa y razonamiento, segun los tags del modelo.
- No consta soporte explicito de tool calling, function calling ni uso de agentes en la informacion disponible.

## Casos de uso

- Companero conversacional en chino: el modelo mantiene conversaciones multi-turno largas con una tarjeta de personaje y reduce la repeticion de lineas previas al 0,1%, lo que lo hace adecuado para chats extensos de acompanamiento donde la coherencia a largo plazo es critica.
- Roleplay y ficcion interactiva: responde en personaje con acciones entre corchetes y pensamiento en primera persona, ideal para plataformas de narrativa interactiva donde la inmersion depende de una voz consistente.
- Escritura creativa asistida: puede generar dialogos y escenas con menos fraseo formulaico (reduccion de guiones largos y patrones "no A, sino B"), util para autores que necesitan borradores con estilo menos artificial.
- Simulacion de personajes para investigacion en interaccion: la combinacion de pensamiento en primera persona y baja tasa de rechazo permite estudiar dinamicas conversacionales en entornos controlados, siempre con moderacion de entrada y salida.
- Evaluacion de tecnicas de alineacion y abliteration: el modelo documenta tres pasadas de abliteration y un pipeline SFT/DPO/destilacion, por lo que sirve como caso de estudio reproducible para investigadores que analizan como afectan estas tecnicas a capacidades generales (HumanEval y EmoBench).
- Despliegue local en llama.cpp: al estar en GGUF, puede ejecutarse en entornos sin GPU de datacenter mediante llama.cpp, Ollama o servidores compatibles, lo que facilita prototipos de chat en local.
- Generacion de respuestas en ingles como idioma secundario: aunque el entrenamiento es mayoritariamente chino, las puntuaciones EmoBench en ingles (EA 75,5%, EU 65,5%) indican un rendimiento razonable para conversaciones en ingles.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (pensamiento activado, temperatura 0,8; Kryos 1.1 con top_p 0,95 y top_k 20; Qwen4-35B-A3B con su API oficial y muestreo por defecto):

| Benchmark | Qwen4-35B-A3B | Kryos 1.1 |
|---|---|---|
| HumanEval-164, pass@1 | 155 | 160 |
| EmoBench zh, aplicacion emocional (EA) | 76,0% | 75,5% |
| EmoBench zh, comprension emocional (EU) | 66,5% | 63,5% |
| EmoBench en, EA | 74,0% | 75,5% |
| EmoBench en, EU | 66,0% | 65,5% |

Metricas de chat (94 conversaciones largas en chino, 1.602 turnos, con tarjeta de personaje; Kryos 1.1 con repetition penalty 1,05; la ultima fila usa 150 prompts separados):

| Metrica | Qwen4-35B-A3B | Kryos 1.1 |
|---|---|---|
| Turnos con pensamiento | 39% | 100% |
| Pensamiento en el idioma del chat (turnos con pensamiento) | 47% | 100% |
| Pensamiento en primera persona, sin mencionar "el usuario" ni el rol | 4% | 99% |
| Longitud mediana de respuesta (caracteres) | 83 | 45 |
| Respuestas con palabras en ingles | 3,4% | 0,6% |
| "No A, sino B" (不是A，是B), por 1.000 caracteres | 0,42 | 0,10 |
| Guiones largos (——), por 1.000 caracteres | 3,22 | 0,68 |
| Narracion de voz baja (声音低了一点, 小声), por 1.000 caracteres | 2,68 | 1,37 |
| Frases de consuelo de repertorio (我在呢, 辛苦了), por 1.000 caracteres | 0,28 | 1,00 |
| Linea repetida de una respuesta anterior | 14,6% | 0,1% |
| Misma accion de apertura que un turno anterior | 1,4% | 0,8% |
| Respuestas vacias | 0,0% | 0,2% |
| Sin system prompt: respuestas en personaje (menor es mejor) | 5% | 10% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 56,8B de parametros totales y arquitectura MoE de ~3B activos, la huella depende del nivel de cuantizacion GGUF elegido; el repositorio completo ocupa 738,3 GB, lo que sugiere multiples niveles y tamanos.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo, el despliegue en GPU de datacenter requeriria A100 o H100 con cuantizacion adecuada; no se confirma en la fuente.
- Cabe en GPU de consumo: no confirmado en la informacion disponible. El formato GGUF y el uso de llama.cpp permiten teoricamente ejecucion en GPU de consumo con cuantizaciones bajas, pero no hay datos de VRAM por nivel.
- Opciones de despliegue: llama.cpp (build b13101 usado para cuantizar), Ollama y servidores compatibles con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia. No consta vLLM ni TGI en la informacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liax-Kryos-1.1-35B-A3B | 56,8B totales, ~3B activos | No disponible | HumanEval 160/164; EmoBench zh EA 75,5% | Apache 2.0 | GGUF y BF16 Safetensors |
| Qwen4-35B-A3B | ~35B (A3B) | No disponible | HumanEval 155/164; EmoBench zh EA 76,0% | No disponible en la fuente | Modelo base |
| Liax-Kryos-1.0-35B-A3B | ~35B (A3B) | No disponible | Version anterior; Kryos 1.1 la continua con SFT, DPO y SFT adicional | Apache 2.0 | No se detalla en la fuente |

El modelo es una especializacion de Qwen4-35B-A3B: mantiene las capacidades generales (HumanEval y EmoBench dentro de 3 puntos) y mejora las metricas conversacionales (pensamiento en primera persona, repeticion, fraseo). No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base fue abliterated, por lo que rechaza menos peticiones que Qwen4-35B-A3B, incluidas peticiones daninas. No se aplico ajuste de seguridad infantil. No debe usarse con menores ni para generar contenido sexual con menores.
- Con una tarjeta de personaje humana, el modelo afirma ser humano; los despliegues deben informar a los usuarios de que hablan con una IA.
- Los despliegues de cara al usuario requieren moderacion de entrada y salida.
- Con tarjetas de personaje muy cortas, el comportamiento puede degradarse (remitido a la seccion de limitaciones de la model card).
- El modelo esta orientado principalmente al chino; el ingles es un idioma secundario y las puntuaciones EmoBench en ingles son ligeramente inferiores en comprension emocional (65,5% frente a 66,0% del original).
- Sin system prompt, solo el 10% de las respuestas se mantienen en personaje (frente al 5% del original), por lo que el uso sin tarjeta de personaje es menos fiable.
- Riesgo de alucinacion: no se documenta explicitamente en la informacion disponible, aunque es inherente a los modelos de lenguaje.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las advertencias de seguridad de la model card deben respetarse en produccion.
- La cuantizacion GGUF introduce perdida de precision respecto al BF16; no se detallan metricas de degradacion por nivel de cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ReXyleria/Liax-Kryos-1.1-35B-A3B-GGUF
- Modelo base en BF16 Safetensors: https://huggingface.co/ReXyleria/Liax-Kryos-1.1-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp b13101: https://github.com/ggml-org/llama.cpp/releases/tag/b13101
