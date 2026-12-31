# YellowPlus/AirDecision-4B-v1.4

## Resumen

AirDecision-4B-v1.4 es un modelo especializado de clasificación estructurada desarrollado por YellowPlus, obtenido mediante fine-tuning de `unsloth/Qwen3.5-4B` (con la torre de visión congelada). En lugar de generar texto, ejecuta una única pasada causal sobre una plantilla de asistente enmascarada con etiquetas decision y devuelve puntuaciones tipadas para tres tipos de pregunta: `choice` (selección entre opciones), `noul` (probabilidad binaria) y `score` (expectativa ordinal). El modelo produce exactamente cero tokens de salida, es determinista y aplica un escalado de temperatura calibrado a posteriori (`T = 0,9309491841059818`).

El modelo está orientado a la evaluación reproducible en JevBench y a cargas de trabajo de decisión en una sola pasada, con hasta 16 preguntas tipadas y 62 opciones candidatas por pregunta en una ventana máxima de 8.192 tokens de entrada. Se distribuye con código de inferencia offline (`inference.py`) y un servidor HTTP loopback compatible con TypeSafe (`serve.py`), verificado para contenedores de solo lectura y sin red.

Su relevancia radica en el compromiso entre coste y precisión para tareas de scoring estructurado: al eliminar la decodificación autoregresiva, la latencia es aproximadamente la de un prefill, y la calibración explícita del modelo permite umbrales de abstencion (política `commit` en `/v1/systemone`) para integrar decisiones binarias en pipelines automatizados sin generación de texto impredecible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` (base `unsloth/Qwen3.5-4B`), protocolo Intern-Decision con prefill causal único |
| Parametros totales | No disponible (el tamaño del repo es de 9,1 GB; el recuento de parámetros no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens de entrada (la truncación está prohibida; entradas mayores devuelven HTTP 422) |
| Tipos de cuantizacion | No disponible (pesos en `bfloat16`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (librería `transformers`) |
| Precisión / atención | `bfloat16`, PyTorch SDPA (transformers nativo, sin runtime XTuner) |
| Límite de opciones y preguntas | 62 opciones (símbolos `A–Z`, `a–z`, `0–9`) por pregunta; hasta 16 preguntas por petición |
| Tokens de salida | 0 (pasada única determinista; sin cadena de pensamiento, sin muestreo, sin reintentos) |
| Calibración | Escalado de temperatura `T = 0,9309491841059818` (`calibration/calibration.json`, verificado por SHA-256 en memoria) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-4B`, un transformer multimodal de 4.000 millones de parámetros de la familia Qwen3.5. Sobre esa base se aplica la formulación enmascarada de Intern-Decision: el modelo no genera una respuesta textual, sino que puntúa un esqueleto de asistente en el que la posición de la etiqueta decision se usa para extraer distribuciones sobre los símbolos candidatos. Así, un único prefill causal produce las puntuaciones de `choice`, `noul` y `score` para hasta 16 preguntas simultáneas, con cero tokens generados. La torre de visión se mantiene congelada durante el ajuste.

El ajuste de v1.4 continúa desde AirDecision-4B-v1.3 mediante una ejecución multitarea breve que combina datos de decisión retenidos con destilación de conocimiento (distribuciones objetivo suaves): 13.483 filas y 17.900 decisiones, 64 pasos, tasa de aprendizaje de 5e-7 con decaimiento coseno hasta 5e-8 (checkpoint `hf-64`). El código de servicio, los límites de entrada y la política yes/no de `/v1/systemone` no cambian respecto a v1.3. Por tanto, el entrenamiento reportado es de ajuste fino supervisado/distilación sobre un modelo base preentrenado; no se documentan detalles sobre datos de RLHF o DPO, número de tokens de preentrenamiento ni composición del dataset base.

## Capacidades

- Clasificación estructurada en una sola pasada: preguntas `choice` (elección entre opciones), `noul` (probabilidad binaria sí/no) y `score` (expectativa ordinal).
- Puntuación de hasta 16 preguntas tipadas por petición, con hasta 62 opciones candidatas por pregunta.
- Salida calibrada: probabilidades tras escalado de temperatura verificado (T = 0,9309491841059818).
- Política de compromiso para respuestas yes/no en `/v1/systemone`: JevBench lee "sí" solo con P(yes) ≥ 0,80, "no" solo con P(yes) ≤ 0,20 y cualquier valor intermedio cuenta como abstención.
- Determinismo total: cero tokens generados, sin muestreo, sin cadena de pensamiento, sin reintentos ni ensamblados de modelos.
- Soporte multimodal de entrada heredado de la base (el tag de pipeline es `image-text-to-text`), aunque la torre de visión está congelada y el foco es la decisión tipada.
- Servidor HTTP loopback compatible con TypeSafe con rutas `/health`, `/v1/models`, `/v1/systemone` y `/v1/decisions` (alias `/v1/jev`, `/api/alpha/decisions`).
- Error semántico HTTP 422 con `{"detail": "..."}` para esquemas inválidos, más de 8.192 tokens (`max_tokens_exceeded`), más de 62 opciones o uso de la etiqueta decision dentro de la evidencia.
- Funcionamiento offline en contenedores `--network none --read-only` (`HF_HUB_OFFLINE=1`, `PYTHONDONTWRITEBYTECODE=1`, sin escrituras a disco).
- Soporte de herramientas y agentes: no disponible (el modelo no genera texto ni llamadas a funciones).
- Idiomas: solo inglés.

## Casos de uso

- Evaluación reproducible de benchmarks: el servidor `/v1/systemone` y el adaptador `typesafe` de JevBench permiten ejecutar los splits easy, original y hard con resultados deterministas y registros JSONL, ideal para comparar versiones del modelo sin el ruido de la generación autoregresiva.
- Filtrado binario de calidad en pipelines de datos: la tarea `noul` devuelve una probabilidad de sí/no calibrada para cada item, y la política `commit` (umbrales de 0,20 y 0,80) permite descartar automáticamente casos dudosos en lugar de forzar una decisión.
- Enrutado y selección de opciones: la tarea `choice` con hasta 62 candidatos en un solo pase permite clasificar una entrada entre categorías etiquetadas, con latencia de un único prefill y sin generación.
- Puntuación ordinal y ranking: la expectativa de `score` permite ordenar items (por ejemplo, prioridad o severidad) y comparar distribuciones mediante métricas KL, Brier y ECE, útiles para calibrar sistemas de decisión.
- Control de acceso y validación en tiempo de ejecución: la integración en un servicio loopback sin red ni escrituras a disco encaja en entornos aislados donde se necesita una decisión estructurada y auditable antes de ejecutar instrucciones.
- Investigación en destilación y calibración: el checkpoint include comparativas v1.3 frente a v1.4 con precisión, soft-gold y pilotos de calibración, útil para estudiar cómo la destilación de distribución suave afecta a la calibración frente a la exactitud.
- Servicio de decisión en producción con latencia acotada: al no generar tokens y serializar las pasadas con un lock (una petición por pasada, sin batching), el modelo ofrece un presupuesto de latencia predecible para decisiones puntuales que no requieren texto libre.

## Benchmarks y rendimiento

| Medida (split público, medición interna) | v1.3 | v1.4 |
|---|---:|---:|
| Precisión media en siete conjuntos | 91,70 | 91,89 |
| JevBench Original / Hard (backend XTuner) | 71 / 85 | 72 / 86 |
| Precisión de decisión tipada (accuracy-v1) | 80,70 | 80,05 |
| Soft-gold tipado: precisión / KL / Brier / ECE | 0,8055 / 0,0798 / 0,0425 / 0,149 | 0,799 / 0,081 / 0,0422 / 0,151 |
| Piloto de distribución conocida, Brier esperado calibrado / ECE | — | 0,599 / 0,173 |

El autor señala explícitamente que no todo mejoró respecto a v1.3: la precisión de decisión tipada baja 0,65 puntos y el KL frente al oro es ligeramente mayor. No se han publicado resultados de benchmarks en la información disponible más allá de los datos internos citados (MMLU, HumanEval, GSM8K y similares no están reportados).

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 9,1 GB en el repositorio, lo que con `bfloat16` implica un consumo de memoria de aproximadamente 9 a 11 GB para el modelo, más activaciones y caché de atención de hasta 8.192 tokens; no se proporciona una cifra oficial de VRAM.
- GPU recomendadas: no disponible en la documentación (el tag de la model card es `region: us` y no se enumeran tarjetas probadas).
- Cabe en GPU de consumo: no disponible como afirmación oficial; por el tamaño del repositorio es compatible en principio con GPUs de al menos 12–16 GB, pero no confirmado.
- Opciones de despliegue: `transformers` nativo (`inference.py`), servidor loopback `serve.py`/`serve.sh` y adaptador JevBench `typesafe`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y el modelo no es compatible con decodificación generativa.
- Latencia y throughput: no disponibles; la latencia equivale a un prefill de hasta 8.192 tokens y las pasadas se serializan con un lock (una petición por pasada, sin batching).

## Comparativa con modelos similares

No hay datos de rendimiento de modelos comparables en la información proporcionada. La única referencia interna es la versión anterior del propio modelo:

| Modelo | Precisión media (siete conjuntos) | JevBench Orig/Hard | Decisión tipada (accuracy-v1) | Licencia | Estado |
|---|---:|---:|---:|---|---|
| AirDecision-4B-v1.4 | 91,89 | 72 / 86 | 80,05 | Apache 2.0 | Publicado |
| AirDecision-4B-v1.3 | 91,70 | 71 / 85 | 80,70 | Apache 2.0 | Versión anterior |
| Otros modelos de decisión comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Idioma: soporta exclusivamente inglés; no hay datos de rendimiento en otros idiomas.
- Salida sin texto: el modelo no genera explicaciones ni razonamiento; solo puntuaciones sobre opciones. Las etiquetas decision no deben aparecer en la evidencia (de lo contrario, devuelve HTTP 422).
- Ventana estricta: 8.192 tokens con truncación prohibida; las entradas más largas fallan con un error HTTP 422.
- Capacidad por petición: máximo de 16 preguntas y 62 opciones por pregunta; las opciones deben ser símbolos de un solo token del conjunto `A–Z`, `a–z`, `0–9`.
- Calibración dependiente del contexto: el escalado de temperatura (T = 0,9309491841059818) y los umbrales `commit` están fijados en el servidor; uso fuera de JevBench o con distribuciones distintas no está validado (el piloto de distribución conocida da ECE 0,173).
- Regresión respecto a v1.3: la precisión de decisión tipada baja 0,65 puntos y el KL empeora ligeramente; conviene elegir la versión según la métrica prioritaria.
- Sin batching: el servidor serializa las pasadas con un lock, limitando el throughput en cargas concurrentes.
- Riesgo de alucinación y sesgos: no se reportan análisis de sesgo ni evaluaciones de alucinación; al ser una base de 4B ajustada sobre un corpus específico, los sesgos y errores se heredan del modelo base y de los datos de decisión.
- Licencia Apache 2.0: permite uso comercial, pero responsabilidad del despliegue y validación recae en quien lo integra; el modelo no está orientado a usos de alto riesgo sin auditoría adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YellowPlus/AirDecision-4B-v1.4
- Versión anterior: https://huggingface.co/YellowPlus/AirDecision-4B-v1.3
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- JevBench (repositorio del benchmark): https://github.com/fstandhartinger/jevbench
- JevBench (sitio): https://benchmarkheaven.com
- Intern-Decision (repositorio): https://github.com/InternLM/Intern-Decision
