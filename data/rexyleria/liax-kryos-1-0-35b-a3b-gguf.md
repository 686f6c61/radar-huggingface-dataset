# ReXyleria/Liax-Kryos-1.0-35B-A3B-GGUF

## Resumen

Liax-Kryos-1.0-35B-A3B-GGUF es la distribucion en formato GGUF de Liax-Kryos-1.0-35B-A3B, un ajuste fino del modelo MoE Qwen/Qwen4-35B-A3B orientado a roleplay, companion y escritura creativa, con enfasis en chino y un peso menor de ingles. Lo publica ReXyleria (etiqueta `quantized_by: ReXyleria`) y esta pensado para ejecutarse con llama.cpp, con cuantizaciones generadas mediante imatrix.

El modelo deriva de una version base sometida a abliteracion en tres pasadas apiladas (dos generales y una especifica de ciberseguridad), lo que reduce de forma marcada los rechazos. Sobre esa base se aplicaron rondas de SFT de companion, 13 rondas de DPO y una destilacion de contexto en la que el estudiante solo ve la tarjeta de personaje y la memoria, no la guia larga del profesor. El resultado es un modelo que responde en primera persona, mantiene el personaje y reduce patrones formulaicos de IA.

El repo contiene pesos GGUF de un modelo MoE de 56.376.690.560 parametros (etiquetado comercialmente como 35B-A3B), con 10.518 descargas y 2 likes en el momento de la consulta. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiquetas `qwen4`, `qwen4_moe`; pesos de atencion, linear-attention, shared-expert y routed-expert) |
| Parametros totales | 56.376.690.560 (56,8B segun la model card) |
| Parametros activos | 35B-A3B segun la nomenclatura del modelo; el desglose exacto de activos no esta detallado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (variantes concretas no listadas en la informacion disponible) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 738,3 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos que incluye pesos de atencion, linear-attention, shared-expert y routed-expert. Cada version posterior a la base se entreno como LoRA en BF16 con r=16, alpha=32 aplicado sobre esos cuatro tipos de pesos, con 943,9M parametros entrenables (aproximadamente el 1,7% de los 56,8B totales), y cada LoRA se fusiono antes de pasar a la siguiente version.

El entrenamiento se estructuro en cuatro etapas. La base es una abliteracion direccional de Qwen4-35B-A3B en tres pasadas apiladas (general x2 y ciber), con 1.050 prompts daninos y 1.040 inofensivos en las pasadas generales y 248 prompts de ciberseguridad en la pasada especifica; cada pasada extrae una nueva direccion de rechazo del modelo ya editado. Epea 1.0 aplico SFT de companion (5.495 filas), 13 rondas de DPO (13.341 pares) y un SFT final seleccionado por juicio ciego sobre 50 conversaciones largas. Kryos 1.0 realizo destilacion de contexto en 166 pasos (5.303 filas SFT), donde el profesor veia un prompt de guia largo y el estudiante solo la tarjeta de personaje y la memoria. Kryos 1.1 encadeno SFT (170 pasos, 32 filas/paso, lr 5e-5), DPO (75 pasos, 16 pares/paso, beta 0,1, lr 5e-6, peso SFT 0,2, peso NLL anchor 0,2) y un segundo SFT (330 pasos), con la LoRA final interpolada al 30% entre el resultado del DPO y el del ultimo SFT. La cuantizacion se hizo con llama.cpp b13101.

## Capacidades

- Generacion de texto conversacional orientada a roleplay y companion, respondiendo como el personaje definido en la tarjeta de sistema, en primera persona y con acciones entre corchetes.
- Razonamiento con modo thinking activado por defecto en el 100% de los turnos evaluados; el 99% del thinking se emite en primera persona del personaje.
- Reduccion de patrones formulaicos: "no A, sino B" baja de 0,42 a 0,10 por 1.000 caracteres, guiones largos de 3,22 a 0,68 y narracion de voz baja de 2,68 a 1,37.
- Escritura creativa y narrativa larga, con anclas especificas de escritura larga en el DPO.
- Capacidades multilingues limitadas a chino (idioma principal) e ingles (parte menor de los datos).
- Generacion de codigo: HumanEval-164 pass@1 de 160 frente a 155 del modelo base.
- Razonamiento emocional evaluado con EmoBench en chino e ingles (EA y EU).
- Soporte de etiquetas think para separar el razonamiento de la respuesta visible.
- Compatibilidad con endpoints (`endpoints_compatible`) y con llama.cpp.
- No se documenta soporte de tool calling, function calling, vision, audio ni uso como agente multi-paso.

## Casos de uso

- Roleplay conversacional de larga duracion: el modelo mantiene el personaje durante conversaciones extensas con tarjeta de sistema y memoria; en la evaluacion de 94 chats largos (1.602 turnos) las respuestas que repetian una linea anterior bajaron del 14,6% al 0,1%, lo que lo hace adecuado para sesiones de companion de muchas horas.
- Companion en chino para aplicaciones de bienestar emocional: los resultados de EmoBench zh (EA 75,5%, EU 63,5%) estan a menos de 3 puntos del base, y el modelo responde con frases mas cortas (mediana de 45 caracteres frente a 83), lo que encaja en interfaces de mensajeria.
- Generacion de ficcion y escritura creativa asistida: el entrenamiento incluye anclas de escritura larga y el modelo reduce muletillas y repeticiones, util para redactar dialogos y escenas con voz de personaje consistente.
- Personajes virtuales en videojuegos o experiencias interactivas: al responder siempre en personaje y con thinking en primera persona, puede integrarse como motor de dialogo de PNJ con tarjetas de personaje definidas por el disenador.
- Evaluacion de tecnicas de abliteracion y destilacion de contexto: el modelo documenta de forma detallada sus pasadas de abliteracion, sus rondas de DPO y la destilacion profesor-estudiante, por lo que sirve como caso de estudio reproducible para investigadores que analizan alineamiento y rechazo.
- Generacion de codigo en entornos con restricciones de hardware: al distribuirse en GGUF con imatrix, puede ejecutarse en GPUs de consumo mediante llama.cpp con HumanEval-164 pass@1 de 160, adecuado para asistencia de codigo local.
- Prototipado de asistentes conversacionales en ingles: aunque el entrenamiento es mayoritariamente chino, EmoBench en EA sube del 74,0% al 75,5% y la proporcion de respuestas en chino con palabras en ingles baja del 3,4% al 0,6%.

## Benchmarks y rendimiento

Evaluacion con thinking activado, temperatura 0,8; Kryos 1.1 con top_p 0,95 y top_k 20; Qwen4-35B-A3B mediante su API oficial con el muestreo por defecto de la API.

| Benchmark | Qwen4-35B-A3B | Kryos 1.1 |
|---|---|---|
| HumanEval-164, pass@1 | 155 | 160 |
| EmoBench zh, aplicacion emocional (EA) | 76,0% | 75,5% |
| EmoBench zh, comprension emocional (EU) | 66,5% | 63,5% |
| EmoBench en, EA | 74,0% | 75,5% |
| EmoBench en, EU | 66,0% | 65,5% |

Metricas de conversacion en 94 chats largos en chino (1.602 turnos) con tarjeta de personaje, la mitad con instrucciones de formato de mensaje corto; Kryos 1.1 con repetition penalty 1,05, todo contado por reglas:

| Metrica | Qwen4-35B-A3B | Kryos 1.1 |
|---|---|---|
| Turnos con thinking | 39% | 100% |
| Thinking en el idioma del chat (turnos con thinking) | 47% | 100% |
| Thinking en primera persona sin mencionar "el usuario" ni el rol | 4% | 99% |
| Longitud de respuesta, mediana en caracteres | 83 | 45 |
| Respuestas con palabras en ingles | 3,4% | 0,6% |
| "No A, sino B" por 1.000 caracteres | 0,42 | 0,10 |
| Guiones largos (——) por 1.000 caracteres | 3,22 | 0,68 |
| Narracion de voz baja (声音低了一点, 小声) por 1.000 caracteres | 2,68 | 1,37 |
| Frases de consuelo de repertorio (我在呢, 辛苦了) por 1.000 caracteres | 0,28 | 1,00 |
| Linea repetida de una respuesta anterior | 14,6% | 0,1% |
| Misma accion de apertura que un turno anterior | 1,4% | 0,8% |
| Respuestas vacias | 0,0% | 0,2% |
| Sin system prompt: respuestas en personaje (menor es mejor) | 5% | 10% |

La model card menciona ademas una tabla de abliteracion con KL frente a Qwen4 y rechazos duros sobre 197 prompts daninos, pero el contenido disponible esta truncado y no permite reproducir los valores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 56,8B parametros totales y arquitectura MoE, los requisitos dependen de la cuantizacion GGUF elegida y del numero de expertos activos por token.
- El repo ocupa 738,3 GB, lo que indica que contiene multiples variantes de cuantizacion GGUF (incluidas probablemente versiones de alta precision); no se detalla el listado de ficheros.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; el modelo esta distribuido en GGUF para llama.cpp, lo que permite descargar a RAM/VRAM segun la cuantizacion, pero no hay datos de que una cuantizacion concreta quepa en una RTX 4090 o similar.
- Opciones de despliegue: llama.cpp (cuantizacion generada con b13101), endpoints compatibles; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liax-Kryos-1.0-35B-A3B-GGUF | 56,8B totales (MoE) | no disponible | HumanEval-164: 160 (Kryos 1.1); EmoBench zh EA 75,5% | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales (MoE) | no disponible | HumanEval-164: 155; EmoBench zh EA 76,0% | Apache 2.0 | Modelo base en Hugging Face |
| Liax-Kryos-1.1-35B-A3B | 56,8B totales (MoE) | no disponible | Ver tabla de benchmarks | no disponible | No publicado segun la model card |

La comparativa se limita al modelo base y a la version 1.1 no publicada; no se dispone de datos de otros modelos de roleplay comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base fue abliterado, por lo que rechaza menos peticiones que Qwen4-35B-A3B, incluidas peticiones daninas. No se aplico ajuste de seguridad infantil.
- No debe usarse con menores ni para generar contenido sexual con menores.
- Con una tarjeta de personaje humana, el modelo afirma ser humano; los despliegues deben informar a los usuarios de que hablan con una IA.
- Los despliegues de cara al usuario necesitan moderacion de entrada y salida.
- El modelo esta entrenado principalmente en chino; el ingles es una parte menor de los datos y el rendimiento en otros idiomas no esta evaluado.
- En tarjetas de personaje muy cortas, el comportamiento de thinking en primera persona puede degradarse (la model card remite a la seccion de limitaciones, no incluida en el extracto).
- Las respuestas sin system prompt en personaje empeoran ligeramente (10% frente a 5% del base), por lo que el uso sin tarjeta de personaje es menos fiable.
- Las frases de consuelo de repertorio aumentan (1,00 frente a 0,28 por 1.000 caracteres) y las respuestas vacias suben del 0,0% al 0,2%.
- La licencia Apache 2.0 permite uso comercial, pero las advertencias de seguridad y moderacion siguen aplicando.
- La model card no detalla la longitud de contexto ni el desglose de parametros activos, datos relevantes para planificar despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/ReXyleria/Liax-Kryos-1.0-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp b13101: https://github.com/ggml-org/llama.cpp/releases/tag/b13101
