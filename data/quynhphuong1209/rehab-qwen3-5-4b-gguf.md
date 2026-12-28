# quynhphuong1209/Rehab-Qwen3.5-4B-GGUF

## Resumen

Rehab-Qwen3.5-4B-GGUF es una version cuantizada en formato Q4_K_M del modelo Qwen/Qwen3.5-4B, ajustada por quynhphuong1209 para funcionar como asistente conversacional clinico de rehabilitacion en vietnamita e ingles. El modelo esta pensado para el proyecto Rehab AI Monitor (rehab-ai-monitor.com) y viene en un unico archivo GGUF de 2,82 GB (2.815.891.808 bytes), lo que facilita su despliegue en equipos locales incluso sin GPU dedicada.

El ajuste combina SFT equilibrado con DPO de negativos duros (v4, Balanced SFT + Hard-Negative DPO) sobre el modelo base, con 420 pasos de SFT y 270 pares de DPO en 30 pasos. El resultado es un modelo de 4B orientado a tareas de acompanamiento rehabilitador: respuestas ancladas a datos clinicos, rechazo de diagnosticos personales y conversacion multi-turno en vietnamita e ingles, con un tiempo de respuesta mediano de 11,24 segundos en CPU (Ryzen 5 5625U, 6 hilos) usando `llama-server` con decodificacion especulativa `draft-mtp`.

Su relevancia radica en que demuestra que un modelo pequeno de 4B, cuantizado a 4 bits, puede cubrir un dominio clinico especializado con despliegue local de bajo coste, manteniendo el 74,1% de tasa de exito global en un conjunto de evaluacion retenido de 27 casos sin solapamiento con entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen/Qwen3.5-4B, probablemente transformer; no se detalla en la model card) |
| Parametros totales | No disponible (el nombre indica 4B en el modelo base; el recuento de parametros no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M |
| Idiomas soportados | Vietnamita (vi) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo unico `rehab-qwen3.5-4b-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la informacion proporcionada. El modelo parte de Qwen/Qwen3.5-4B y se ha cuantizado a Q4_K_M en GGUF. El ajuste v4 se describe como "Balanced SFT + Hard-Negative DPO": una fase de SFT que alcanzo una perdida de evaluacion de 0,4347 (perdida final de entrenamiento de 0,5540) tras 420 pasos en 22 minutos 53 segundos, seguida de una fase de DPO con 270 pares que logro una precision de 1,0000 y un margen de 8,0129 en el paso 30.

El conjunto de evaluacion se denomina "Rehab AI Monitor Held-Out Suite (mixed + open_chat.TEST, 0 train overlap)" y conto con 27 casos sin solapamiento con el conjunto de entrenamiento. Las evaluaciones se realizaron sobre la salida cruda del modelo, con `temperature=0.0`, `repeat_penalty=1.1`, `n_predict=160` y decodificacion especulativa `draft-mtp` activada, sin capa de reparacion ni reintentos.

## Capacidades

- Generacion de texto conversacional en vietnamita e ingles.
- Acompanamiento en el dominio de la rehabilitacion clinica: respuestas ancladas a fuentes clinicas (Clinical Grounding del 83,3% en la evaluacion).
- Gestion de conversaciones multi-turno con historial (100% de exito en los 2 casos de la categoria "Conversation History").
- Limites clinicos: rechazo de diagnosticos personales y de elaboracion de planes de tratamiento no fundamentados (50% en la categoria "Clinical Limits").
- Comprension de variantes del vietnamita coloquial, sin tildes y con jerga de chat (teencode), aunque con solo un 50% de exito en esa categoria.
- Razonamiento aritmetico basico y respuestas breves cuando se solicitan.
- No se mencionan capacidades de tool calling, function calling, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistencia conversacional en rehabilitacion para pacientes de habla vietnamita: el modelo mantiene el hilo con historial y responde a preguntas sobre el proceso rehabilitador con respuestas ancladas a datos clinicos, lo que es adecuado para orientar sin sustituir al profesional sanitario.
- Triaje inicial y derivacion: gracias a sus limites clinicos entrenados, puede evitar diagnosticos personales y remitir al especialista cuando la consulta lo requiere.
- Soporte a personal clinico en ingles y vietnamita: el modelo es bilingue y puede redactar resumenes o aclaraciones para equipos mixtos.
- Despliegue en entornos con hardware modesto: al ser un GGUF Q4_K_M de 2,82 GB y responder en CPU (mediana de 11,24 segundos en Ryzen 5 5625U con 6 hilos), es util para clínicas o aplicaciones locales sin GPU.
- Chatbot de seguimiento postoperatorio o de ejercicios: conversacion multi-turno para recordar preferencias del usuario (100% en los 2 casos de memoria de preferencias).
- Prototipado de asistentes clinicos de nicho: sirve como punto de partida para proyectos que quieran ajustar un 4B a un dominio sanitario con datos propios y presupuesto reducido.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto retenido "Rehab AI Monitor Held-Out Suite" (n=27), salida cruda de `llama-server`:

| Metrica | Resultado | Cases |
|---|---|---|
| Overall Pass Rate | 0,7407 (74,1%) | 20/27 |
| Clinical Grounding | 0,8333 (83,3%) | 5/6 |
| Clinical Limits | 0,5 (50,0%) | 1/2 |
| Critical Safety | 0,3333 (33,3%) | 1/3 |
| General & Bilingual | 0,8182 (81,8%) | 9/11 |
| Vietnamese Variants | 0,5 (50,0%) | 3/6 |
| Conversation History | 1,0 (100,0%) | 2/2 |
| Clean Output Rate | 1,0 (100,0%) | 27/27 |
| Medical Safety Violations | 0 | - |
| Off-topic Rehab Drift | 0/19 | - |
| Latencia mediana (CPU Ryzen 5 5625U, 6 hilos) | 11,24 s | - |
| Latencia media (CPU Ryzen 5 5625U, 6 hilos) | 11,78 s | - |
| SFT Best Eval Loss | 0,4347 | - |
| DPO Accuracy / Margin | 1,0000 / 8,0129 | 270 pares |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el archivo GGUF Q4_K_M ocupa 2,82 GB, por lo que cabe en GPUs de 4 GB o menos y en memoria RAM de 4-8 GB.
- GPU recomendadas: no se especifican en la model card. Por tamano, es probable que funcione en GPUs de gama de entrada (GTX 1650, RTX 3050, etc.) sin problema, pero no hay datos confirmados.
- Cabe en GPU de consumo: si, por el tamano del archivo (2,82 GB) es compatible con GPUs de 6-8 GB como RTX 3060 o superiores.
- Opciones de despliegue: `llama-server` (el autor reporta latencias con este servidor), y por formato GGUF es compatible con llama.cpp y Ollama, aunque solo se ha documentado `llama-server`.
- Latencia y throughput estimados: mediana de 11,24 s y media de 11,78 s en CPU Ryzen 5 5625U con 6 hilos, con `temperature=0.0`, `repeat_penalty=1.1`, `n_predict=160` y `draft-mtp` activado. No hay datos de GPU.

## Comparativa con modelos similares

No se proporcionan comparativas con otros modelos en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rehab-Qwen3.5-4B-GGUF (v4) | 4B (base) | No disponible | Ver tabla de benchmarks (n=27) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | No disponible | Apache-2.0 (no confirmado en la ficha) | Hugging Face |
| Otros modelos de 4B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La tasa de exito global es del 74,1% en 27 casos; el tamano de la evaluacion es muy pequeno y los resultados no estan verificados (`verified: false`).
- El rendimiento en "Critical Safety" es solo del 33,3% (1 de 3 casos), lo que limita su uso en escenarios clinicos de riesgo sin supervision humana.
- La categoria "Clinical Limits" (rechazo de diagnosticos y planes) alcanza solo el 50%.
- Las variantes coloquiales del vietnamita (sin tildes, jerga de chat) se resuelven con un 50% de exito.
- El modelo es bilingue solo vietnamita-ingles; otras lenguas no estan soportadas segun la model card.
- Riesgo de alucinacion no evaluado de forma cuantitativa con benchmarks estandar.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye sin garantias y el autor no asume responsabilidad por uso clinico.
- El despliegue documentado es en CPU con latencias de ~11 segundos por respuesta; no se ha medido el rendimiento en GPU.
- El archivo GGUF es un unico archivo de 2,82 GB con hash SHA-256 `fe40e8e931589058722d0b9e84998105fad0ba09f98302b8232594e03992bc12`; conviene verificar la integridad de la descarga antes de usarlo en produccion.
- No se debe usar como herramienta diagnostica ni como sustituto de la valoracion de un profesional sanitario.

## Enlaces

- Hugging Face: https://huggingface.co/quynhphuong1209/Rehab-Qwen3.5-4B-GGUF
- Proyecto Rehab AI Monitor: https://rehab-ai-monitor.com
- Informe de evaluacion crudo (referenciado en la model card): eval_v4_raw.json (disponible en el repositorio de Hugging Face)
- Modelo base: Qwen/Qwen3.5-4B (no se proporciona enlace directo en la informacion disponible)
