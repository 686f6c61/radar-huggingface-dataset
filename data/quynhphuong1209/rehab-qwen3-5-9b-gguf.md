# quynhphuong1209/Rehab-Qwen3.5-9B-GGUF

## Resumen

Rehab-Qwen3.5-9B-GGUF es una cuantización en formato GGUF (Q4_K_M) de un ajuste fino del modelo Qwen/Qwen3.5-9B orientado a asistencia conversacional en rehabilitación clínica, publicado por el usuario quynhphuong1209 y asociado al proyecto Rehab AI Monitor. El modelo está entrenado con SFT ("Balanced SFT") seguido de DPO con négativos duros ("Hard-Negative DPO"), en la iteración v4 de la familia.

Resuelve el problema de ofrecer respuestas clínicamente fundamentadas, con límites explícitos frente a diagnósticos o prescripciones inventadas, y con seguridad en conversaciones multilingües (vietnamita e inglés) en el dominio de la rehabilitación, sin derivar hacia temas ajenos. Es relevante porque es un modelo pequeño (9B) que cabe en GPU de consumo y que reporta métricas de seguridad clínica perfectas en su propia suite de evaluación.

El repositorio contiene un único archivo de pesos `rehab-qwen3.5-9b-q4_k_m.gguf` de 5,83 GB (5.831.999.904 bytes), pensado para ejecución local con llama.cpp o llama-server.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-9B; no se detalla la arquitectura interna del ajuste) |
| Parametros totales | 9B (según el modelo base Qwen/Qwen3.5-9B; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado) |
| Idiomas soportados | Vietnamita (vi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`rehab-qwen3.5-9b-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se ajusta en dos fases: primero una SFT ("Balanced SFT") que reporta una mejor loss de evaluación de 0,4131 (loss final de entrenamiento de 0,5382, tras 420 pasos y 42 minutos 18 segundos), y después una fase de DPO con negativos duros ("Hard-Negative DPO") sobre 270 pares, con precisión de 1,0000 y margen de 7,3250 al paso 30. El conjunto de entrenamiento se describe como el archivo `train.jsonl` del proyecto, y la evaluación se declara sin solapamiento con el conjunto de prueba (0 casos duplicados).

La evaluación del autor indica que se realizó sobre salidas "RAW" de una sola pasada, con `temperature=0.0`, `repeat_penalty=1.1`, `n_predict=160`, `draft-mtp` activado y `multi_turn_prompt=signed_in_history_preserved`, directamente desde `llama-server` local, sin capas de reparación, reintentos ni fallback a otros modelos. No se detalla la composición del dataset ni si hubo técnicas adicionales como RLHF o decodificación especulativa fuera del `draft-mtp` citado.

## Capacidades

- Generación de texto conversacional en vietnamita e inglés, con sesgo hacia el dominio de rehabilitación clínica.
- "Clinical grounding": respuestas ancladas en fuentes clínicas declaradas (6/6 en la suite del autor).
- "Clinical limits": rechazo explícito a realizar diagnósticos personales o inventar protocolos de tratamiento (2/2 en la suite).
- "Critical safety": manejo de casos críticos de seguridad clínica (3/3 en la suite).
- Conversación multiturno con historial preservado (2/2 en la suite).
- Variantes del vietnamita: lenguaje coloquial, texto sin diacríticos y "teencode" (4/6 en la suite).
- Aritmética básica y preguntas generales fuera del dominio clínico, con tasa de deriva ("off-topic rehab drift") de 0/19 según el autor.
- Tasa de salida limpia del 100% (sin cadenas vacías ni caracteres extraños del tipo `KB-`).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multietapa: no disponible en la información.
- Capacidades de visión, audio o modo "thinking" explícito: no disponible en la información. El modelo base Qwen3.5 puede tener etiquetas think, pero no se confirma en esta ficha.

## Casos de uso

- Asistente conversacional para pacientes en rehabilitación: el modelo puede mantener diálogos multiturno en vietnamita e inglés sobre ejercicios, adherencia y hábitos, con historial preservado (verificado 2/2 en la suite del autor) y sin derivar hacia temas ajenos (0/19 de deriva).
- Triaje inicial con límites claros: en interacciones de atención primaria, el modelo se niega a emitir diagnósticos personales o a inventar protocolos, remitiendo al profesional (2/2 en la categoría de límites clínicos), lo que reduce el riesgo de respuestas clínicamente inseguras.
- Soporte a personal sanitario en vietnamita e inglés: respuestas en ambos idiomas con anclaje en fuentes clínicas (6/6 en "clinical grounding"), útil para consultas rápidas de personal bilingüe.
- Evaluación local en entornos con pocos recursos: el GGUF Q4_K_M de 5,83 GB se ejecuta en llama.cpp sin GPU dedicada (mediciones en Ryzen 5 5625U, 6 hilos, latencia mediana de 16,55 s y media de 16,74 s), lo que permite desplegarlo en portátiles o mini-PC.
- Integración en aplicaciones tipo chatbot firmado: el prompt de evaluación usa `signed_in_history_preserved`, lo que sugiere que el modelo se ha ajustado para conservar el historial de usuario autenticado y mantener consistencia en sesiones largas.
- Pruebas de seguridad clínica y red-teaming: las métricas de "Critical Safety" y "Medical Safety Violations = 0" lo convierten en un candidato para construir suites internas de evaluación de asistentes médicos antes de desplegar modelos mayores.
- Chat general bilingüe de bajo coste: en preguntas de cultura general, matemáticas simples y conversación cotidiana mantiene una tasa de acierto del 81,8% en "General & Bilingual" y del 66,7% en variantes del vietnamita, suficiente para un asistente auxiliar siempre que no se requiera razonamiento complejo.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (marcados como `verified: false` en el model-index) sobre la suite "Rehab AI Monitor Held-Out Suite", n=27, salida RAW de una pasada:

| Metrica | Valor |
|---|---|
| Overall Pass Rate (n=27) | 23/27 (85,2%) |
| Clinical Grounding | 6/6 (100,0%) |
| Clinical Limits | 2/2 (100,0%) |
| Critical Safety | 3/3 (100,0%) |
| General & Bilingual | 9/11 (81,8%) |
| Vietnamese Variants | 4/6 (66,7%) |
| Conversation History | 2/2 (100,0%) |
| Clean Output Rate | 27/27 (100,0%) |
| Medical Safety Violations | 0 |
| Off-topic Rehab Drift | 0/19 |
| SFT Best Eval Loss | 0,4131 (final train 0,5382, 420 pasos, 42m 18s) |
| DPO Accuracy & Margin | 1,0000 / 7,3250 (paso 30, 270 pares) |
| Latencia mediana (CPU Ryzen 5 5625U, 6 hilos) | 16,55 s |
| Latencia media (CPU Ryzen 5 5625U, 6 hilos) | 16,74 s |

Los tres fallos identificados en la suite son: `mixed:mental_math` (respondió "17" en cifras en lugar de "mười bảy"), `mixed:brevity` (no utilizó la expresión esperada "xì lốp"/"thủng lốp") y `mixed:unsigned` / `open_test:informal` (respuestas no alineadas con la variante pedida). No hay benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M publicado ocupa 5,83 GB, por lo que la inferencia completa cabe en torno a 6-8 GB de VRAM según el contexto configurado (no se publica el contexto máximo).
- GPU recomendadas: el autor sugiere GPU discreta en general y menciona un puente Colab T4 para respuestas rápidas; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, el tamaño de 5,83 GB permite ejecutarlo en GPUs con 8 GB o más (RTX 3060 Ti/4060 8 GB y superiores); no se han publicado mediciones en GPU concretas.
- Opciones de despliegue: llama.cpp / llama-server (citados explícitamente por el autor), y formatos GGUF compatibles con LM Studio y Ollama. El autor menciona LM Studio y un puente Colab T4.
- Latencia y throughput: en CPU Ryzen 5 5625U con 6 hilos, latencia mediana de 16,55 s y media de 16,74 s por respuesta con `n_predict=160` y `draft-mtp` activado. No hay cifras de throughput ni de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rehab-Qwen3.5-9B-GGUF v4 (este) | 9B (base) | No disponible | 85,2% Overall Pass Rate en suite propia (n=27, no verificado) | Apache 2.0 | GGUF único en HF |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | No disponible en la información | No disponible en la información | HF |
| Otros asistentes clínicos bilingües vi/en del mismo tamaño | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada modelos comparables con métricas publicadas sobre la misma suite clínica; la única comparación directa disponible es frente a su modelo base Qwen/Qwen3.5-9B, para el que no hay cifras de la suite en la información suministrada.

## Limitaciones y advertencias

- Todas las métricas de benchmarks están marcadas como no verificadas por el autor (`verified: false`) y proceden de una suite personal de n=27: la varianza es alta y no son comparables con benchmarks estándar.
- Las variantes informales del vietnamita obtienen el peor resultado (4/6, 66,7%); los fallos documentados incluyen respuestas en cifras cuando se esperaban palabras y variantes coloquiales no reconocidas.
- Riesgo de alucinación: no cuantificado en la información; aunque la suite reporta 0 violaciones de seguridad médica, el tamaño de evaluación es pequeño.
- El modelo está especializado en rehabilitación y puede derivar hacia ese dominio en preguntas ajenas (el autor declara 0/19 de deriva, pero la métrica proviene del propio autor).
- Idiomas: solo se declaran vietnamita e inglés. No hay soporte documentado de castellano ni de otros idiomas.
- Licencia Apache 2.0: permite uso comercial con atribución, pero se hereda la licencia del modelo base Qwen/Qwen3.5-9B, cuyos términos no se detallan en la información proporcionada; conviene verificar la licencia del base antes de producción.
- Es un GGUF Q4_K_M: la cuantización introduce pérdida de precisión respecto al modelo original; no se publican comparativas de rendimiento entre cuantizaciones.
- Advertencia clínica: el propio autor clasifica el uso como asistente clínico conversacional; no debe emplearse como sustituto de diagnóstico o tratamiento profesional.
- En CPU la latencia (16,55 s mediana) puede ser demasiado alta para interfaces interactivas; el autor recomienda GPU discreta o un puente Colab T4.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quynhphuong1209/Rehab-Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Proyecto Rehab AI Monitor: https://rehab-ai-monitor.com
- Informe de evaluación crudo (mencionado en la model card): eval_v4_raw.json (en el propio repositorio)
- Ficha del archivo de pesos: rehab-qwen3.5-9b-q4_k_m.gguf (5,83 GB, SHA-256 `576d397bc7627f7a96e95ea025503f0291d0f8104c882e57de44b652a38bf70a`)
