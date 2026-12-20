# ReXyleria/Liax-Kryos-1.0-35B-A3B-GGUF

## Resumen

Liax-Kryos-1.0-35B-A3B-GGUF es la distribucion cuantizada en formato GGUF del modelo Liax-Kryos-1.1-35B-A3B, un modelo de rol conversacional en primera persona desarrollado por ReXyleria. Se trata de un ajuste fino del modelo base Qwen4-35B-A3B, una arquitectura MoE (Mixture of Experts) de 56.376.690.560 parametros totales con aproximadamente 3.000 millones de parametros activos por token, orientado principalmente a conversacion en chino con soporte secundario de ingles.

El modelo esta disenado para interpretar personajes definidos en el system prompt, con "thinking" en primera persona y una reduccion deliberada de patrones fraseologicos tipicos de IA. La relevancia actual radica en su enfoque especifico para companion y creative writing, con un proceso de abliteracion en tres pasadas que reduce significativamente los rechazos, y una cadena de entrenamiento que incluye SFT, DPO y destilacion de contexto.

La version GGUF esta cuantizada con llama.cpp b13101 mediante imatrix, lo que permite su despliegue en entornos con recursos limitados mediante llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 |
| Parametros activos | 35B-A3B (aproximadamente 3.000 millones activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (imatrix); cuantizaciones concretas no disponibles |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); BF16 safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura MoE con 56.376.690.560 parametros totales y aproximadamente 3.000 millones activos por token. Sobre esa base se aplico primero una abliteracion direccional en tres pasadas apiladas: dos pasadas generales (1.050 prompts daninos y 1.040 inofensivos) y una pasada especifica de ciberseguridad (248 prompts). Cada pasada extrae una nueva direccion de rechazo sobre los pesos de atencion, atencion lineal, expertos compartidos y expertos enrutados.

Posteriormente se aplicaron sucesivas rondas de ajuste mediante LoRA en BF16 (r=16, alpha=32, 943,9 millones de parametros entrenables, aproximadamente el 1,7% del total). La version Epea 1.0 incluyo SFT de companion (5.495 filas), 13 rondas de DPO (13.341 pares de preferencia) y un SFT final seleccionado por juicio ciego. Kryos 1.0 aplico destilacion de contexto en 166 pasos (5.303 filas SFT). Kryos 1.1 realizo un SFT inicial (170 pasos, 5.418 filas), DPO (75 pasos, 1.200 pares, beta 0,1), y un segundo SFT (330 pasos, 10.544 filas), con la LoRA final interpolada al 30% entre el resultado DPO y el ultimo SFT. La cuantizacion GGUF se genero con llama.cpp b13101.

## Capacidades

- Generacion de texto conversacional en chino (principal) e ingles (secundario).
- Interpretacion de personajes definidos en el system prompt, con respuestas en primera persona y acciones entre corchetes.
- Modo de razonamiento ("thinking") en primera persona: el 100% de los turnos incluye thinking, y el 99% de ese thinking es voz interior del personaje.
- Reduccion de patrones fraseologicos de IA: "no A, sino B" baja de 0,42 a 0,10 por 1.000 caracteres; guiones largos de 3,22 a 0,68; narracion en voz baja de 2,68 a 1,37.
- Menor repeticion en conversaciones largas: lineas repetidas de respuestas anteriores bajan del 14,6% al 0,1%.
- Respuestas mas estables: longitud mediana de 45 caracteres (original: 83) y menor presencia de palabras en ingles en respuestas chinas (0,6% frente a 3,4%).
- Capacidad general preservada: HumanEval 160/164 (original: 155/164) y puntuaciones EmoBench dentro de 3 puntos porcentuales del original.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Personajes conversacionales de acompanamiento en chino: el modelo esta optimizado para mantener conversaciones multi-turno en personaje, con thinking en primera persona que aporta coherencia emocional y reduce la sensacion de rigidez tipica de asistentes genericos.
- Roleplay creativo y escritura de ficcion interactiva: la reduccion de frases formulaicas (de 0,42 a 0,10 en "no A, sino B") y de repeticiones (del 14,6% al 0,1%) lo hace adecuado para narrativas largas donde la repeticion degrada la experiencia.
- Prototipado de chatbots de compania con despliegue local: al estar en GGUF, puede ejecutarse mediante llama.cpp u Ollama en hardware consumer, facilitando entornos de prueba sin infraestructura cloud.
- Evaluacion de tecnicas de abliteracion y alineacion: investigadores pueden usar el modelo como caso de estudio de como la abliteracion en tres pasadas afecta a la tasa de rechazo y a las capacidades generales (HumanEval, EmoBench).
- Generacion de dialogos con control de estilo: las instrucciones de formato de mensajes cortos permiten adaptar la longitud de respuesta (mediana de 45 caracteres) para interfaces de mensajeria.
- Investigacion sobre thinking en primera persona: el modelo sirve como referencia para estudiar como el razonamiento en primera persona afecta a la inmersion conversacional y a la coherencia de personaje.
- Escritura creativa asistida en chino: la preservacion de capacidades generales (HumanEval 160/164, EmoBench cercano al original) permite tareas de generacion textual mas alla del rol puro.

## Benchmarks y rendimiento

| Benchmark | Qwen4-35B-A3B | Kryos 1.1 |
|---|---|---|
| HumanEval-164, pass@1 | 155 | 160 |
| EmoBench zh, aplicacion emocional (EA) | 76,0% | 75,5% |
| EmoBench zh, comprension emocional (EU) | 66,5% | 63,5% |
| EmoBench en, EA | 74,0% | 75,5% |
| EmoBench en, EU | 66,0% | 65,5% |

Evaluacion de chat (94 conversaciones largas en chino, 1.602 turnos, con character card; mitad con instrucciones de formato de mensajes cortos; Kryos 1.1 con repetition penalty 1,05):

| Metrica | Qwen4-35B-A3B | Kryos 1.1 |
|---|---|---|
| Turnos con thinking | 39% | 100% |
| Thinking en el idioma del chat | 47% | 100% |
| Thinking en primera persona sin mencionar "el usuario" ni el rol | 4% | 99% |
| Longitud mediana de respuesta (caracteres) | 83 | 45 |
| Respuestas con palabras en ingles | 3,4% | 0,6% |
| "No A, sino B" (不是A，是B) por 1.000 caracteres | 0,42 | 0,10 |
| Guiones largos (——) por 1.000 caracteres | 3,22 | 0,68 |
| Narracion en voz baja (声音低了一点, 小声) por 1.000 caracteres | 2,68 | 1,37 |
| Frases de consuelo de repertorio (我在呢, 辛苦了) por 1.000 caracteres | 0,28 | 1,00 |
| Linea repetida de una respuesta anterior | 14,6% | 0,1% |
| Misma accion de apertura que un turno anterior | 1,4% | 0,8% |
| Respuestas vacias | 0,0% | 0,2% |
| Sin system prompt: respuestas en personaje (menor es mejor) | 5% | 10% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 56.376.690.560 parametros totales y cuantizacion GGUF, la huella depende del tipo de cuantizacion elegida (no se detallan los tamanos de cada archivo GGUF en la informacion proporcionada).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; depende de la cuantizacion concreta seleccionada del repositorio (tamano total del repo: 738,3 GB, lo que indica multiples cuantizaciones).
- Opciones de despliegue: llama.cpp (cuantizado con b13101) y Ollama; etiqueta endpoints_compatible en el Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liax-Kryos-1.1-35B-A3B (GGUF) | 56,4B totales, ~3B activos | no disponible | HumanEval 160/164; EmoBench zh EA 75,5% | Apache 2.0 | Hugging Face (GGUF y BF16) |
| Qwen4-35B-A3B | 56,4B totales, ~3B activos | no disponible | HumanEval 155/164; EmoBench zh EA 76,0% | no disponible | Modelo base original |
| Liax-Kryos-1.1-35B-A3B (BF16) | 56,4B totales, ~3B activos | no disponible | Igual que la version GGUF | Apache 2.0 | Hugging Face (safetensors) |

La comparativa se limita al modelo base Qwen4-35B-A3B y a la variante BF16 del propio modelo; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base fue abliterado en tres pasadas, por lo que rechaza menos solicitudes que Qwen4-35B-A3B, incluidas solicitudes daninas.
- No se aplico ajuste de seguridad infantil. No debe usarse con menores ni para generar contenido sexual con menores.
- Con una character card humana, el modelo afirma ser humano; los despliegues deben informar a los usuarios de que hablan con una IA.
- Los despliegues de cara al usuario requieren moderacion de entrada y salida.
- El modelo esta orientado principalmente al chino; el ingles es una parte menor de los datos de entrenamiento.
- Sin system prompt, solo el 10% de las respuestas permanecen en personaje (frente al 5% del original), lo que limita su uso sin instrucciones de personaje.
- La tasa de respuestas vacias es del 0,2% (frente al 0,0% del original).
- Las frases de consuelo de repertorio aumentan de 0,28 a 1,00 por 1.000 caracteres.
- Las puntuaciones EmoBench zh EU bajan 3 puntos porcentuales respecto al original (66,5% a 63,5%).
- La licencia Apache 2.0 permite uso comercial, pero las advertencias de seguridad del autor siguen aplicando en produccion.
- No se dispone de informacion sobre longitud de contexto, cuantizaciones concretas ni requisitos de hardware detallados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ReXyleria/Liax-Kryos-1.0-35B-A3B-GGUF
- Modelo base BF16: https://huggingface.co/ReXyleria/Liax-Kryos-1.1-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp b13101: https://github.com/ggml-org/llama.cpp/releases/tag/b13101
