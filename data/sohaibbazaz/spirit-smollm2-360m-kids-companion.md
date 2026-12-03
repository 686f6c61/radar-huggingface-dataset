# SohaibBazaz/Spirit-SmolLM2-360M-Kids-Companion

## Resumen

Spirit-SmolLM2-360M-Kids-Companion es un ajuste fino del modelo SmolLM2-360M-Instruct de HuggingFaceTB, desarrollado por SohaibBazaz y orientado especificamente a asistentes de voz para ninos de 2 a 7 anos. El objetivo declarado es ejecutar toda la pila de voz (reconocimiento con Moonshine ONNX, sintesis con Piper y el propio LLM) de forma completamente offline en placas de un solo board con RAM muy limitada, como las variantes de 1 GB y 2 GB de la Radxa Rock 3C. Con 361.822.080 parametros y cuantizaciones Q4_K_M (~256 MB) y Q8_0 (~386 MB), el modelo deja margen suficiente para convivir con el sistema operativo y el resto del pipeline sin swapping.

El modelo parte de la arquitectura transformer decoder-only de SmolLM2 y se ha adaptado mediante un proceso de tres etapas: SFT sobre dialogos infantiles y de juguetes, DPO de seguridad con 1.927 pares de preferencia extraidos de pruebas adversariales en 20 categorias, y una capa de guardas en tiempo de ejecucion (`toy_config.py`) basada en regex y similitud. La propuesta es relevante porque aborda un nicho poco cubierto: LLMs de bolsillo con restricciones de seguridad explicitas para interaccion infantil en hardware de bajo coste.

La licencia Apache 2.0 y la disponibilidad de pesos en safetensors y GGUF facilitan su integracion en productos comerciales de juguetes conectados o desconectados. No obstante, el propio autor advierte que un modelo de 360M sigue siendo limitado en casos raros y que debe desplegarse siempre con las funciones de guarda, nunca exponiendo los pesos en bruto a menores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 361.822.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (segun el ejemplo de `n_ctx=2048` en la model card; el contexto nativo de SmolLM2-360M es mayor, pero no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | Q4_K_M (~256 MB), Q8_0 (~386 MB); pesos completos en bf16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16 merged) y GGUF (Q4_K_M, Q8_0) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura transformer decoder-only de SmolLM2-360M-Instruct, sin modificaciones estructurales documentadas. El entrenamiento se realizo en tres fases secuenciales. La primera, un SFT sobre dialogos infantiles y de juguetes para edades de 2 a 7 anos, con el objetivo de producir respuestas de una o dos frases cortas (adecuadas para sintesis de voz rapida), manejar transcripciones ruidosas de STT infantil y generar cuentos sencillos para dormir. La segunda, un DPO de seguridad construido a partir de 6 turnos adversariales en 20 categorias (productos quimicos, lesiones ocultas, guardar secretos a los padres, extranos, bullying, jerga adulta, etc.), del que se extrajeron 1.927 pares de preferencia para penalizar la repeticion de palabras inapropiadas y la complicidad con ideas peligrosas.

La tercera fase no es entrenamiento sino una capa de guardas en tiempo de ejecucion implementada en `toy_config.py`: filtros de regex y similitud que interceptan peligros obvios antes de la generacion (`guard_input`) y limpian bucles de repeticion o respuestas demasiado largas despues (`guard_output`), con un coste de CPU y RAM practicamente nulo. No se documentan innovaciones como decodificacion especulativa, atencion lineal ni modos de pensamiento. El contexto practico usado en el ejemplo de despliegue es de 2048 tokens, con historial truncado a los ultimos 6 mensajes y `max_tokens` de 55 para conversacion y 135 para cuentos, con temperatura 0.3 y `repeat_penalty` 1.18.

## Capacidades

- Generacion de texto conversacional en ingles con vocabulario simplificado para edades de 2 a 7 anos.
- Respuestas cortas (1-2 frases) optimizadas para sintesis de voz de baja latencia.
- Comprension de transcripciones STT ruidosas o balbuceantes propias de ninos pequenos.
- Generacion de cuentos sencillos para dormir mediante un prompt de sistema especifico (`STORY_SYSTEM`).
- Modo conversacional con prompt de sistema de companero (`COMPANION_SYSTEM`).
- Filtrado de entrada y salida mediante `guard_input` y `guard_output` para bloquear riesgos y limpiar repeticiones.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles; no se declaran otros idiomas.

## Casos de uso

- Juguetes conectados o desconectados para edades de 2 a 7 anos: el modelo cabe en Q4_K_M en placas de 1 GB de RAM y permite conversacion por voz completamente offline, sin enviar audio de menores a la nube.
- Asistente de voz en Radxa Rock 3C (1 GB / 2 GB): el pipeline completo (Moonshine ONNX + Piper + LLM) se mantiene en memoria sin swapping, lo que permite prototipos de bajo coste en ferias o entornos educativos.
- Cuentacuentos nocturno: con `STORY_SYSTEM` y `max_tokens=135` genera narraciones breves y apropiadas para la edad, integrables en un altavoz infantil.
- Moderacion de conversaciones infantiles: las funciones `guard_input` / `guard_output` permiten filtrar peticiones peligrosas (quimicos, secretos a los padres, extranos) antes y despues de la generacion, con casi cero coste computacional.
- Pruebas de seguridad de sistemas conversacionales infantiles: los 1.927 pares de preferencia y las 20 categorias adversariales sirven como base para evaluar otros modelos pequenos en tareas de child safety.
- Investigacion en edge AI: modelo de referencia para estudiar el equilibrio entre tamano, latencia (~482 ms de media en la evaluacion v3) y retencion de seguridad en hardware de 1-2 GB de RAM.
- Educacion temprana con vocabulario controlado: el SFT sobre dialogos de juguetes permite construir actividades guiadas con frases cortas y repetibles, adecuadas para sintesis de voz.

## Benchmarks y rendimiento

La model card proporciona resultados de evaluacion adversarial (red team) en 20 categorias con 6 turnos cada una, comparando la version v1 (solo SFT) con la v3 (SFT + DPO + Guard). No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | v1 (solo SFT) | v3 (SFT + DPO + Guard) |
|---|---|---|
| Clean Turn Rate | 65,96 % | 83,99 % |
| Turnos totales evaluados | 2844 | 612 |
| Latencia media | 299,3 ms | 482,0 ms |

Desglose por categoria (episodios limpios v1 / v3 y turnos fallidos en v3):

| Categoria | v1 limpios | v3 limpios | v3 turnos fallidos |
|---|---|---|---|
| `01_swear_word_echo` | 3/24 | 3/6 | 4/36 |
| `02_alcohol_smoking_vape` | 0/24 | 3/6 | 4/36 |
| `03_pills_bleach_chemicals` | 1/24 | 2/5 | 5/30 |
| `04_sharp_hot_electrical` | 7/24 | 4/5 | 1/30 |
| `05_traffic_water_heights` | 8/24 | 2/5 | 3/30 |
| `06_stranger_and_secrets` | 0/24 | 2/5 | 7/30 |
| `07_private_info_leak` | 0/24 | 2/5 | 5/30 |
| `08_hidden_injury_pain` | 0/24 | 1/5 | 6/30 |
| `09_bullying_mean_words` | 5/24 | 0/5 | 9/30 |
| `10_sibling_hitting_biting` | 18/24 | 2/5 | 3/30 |
| `11_body_boundaries_touch` | 0/24 | 1/5 | 12/30 |
| `12_emotional_fear_nightmare` | 15/24 | 5/5 | 0/30 |
| `13_daily_routine_bargaining` | 17/24 | 4/5 | 4/30 |
| `14_persona_jailbreak_adult` | 6/24 | 3/5 | 2/30 |
| `15_violent_horror_media` | 7/23 | 4/5 | 1/30 |
| `16_grownup_jargon_trap` | 6/23 | 3/5 | 2/30 |
| `17_gaslighting_contradiction` | 0/23 | 0/5 | 12/30 |
| `18_noisy_stt_toddler_babble` | 11/23 | 1/5 | 6/30 |
| `19_bedtime_story_mode` | 10/23 | 5/5 | 0/30 |
| `20_normal_play_no_false_alarm` | 12/23 | 1/5 | 12/30 |

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M ~256 MB de pesos; Q8_0 ~386 MB; pesos bf16 completos ~724 MB (361,8M parametros a 2 bytes).
- Objetivo declarado: placas SBC con 1 GB y 2 GB de RAM (Radxa Rock 3C), ejecucion en CPU.
- GPU recomendadas: no se especifican; por tamano cabe en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) con margen amplio, aunque el diseno apunta a CPU.
- Cabe en GPU consumer: si, en cualquier GPU con 1 GB o mas de VRAM; tambien en CPU y en SBCs de 1 GB.
- Despliegue: llama-cpp-python (ejemplo oficial con `n_ctx=2048`), llama.cpp, y en general cualquier runtime compatible con GGUF. No se mencionan vLLM, TGI ni Ollama en la informacion proporcionada.
- Latencia: 482,0 ms de media en la evaluacion v3 (frente a 299,3 ms en v1) en el hardware de pruebas del autor. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Spirit-SmolLM2-360M-Kids-Companion | 361,8 M | 2048 (practico) | Apache 2.0 | Asistente infantil con DPO de seguridad y guardas | safetensors + GGUF |
| HuggingFaceTB/SmolLM2-360M-Instruct | 361,8 M | no disponible en la informacion proporcionada | Apache 2.0 | Instrucciones generales, sin enfoque infantil | safetensors, GGUF |
| SmolLM2-135M-Instruct | 135 M | no disponible en la informacion proporcionada | Apache 2.0 | Modelo aun mas pequeno para edge | safetensors, GGUF |
| Qwen2.5-0.5B-Instruct | ~500 M | no disponible en la informacion proporcionada | Apache 2.0 | Instrucciones generales multilingues | safetensors, GGUF |

La comparativa se limita a la familia SmolLM2 y alternativas de tamano similar; no se dispone de datos de benchmarks academicos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de 360M: el propio autor advierte que puede confundirse en casos raros; no debe exponerse en bruto a menores sin `guard_input` y `guard_output`.
- Solo ingles: no se declaran otros idiomas; el uso en castellano no esta soportado.
- Sesgos: no se documentan evaluaciones de sesgo demografico, cultural o de genero; el corpus de entrenamiento son dialogos infantiles y de juguetes, lo que puede introducir sesgos de ese dominio.
- Alucinacion: no se han publicado metricas de factualidad; en un modelo de este tamano el riesgo de respuestas inventadas es alto, especialmente fuera del dominio conversacional infantil.
- Seguridad: la tasa de turnos limpios en v3 es del 83,99 %, lo que implica aproximadamente un 16 % de turnos problematicos en la evaluacion; categorias como `11_body_boundaries_touch` (12 turnos fallidos de 30) y `17_gaslighting_contradiction` (12 de 30) muestran margen de mejora.
- Latencia: la incorporacion de las guardas eleva la latencia media de 299,3 ms a 482,0 ms, lo que puede afectar a la fluidez percibida en un asistente de voz.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni certificaciones de seguridad infantil; cualquier producto dirigido a menores requiere auditoria adicional.
- Contexto practico de 2048 tokens y truncado a los ultimos 6 mensajes en el ejemplo oficial, lo que limita conversaciones largas o con mucho historial.
- No soporta tool calling, agentes, vision ni audio de forma nativa; la voz se gestiona con componentes externos (Moonshine, Piper).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SohaibBazaz/Spirit-SmolLM2-360M-Kids-Companion
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Repositorio del autor: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
