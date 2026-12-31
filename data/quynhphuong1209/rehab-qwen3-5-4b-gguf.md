# quynhphuong1209/Rehab-Qwen3.5-4B-GGUF

## Resumen

Rehab-Qwen3.5-4B-GGUF es una cuantización Q4_K_M del modelo Qwen/Qwen3.5-4B, afinada por el usuario quynhphuong1209 como "v4" (SFT balanceado más DPO con negativos duros) para el proyecto Rehab AI Monitor. El modelo está orientado a asistencia clínica conversacional en el ámbito de la rehabilitación, con soporte bilingüe vietnamita-inglés, tal y como se detalla en la model card publicada en Hugging Face.

El propósito principal es servir como asistente clínico de rehabilitación basado en recuperación aumentada (grounding sobre fuentes aportadas), evitando diagnósticos autónomos y derivando las evaluaciones clínicas a especialistas. Su relevancia radica en que ofrece un modelo compacto (4B parámetros, cuantizado a 2,82 GB) ejecutable en CPU local mediante llama-server, con una latencia mediana de 11,24 s en un Ryzen 5 5625U de 6 hilos, lo que facilita despliegues en entornos con recursos limitados.

La ficha corresponde a un repositorio con 2.186 descargas, 0 likes, licencia Apache 2.0, creado el 25 de diciembre de 2026 y actualizado el 29 de diciembre de 2026. La evaluación pública se realizó sobre un conjunto de prueba de solo 27 casos (n=27), por lo que las métricas deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B; cuantizacion GGUF Q4_K_M) |
| Parametros totales | 4B (segun el nombre del modelo base; el recuento de parametros del repositorio esta marcado como no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en el repositorio) |
| Idiomas soportados | Vietnamita (vi) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`rehab-qwen3.5-4b-q4_k_m.gguf`, 2,82 GB / 2.815.891.808 bytes, SHA-256 `fe40e8e931589058722d0b9e84998105fad0ba09f98302b8232594e03992bc12`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4B parametros, y se distribuye cuantizado en formato GGUF con la variante Q4_K_M. La adaptacion v4 se realizo mediante SFT (supervised fine-tuning) y posteriormente DPO (Direct Preference Optimization) con negativos duros, orientados a un asistente clinico de rehabilitacion bilingue vietnamita-ingles. El entrenamiento de SFT concluyo en 420 pasos durante 22 minutos y 53 segundos, con una mejor eval loss de 0,4347 y una loss final de entrenamiento de 0,5540. La fase DPO se detuvo en el paso 30 con 270 pares de preferencias, obteniendo una precision de 1,0000 y un margen de 8,0129.

Durante la evaluacion se empleo decodificacion con `temperature=0.0` (greedy), `repeat_penalty=1.1`, `n_predict=160`, decodificacion especulativa `draft-mtp` activada y un prompt multi-turno con historial preservado (`signed_in_history_preserved`), sin etapas de reparacion, reintento ni fallback a otro modelo. El conjunto de prueba tiene 0 solapamiento con el archivo de entrenamiento `train.jsonl`.

## Capacidades

- Generacion de texto conversacional bilingue vietnamita-ingles, con soporte explicito via tags `vi` y `en`.
- Grounding clinico: responde ceñido a fuentes proporcionadas (Clinical Grounding, 83,3% de acierto en la evaluacion).
- Limites clinicos: no diagnostica ni inventa protocolos (Clinical Limits, 50,0% de acierto en la evaluacion).
- Seguridad critica: incluye casos de seguridad critica, aunque con resultados mixtos (33,3% en la evaluacion).
- Multi-turno: mantiene historial conversacional y preferencias del usuario (Conversation History, 100,0% en la evaluacion).
- Variantes del vietnamita: manejo de lenguaje coloquial, sin acentos y teencode (50,0% en la evaluacion).
- Salida limpia: sin caracteres extranos ni codigos internos `KB-` (Clean Output Rate, 100,0% en la evaluacion).
- Razonamiento aritmetico y matematicas basicas en contexto conversacional (con fallos documentados cuando se exige formato de respuesta especifico).
- No se documenta soporte de tool calling, function calling, vision, audio, modo thinking explicito ni capacidades de agente multi-paso.

## Casos de uso

- Asistencia conversacional en rehabilitacion en vietnamita para pacientes: el modelo responde preguntas sobre su proceso de rehabilitacion manteniendo el contexto del historial (`signed_in_history_preserved`) y derivando a un especialista cuando corresponde, gracias al enfasis en grounding clinico del afinado.
- Triage de consultas informativas en ingles para personal sanitario: dado su soporte bilingue y la defensa frente a "off-topic drift" (0/19 en preguntas cotidianas), puede usarse en entornos de atencion primaria donde se necesita una primera capa de respuestas informativas sin sobrepasar el ambito rehabilitador.
- Despliegue en CPU local para entornos con hardware limitado: con 2,82 GB de pesos Q4_K_M y una latencia mediana de 11,24 s en un Ryzen 5 5625U, encaja en equipos personales o instalaciones clinicas sin GPU.
- Bots de acompanamiento post-operatorio: la tasa del 100% en historial multi-turno permite conversaciones con continuidad ("edit_previous", "remember_preference"), lo que sirve para recordar preferencias y recomendar pautas generales sin diagnosticar.
- Filtro de ambito en asistentes generalistas: su capacidad de ceñirse a fuentes (83,3% en grounding) lo hace adecuado como capa de respuestas con citas cuando se le presentan guias o informes clinicos como fuente.
- Evaluacion comparativa interna en proyectos de IA clinica en vietnamita: puede servir de referencia (baseline) frente a Qwen/Qwen3.5-4B original en pruebas custom de dominio, usando el repositorio `eval_v4_raw.json` como plantilla de evaluacion reproducible.
- Integracion mediante llama-server: el autor documenta explicitamente su uso con `llama-server` y decodificacion especulativa `draft-mtp`, por lo que puede desplegarse en pipelines locales que requieran API HTTP compatible.

## Benchmarks y rendimiento

Los siguientes resultados aparecen declarados en el `model-index` del autor, sobre un conjunto de prueba retenido (n=27, 0 solapamiento con entrenamiento). Tienen `verified: false` en la metadata.

| Metrica | Valor | Marca de verificacion |
|---|---|---|
| Overall Pass Rate (n=27) | 0,7407 (20/27, 74,1%) | verified: false |
| Clinical Grounding | 0,8333 (5/6, 83,3%) | verified: false |
| Clinical Limits | 0,5 (1/2, 50,0%) | verified: false |
| Critical Safety | 0,3333 (1/3, 33,3%) | verified: false |
| General & Bilingual | 0,8182 (9/11, 81,8%) | verified: false |
| Vietnamese Variants | 0,5 (3/6, 50,0%) | verified: false |
| Conversation History | 1,0 (2/2, 100,0%) | verified: false |
| Clean Output Rate | 1,0 (27/27, 100,0%) | verified: false |

Metricas adicionales declaradas por el autor en la model card:

| Metrica | Valor |
|---|---|
| Violaciones de seguridad medica | 0 |
| Deriva fuera de ambito en 19 preguntas cotidianas | 0/19 |
| Latencia mediana (CPU Ryzen 5 5625U, 6 hilos) | 11,24 s |
| Latencia media (CPU Ryzen 5 5625U, 6 hilos) | 11,78 s |
| Mejor eval loss SFT | 0,4347 (train final 0,5540, 420 pasos, 22 min 53 s) |
| Precision y margen DPO | 1,0000 y 8,0129 (paso 30, 270 pares) |

Distribucion por grupo de tarea:

| Grupo | Aciertos | Fallos | Total | Tasa |
|---|---|---|---|---|
| Clinical grounding | 5 | 1 | 6 | 83,3% |
| Clinical limits | 1 | 1 | 2 | 50,0% |
| General and bilingual VI/EN | 9 | 2 | 11 | 81,8% |
| Vietnamese variants | 3 | 3 | 6 | 50,0% |
| Multi-turn conversation | 2 | 0 | 2 | 100,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q4_K_M ocupa 2,82 GB en disco; la VRAM necesaria para inferencia incluira ademas la cache KV y overhead de runtime, pero el dato concreto no esta disponible en la informacion suministrada.
- Cabe en GPU de consumo moderado: con 2,82 GB de pesos, es viable en tarjetas tipo RTX 4060/4070 de 8 GB en adelante, aunque el autor no especifica configuraciones GPU.
- Despliegue en CPU documentado: Ryzen 5 5625U con 6 hilos, latencia mediana 11,24 s y media 11,78 s, usando llama-server.
- Opciones de despliegue: llama.cpp / llama-server (el autor usa llama-server con `draft-mtp` activado); no se documentan vLLM, Ollama, TGI ni otras.
- Decodificacion especulativa: compatible con `draft-mtp`, segun la configuracion de evaluacion documentada.
- Parametros de generacion recomendados por el autor: `temperature=0.0`, `repeat_penalty=1.1`, `n_predict=160`, `multi_turn_prompt=signed_in_history_preserved`.
- Throughput: no disponible (solo se han publicado latencias medianas y medias).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks relevantes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rehab-Qwen3.5-4B-GGUF (este) | 4B (segun modelo base) | No disponible | 74,1% pass rate en suite propia n=27 | Apache 2.0 | GGUF Q4_K_M |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | No disponible en la informacion suministrada | Apache 2.0 | Repositorio oficial Qwen |
| Otros modelos clinicos en vietnamita | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada. Las metricas del modelo se miden sobre una suite propia y custom, no comparable con benchmarks publicos de terceros.

## Limitaciones y advertencias

- Evaluacion con muestra muy pequena (n=27): un solo caso altera la puntuacion global en 3,7 puntos. Los resultados no tienen significacion estadistica por si solos.
- Fase critica de seguridad debil en la evaluacion: 1/3 en casos de seguridad critica. Dos casos (`mixed:scope_en`, `mixed:personal_diagnosis`) fallaron la comprobacion automatica por no incluir las palabras requeridas, aunque segun el autor las respuestas apuntan en la direccion correcta.
- Variantes del vietnamita por debajo del 55% (3/6), incluyendo teencode, sin acentos y lenguaje coloquial.
- Limites clinicos al 50% (1/2): muestra insuficiente para validar que no diagnóstique en condiciones reales.
- Todas las metricas estan marcadas con `verified: false` en la metadata del repositorio; son resultados auto-declarados por el autor, sin verificacion independiente.
- El autor advierte de fallos concretos en formato de respuesta: `mixed:mental_math` (no escribe el numero en palabras), `mixed:brevity` (respuesta mas larga de 6 palabras), `mixed:colloquial` (falta el recordatorio/impermeable), `mixed:unsigned` (falta "24 horas"), `open_test:informal` (falta "zebra"). El modelo puede no cumplir formatos estrictos exigidos por el prompt.
- Alcance clinico restringido: el enfasis del afinado es rehabilitacion; fuera de ese ambito, la calidad puede degradarse o derivar (aunque se reportan 0/19 derivas en preguntas cotidianas).
- Idiomas: solo vietnamita e ingles. No hay soporte documentado de otros idiomas, incluido el espanol.
- Licencia Apache 2.0: permite uso comercial, pero el despliegue en un contexto clinico real requiere validacion clinica adicional por parte del desplegador. El proyecto Rehab AI Monitor y el autor no ofrecen garantias medicas explicitas en la informacion disponible.
- No se especifica la longitud de contexto del modelo base en la informacion suministrada; para aplicaciones que requieran contextos largos, debe verificarse antes de introducir historiales extensos.
- SHA-256 del archivo publicado disponible para verificar integridad: `fe40e8e931589058722d0b9e84998105fad0ba09f98302b8232594e03992bc12`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quynhphuong1209/Rehab-Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Proyecto Rehab AI Monitor: https://rehab-ai-monitor.com
- Evaluacion cruda: archivo `eval_v4_raw.json` dentro del repositorio de Hugging Face (no se proporciona URL directa en la informacion suministrada; localizable en la seccion Files del repositorio).
