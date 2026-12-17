# ReXyleria/Liax-Kryos-1.1-35B-A3B-GGUF

## Resumen

Liax-Kryos-1.1-35B-A3B es un ajuste fino (finetune) del modelo MoE Qwen4-35B-A3B, publicado por el usuario ReXyleria en formato GGUF para llama.cpp. Está orientado a roleplay conversacional y escritura creativa, con un entrenamiento centrado mayoritariamente en chino y, en menor medida, en inglés. Su rasgo más diferencial es el "pensamiento en primera persona": el modelo genera etiquetas think desde la voz del personaje, en lugar de razonar como asistente genérico.

El modelo parte de una versión del base sometida a abliteración en tres pasadas encadenadas (dos generales y una orientada a ciberseguridad), lo que reduce drásticamente los rechazos. Sobre esa base se aplicaron varias rondas de SFT y DPO con LoRA (r=16, α=32) fusionados en BF16. Los pesos completos declarados en el Hub suman 56.376.690.560 parámetros, coherente con los 56,8B que menciona la model card.

Es relevante ahora porque demuestra un patrón de ajuste muy específico (destilación de contexto, DPO sobre pensamiento y formato, interpolación de LoRA al 30%) con métricas de evaluación propias centradas en calidad conversacional en chino, un nicho poco cubierto por los benchmarks habituales. La licencia Apache 2.0 facilita su reutilización, aunque las advertencias del autor sobre moderación son explícitas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) heredada de Qwen4-35B-A3B, con atención y atención lineal; detalles de capas no disponibles |
| Parametros totales | 56.376.690.560 (56,8B según la model card) |
| Parametros activos | No disponible (el nombre indica 35B-A3B, pero la cifra exacta de activos no se detalla) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado con llama.cpp b13101 e imatrix; niveles concretos no disponibles |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 738,3 GB con múltiples cuantizaciones) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen4-35B-A3B, un transformer de mezcla de expertos con atención lineal y pesos de atención, expertos compartidos y expertos enrutados. El ajuste se realizó mediante LoRA en BF16 con r=16 y α=32 sobre esos bloques, con 943,9M parámetros entrenables (aproximadamente el 1,7% del total), fusionando cada LoRA antes de pasar a la siguiente versión.

El proceso de entrenamiento tiene varias fases documentadas. La base es una abliteración direccional de Qwen4-35B-A3B en tres pasadas apiladas (general ×2 y ciber), usando 1.050 prompts dañinos y 1.040 inofensivos en las pasadas generales y 248 prompts de ciberseguridad en la última. Sobre esa base, la versión Epea 1.0 aplicó SFT de acompañante (5.495 filas), 13 rondas de DPO (13.341 pares) y un SFT final seleccionado por juicio ciego. Kryos 1.0 añadió destilación de contexto en 166 pasos (5.303 filas SFT), donde el profesor ve un prompt de guía largo y el estudiante solo la tarjeta de personaje y la memoria. Kryos 1.1 encadenó SFT (170 pasos, 32 filas/paso, lr 5e-5), DPO (75 pasos, 16 pares/paso, β 0,1, lr 5e-6, peso SFT 0,2, ancla NLL 0,2) y un segundo SFT (330 pasos); el LoRA publicado interpola al 30% entre el resultado del DPO y el del último SFT.

## Capacidades

- Generación de texto conversacional en rol, respondiendo como el personaje definido en la tarjeta de sistema, en primera persona y con acciones entre corchetes.
- Pensamiento en primera persona: el modelo emite etiquetas think en el 100% de los turnos evaluados, y el 99% de ese pensamiento corresponde a la voz interna del personaje.
- Reducción de patrones formulaicos de IA: menos construcciones "no es A, sino B", menos guiones largos y menos narración de voz baja, según las métricas del autor.
- Menor repetición en conversaciones largas: la tasa de líneas repetidas de respuestas anteriores baja del 14,6% al 0,1% en las 94 conversaciones largas evaluadas.
- Capacidad general preservada: HumanEval-164 con 160 aciertos frente a 155 del base, y EmoBench zh/en dentro de 3 puntos porcentuales del original.
- Soporte multilingüe limitado a chino e inglés, con predominio claro del chino en los datos de entrenamiento.
- No se documenta soporte de tool calling, function calling, visión, audio ni razonamiento multi-paso orientado a agentes.

## Casos de uso

- Roleplay conversacional de personaje: el modelo responde como el personaje de la tarjeta de sistema, en primera persona y con acciones entre corchetes, lo que encaja en aplicaciones de chat de personajes y narrativa interactiva.
- Compañía conversacional en chino: las métricas de EmoBench zh (75,5% en aplicación emocional y 63,5% en comprensión) y el entrenamiento mayoritario en chino lo hacen adecuado para asistentes de acompañamiento en ese idioma.
- Escritura creativa y diálogo narrativo: la reducción de frases formulaicas y de repeticiones en conversaciones largas favorece la generación de diálogo sostenido sin caer en muletillas.
- Sistemas de chat con memoria y tarjeta de personaje: la destilación de contexto permite que el modelo mantenga el personaje viendo solo la tarjeta y la memoria, sin un prompt de guía largo, lo que simplifica la integración en backends de chat.
- Investigación sobre abliteración y alineación: el modelo documenta tres pasadas de abliteración con métricas de rechazos duros, útil como caso de estudio reproducible sobre cómo afecta la abliteración a la tasa de rechazo.
- Evaluación de calidad conversacional en chino: las métricas propias del autor (longitud mediana, repeticiones, palabras en inglés, pensamiento en primera persona) sirven como referencia para diseñar evaluaciones de chatbots de personaje.
- Despliegue local con llama.cpp: al publicarse en GGUF con imatrix, puede ejecutarse en entornos con llama.cpp, Ollama o servidores compatibles, aunque el tamaño del repo (738,3 GB) implica múltiples cuantizaciones y requiere seleccionar la adecuada.

## Benchmarks y rendimiento

| Benchmark | Qwen4-35B-A3B | Kryos 1.1 |
|---|---|---|
| HumanEval-164, pass@1 | 155 | 160 |
| EmoBench zh, aplicación emocional (EA) | 76,0% | 75,5% |
| EmoBench zh, comprensión emocional (EU) | 66,5% | 63,5% |
| EmoBench en, EA | 74,0% | 75,5% |
| EmoBench en, EU | 66,0% | 65,5% |

Métricas de chat (94 conversaciones largas en chino, 1.602 turnos, con tarjeta de personaje; Kryos 1.1 con repetition penalty 1,05):

| Métrica | Qwen4-35B-A3B | Kryos 1.1 |
|---|---|---|
| Turnos con pensamiento | 39% | 100% |
| Pensamiento en el idioma del chat (turnos con pensamiento) | 47% | 100% |
| Pensamiento en primera persona sin mencionar "el usuario" ni el rol | 4% | 99% |
| Longitud mediana de respuesta (caracteres) | 83 | 45 |
| Respuestas con palabras en inglés | 3,4% | 0,6% |
| "No es A, sino B" (不是A，是B) por 1.000 caracteres | 0,42 | 0,10 |
| Guiones largos (——) por 1.000 caracteres | 3,22 | 0,68 |
| Narración de voz baja (声音低了一点, 小声) por 1.000 caracteres | 2,68 | 1,37 |
| Frases de consuelo de repertorio (我在呢, 辛苦了) por 1.000 caracteres | 0,28 | 1,00 |
| Línea repetida de una respuesta anterior | 14,6% | 0,1% |
| Misma acción de apertura que un turno anterior | 1,4% | 0,8% |
| Respuestas vacías | 0,0% | 0,2% |
| Sin system prompt: respuestas en personaje (menor es mejor) | 5% | 10% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 56,8B parámetros totales y arquitectura MoE, la VRAM depende de la cuantización elegida del repo GGUF (738,3 GB en total, lo que indica múltiples niveles).
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no confirmado; depende de la cuantización seleccionada y de los parámetros activos reales, que no se detallan.
- Opciones de despliegue: llama.cpp (cuantizado con b13101), GGUF compatible con endpoints; Ollama, vLLM o TGI no se mencionan en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Liax-Kryos-1.1-35B-A3B | 56,8B totales (MoE) | No disponible | Apache 2.0 | GGUF en Hugging Face | Finetune de roleplay abliterado, centrado en chino |
| Qwen4-35B-A3B (base) | 35B-A3B (MoE) | No disponible | No disponible | Modelo base referenciado | Sin abliterar; 39% de turnos con pensamiento frente al 100% de Kryos |
| Liax-Kryos-1.0-35B-A3B | No disponible | No disponible | No disponible | No publicado | Versión anterior del mismo linaje, con destilación de contexto |

## Limitaciones y advertencias

- El modelo base fue abliterado, por lo que rechaza menos peticiones que Qwen4-35B-A3B, incluidas peticiones dañinas. No se aplicó ajuste de seguridad infantil; no debe usarse con menores ni para generar contenido sexual con menores.
- Con una tarjeta de personaje humana, el modelo afirma ser humano; los despliegues deben informar a los usuarios de que hablan con una IA.
- Los despliegues de cara al usuario requieren moderación de entrada y salida.
- El entrenamiento es mayoritariamente en chino; el inglés es una parte menor de los datos, y el soporte multilingüe se limita a zh y en.
- Sin system prompt, solo el 10% de las respuestas se mantienen en personaje (frente al 5% del base), por lo que el uso requiere tarjeta de personaje.
- Las respuestas son más cortas que en el base (mediana de 45 frente a 83 caracteres), lo que puede no encajar en casos que requieran respuestas extensas.
- Las frases de consuelo de repertorio aumentan de 0,28 a 1,00 por 1.000 caracteres, un patrón formulaico residual.
- La tasa de respuestas vacías sube ligeramente (0,2% frente a 0,0%).
- Los benchmarks publicados son propios del autor y se centran en calidad conversacional; no hay resultados de benchmarks estándar como MMLU o GSM8K en la información disponible.
- La longitud de contexto y los parámetros activos exactos no están disponibles, lo que dificulta planificar despliegues.
- El repositorio ocupa 738,3 GB, por lo que conviene seleccionar una cuantización concreta antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/ReXyleria/Liax-Kryos-1.1-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp b13101: https://github.com/ggml-org/llama.cpp/releases/tag/b13101
