# ReXyleria/Liax-Epea-1.0-35B-A3B-GGUF

## Resumen

Liax-Epea-1.0-35B-A3B-GGUF es la distribucion cuantizada en formato GGUF del modelo de rol conversacional Liax-Kryos-1.1-35B-A3B, publicado por el usuario ReXyleria. Se trata de un modelo derivado de Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) de 56.376.690.560 parametros totales y 35B activos, sobre el que se han aplicado tres pasadas de abliteracion (ablacion direccional para reducir rechazos), seguido de rondas de SFT y DPO orientadas a dialogo de compania y roleplay en chino, con el ingles como idioma secundario.

El modelo esta disenado para mantener un personaje definido en el system prompt, con un modo de razonamiento en primera persona (etiquetas think) que simula la voz interna del personaje, y con un esfuerzo explicito por reducir patrones de escritura tipicos de IA (frases formulaicas, repeticiones en conversaciones largas, muletillas). El repositorio GGUF ocupa 738,3 GB e incluye cuantizaciones generadas con llama.cpp b13101 usando imatrix.

Su relevancia practica radica en que ofrece un modelo de 35B activos con licencia Apache 2.0, ejecutable en llama.cpp, orientado a despliegues de chat de personaje en chino, con mejoras medibles frente al Qwen4-35B-A3B original en repeticion, longitud de respuesta y coherencia de personaje, aunque con caveats importantes de seguridad derivados de la abliteracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 |
| Parametros activos | 35B (indicado en el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (generado con llama.cpp b13101); variantes concretas no disponibles |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 738,3 GB); BF16 safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura MoE con 56,8B parametros totales y 35B activos. El modelo base Liax-Kryos-1.1-35B-A3B se construyo encadenando varias fases: primero una abliteracion en tres pasadas apiladas (dos generales y una de ciberseguridad) sobre 1.050 prompts daninos y 1.040 inofensivos en las pasadas generales, y 248 prompts de ciberseguridad en la tercera; despues, una ronda de SFT de compania, 13 rondas de DPO y un SFT final seleccionado mediante juicio ciego sobre 50 chats largos (5.495 filas SFT y 13.341 pares de preferencia); a continuacion, destilacion de contexto en 166 pasos (5.303 filas SFT), donde el profesor ve un prompt de guia largo y el estudiante solo la tarjeta de personaje y la memoria; y finalmente, para Kryos 1.1, SFT de 170 pasos, DPO de 75 pasos y un segundo SFT de 330 pasos, con un LoRA interpolado al 30% entre el resultado de DPO y el ultimo SFT.

Todas las versiones posteriores al base se entrenaron como LoRA en BF16 (r=16, alfa=32 sobre pesos de atencion, atencion lineal, expertos compartidos y expertos enrutados) con 943,9 millones de parametros entrenables, aproximadamente el 1,7% del total, fusionados antes de pasar a la siguiente version. La cuantizacion GGUF se realizo con llama.cpp b13101 aplicando imatrix. La model card menciona atencion lineal y expertos enrutados, pero no detalla la configuracion completa de capas, cabezas ni ventana de contexto.

## Capacidades

- Generacion de texto conversacional en chino e ingles, con respuestas en personaje segun la tarjeta de personaje del system prompt.
- Modo de razonamiento con etiquetas think en primera persona: segun la model card, el 100% de los turnos evaluados incluyen razonamiento y el 99% de ese razonamiento adopta la voz interna del personaje, frente al 39% y el 4% del Qwen4-35B-A3B original.
- Reduccion de patrones de IA: la model card reporta descensos por cada 1.000 caracteres en construcciones "no A, sino B" (de 0,42 a 0,10), guiones largos (de 3,22 a 0,68) y narracion de voz baja (de 2,68 a 1,37).
- Menor repeticion en conversaciones largas: la tasa de respuestas que repiten una linea de un turno anterior baja del 14,6% al 0,1%.
- Respuestas mas estables: longitud mediana de 45 caracteres frente a 83 del original, y respuestas en chino con palabras en ingles reducidas del 3,4% al 0,6%.
- Capacidad general preservada: HumanEval-164 pass@1 con 160 aciertos frente a 155 del original; EmoBench zh y en dentro de 3 puntos porcentuales del original.
- Soporte de roleplay y escritura creativa, con acciones entre corchetes y formato de mensajes cortos opcional.
- No se menciona soporte de tool calling, function calling, vision, audio ni capacidades de agentes multi-paso en la informacion disponible.

## Casos de uso

- Chat de personaje en chino para aplicaciones de compania: el modelo responde en personaje a partir de una tarjeta de personaje y mantiene coherencia en conversaciones largas, con una tasa de repeticion del 0,1% frente al 14,6% del original, lo que lo hace adecuado para sesiones prolongadas de chat.
- Roleplay interactivo con narrativa en primera persona: el razonamiento en primera persona (99% de los turnos) permite que las respuestas reflejen la voz interna del personaje, util en juegos de texto y experiencias narrativas donde la inmersion es prioritaria.
- Generacion de dialogos de ficcion y escritura creativa: la reduccion de frases formulaicas y muletillas facilita la produccion de texto mas natural en chino, con menos patrones reconocibles de IA.
- Evaluacion de modelos abliterados en investigacion: sirve como caso de estudio de hasta que punto la abliteracion en tres pasadas y el ajuste posterior preservan capacidades generales (HumanEval 160/164, EmoBench dentro de 3 puntos) mientras reducen rechazos.
- Despliegue local en llama.cpp: al estar en formato GGUF con imatrix, puede ejecutarse con llama.cpp y servir como backend de chat de personaje en entornos con GPU de consumo, segun la cuantizacion elegida.
- Prototipado de sistemas de chat multi-turno con tarjeta de personaje y memoria: el entrenamiento de destilacion de contexto (el estudiante solo ve la tarjeta y la memoria) esta orientado a este patron de despliegue, donde no se envia un prompt de guia largo en cada turno.
- Analisis de emociones en conversacion: los resultados de EmoBench (EA 75,5% en zh y en; EU 63,5% en zh y 65,5% en en) indican capacidad de aplicacion y comprension emocional comparable al modelo base, util en sistemas de acompanamiento conversacional.

## Benchmarks y rendimiento

| Benchmark | Qwen4-35B-A3B | Kryos 1.1 |
|---|---|---|
| HumanEval-164, pass@1 | 155 | 160 |
| EmoBench zh, aplicacion emocional (EA) | 76,0% | 75,5% |
| EmoBench zh, comprension emocional (EU) | 66,5% | 63,5% |
| EmoBench en, EA | 74,0% | 75,5% |
| EmoBench en, EU | 66,0% | 65,5% |

Evaluacion de chat (94 chats largos en chino, 1.602 turnos, mitad con instrucciones de formato de mensaje corto; Kryos 1.1 con repetition penalty 1,05):

| Metrica | Qwen4-35B-A3B | Kryos 1.1 |
|---|---|---|
| Turnos con razonamiento | 39% | 100% |
| Razonamiento en el idioma del chat | 47% | 100% |
| Razonamiento en primera persona sin mencionar "el usuario" ni el rol | 4% | 99% |
| Longitud mediana de respuesta (caracteres) | 83 | 45 |
| Respuestas con palabras en ingles | 3,4% | 0,6% |
| "No A, sino B" por 1.000 caracteres | 0,42 | 0,10 |
| Guiones largos por 1.000 caracteres | 3,22 | 0,68 |
| Narracion de voz baja por 1.000 caracteres | 2,68 | 1,37 |
| Frases de consuelo de repertorio por 1.000 caracteres | 0,28 | 1,00 |
| Linea repetida de una respuesta anterior | 14,6% | 0,1% |
| Misma accion de apertura que un turno anterior | 1,4% | 0,8% |
| Respuestas vacias | 0,0% | 0,2% |
| Sin system prompt: respuestas en personaje (menor es mejor) | 5% | 10% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 56,4B parametros totales, las cuantizaciones de 4 bits rondarian aproximadamente 30-35 GB de pesos, y las de 8 bits en torno a 60 GB, pero la model card no publica cifras concretas.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, un modelo de este tipo requiere GPUs de datacenter (A100 80 GB, H100) para cuantizaciones altas o configuraciones multi-GPU.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB en cuantizaciones de 4 bits o superiores por el tamano de pesos; solo seria viable con cuantizaciones muy agresivas y offload parcial a CPU, sin datos publicados al respecto.
- Opciones de despliegue: llama.cpp (formato GGUF, cuantizado con llama.cpp b13101 e imatrix); el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia, aunque no se detallan integraciones concretas como vLLM, TGI u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liax-Epea-1.0-35B-A3B-GGUF (este) | 56,4B totales / 35B activos | no disponible | HumanEval 160/164; EmoBench zh EA 75,5% | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B | 35B activos | no disponible | HumanEval 155/164; EmoBench zh EA 76,0% | no disponible | API oficial |
| Liax-Kryos-1.1-35B-A3B (BF16) | 56,4B totales / 35B activos | no disponible | Mismos benchmarks que este GGUF | Apache 2.0 | Safetensors en HF |

La comparativa se limita a Qwen4-35B-A3B (modelo base original) y Liax-Kryos-1.1-35B-A3B (modelo del que este GGUF es cuantizacion); no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base fue abliterado en tres pasadas, por lo que rechaza menos peticiones que Qwen4-35B-A3B, incluidas peticiones daninas. No se aplico ajuste de seguridad infantil; no debe usarse con menores ni para generar contenido sexual con menores.
- Con una tarjeta de personaje humana, el modelo afirma ser humano; los despliegues deben informar a los usuarios de que hablan con una IA.
- Los despliegues orientados a usuarios necesitan moderacion de entrada y salida.
- Sesgos conocidos: no disponibles de forma explicita en la model card; el entrenamiento esta mayoritariamente en chino, con el ingles como parte menor.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo esta orientado a chat de personaje, no a tareas de verificacion factual.
- Limitaciones de idioma: soporte principal chino e ingles; no se mencionan otros idiomas.
- Sin system prompt, las respuestas en personaje caen del 5% al 10% de acierto (peor que el original), por lo que la tarjeta de personaje es necesaria en produccion.
- Para tarjetas de personaje muy cortas, la model card remite a la seccion de limitaciones del modelo base, no incluida en la informacion disponible.
- Las frases de consuelo de repertorio aumentan de 0,28 a 1,00 por 1.000 caracteres, y las respuestas vacias pasan de 0,0% a 0,2%.
- La licencia Apache 2.0 permite uso comercial, pero las advertencias de seguridad anteriores siguen aplicando.
- No se dispone de datos de longitud de contexto, latencia ni requisitos de VRAM concretos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ReXyleria/Liax-Epea-1.0-35B-A3B-GGUF
- Modelo base BF16: https://huggingface.co/ReXyleria/Liax-Kryos-1.1-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp b13101: https://github.com/ggml-org/llama.cpp/releases/tag/b13101
