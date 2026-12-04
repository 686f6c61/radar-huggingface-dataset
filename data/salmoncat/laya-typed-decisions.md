# Salmoncat/laya-typed-decisions

## Resumen

Laya typed-decisions (checkpoint de Salmoncat) es un modelo de clasificación de texto no autorregresivo de 421 millones de parámetros, construido sobre el encoder ModernBERT-large. No genera texto: recibe un estado (un mensaje, un registro JSON, un hilo de tickets) junto con un conjunto de preguntas tipadas y devuelve, para cada pregunta, una distribución de probabilidad sobre las opciones posibles. Se enmarca en la categoría de modelos "System 1", es decir, decisiones rápidas y calibradas en una sola pasada hacia delante, frente al razonamiento multi-paso de los modelos generativos.

El modelo es un fine-tune comunitario del checkpoint oficial `convaiinnovations/laya-typed-decisions`, entrenado sobre el benchmark `LocalLLaMA/typed-decisions` con el método RLCD (REINFORCE con baseline de media de grupo más entropía cruzada suave contra las distribuciones del profesor). No es una release oficial de Convai Innovations. La inferencia se realiza a través del runtime `laya`.

Su relevancia radica en el enfoque: sustituye la generación de texto por cabezas de clasificación tipadas (elección, puntuación ordinal y booleana) con calibración explícita, lo que permite integrar decisiones auditables y con confianza cuantificada en pipelines de agentes. El contexto es limitado (1024 tokens) y el modelo es monolingüe en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT-large (28 capas, hidden 1024, 16 cabezas, 8192 posiciones) + cabeza TransformerEncoder de 2 capas |
| Parámetros totales | 421.293.830 (encoder 394,8M, head 25,2M, scorer 1,05M, act_head 0,26M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`max_len`); presupuesto del bloque de opciones 256 tokens (`head_max_len`) |
| Tipos de cuantización | no disponible (pesos publicados en float16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (206 tensores en un único `model.safetensors`, float16, 842 MB) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-large` como encoder. La secuencia de entrada combina el estado y el texto de la pregunta, con un token marcador por cada opción de respuesta. A la salida del encoder se suma un embedding de tipo de pregunta (`type_emb`, 1024 dimensiones) a cada token, y el resultado pasa por un TransformerEncoder de 2 capas (pre-norm, 16 cabezas, feed-forward 4096). En las posiciones de los marcadores, un scorer (LayerNorm → Linear(1024,1024) → GELU → Linear(1024,1)) produce logits que se normalizan mediante softmax enmascarado sobre las opciones. Cada tipo de pregunta lleva su propia temperatura de softmax.

Existen tres primitivas de pregunta: `choice` (distribución sobre opciones con nombre), `score` (nivel ordinal) y `noul` (probabilidad de verdadero sobre los marcadores false/true). Adicionalmente, una `act_head` recibe el token CLS más cuatro características (probabilidad top-1, diferencia top1−top2, entropía normalizada y número de opciones/255) y emite la decisión `continue` frente a `escalate`, con un coste de escalado de 0,5 y una penalización de 3,0 por acción incorrecta.

El entrenamiento se inicializó desde `convaiinnovations/laya-typed-decisions` (a su vez fine-tune de `convaiinnovations/laya`), usando el split de entrenamiento del benchmark (1.200 casos, 6.000 decisiones). El método RLCD combina REINFORCE con baseline de media de grupo y entropía cruzada suave contra las distribuciones del profesor, con una recompensa estrictamente propia (logarítmica y esférica, y ranked probability score para preguntas ordinales). Se ejecutó en 2×T4 en bf16 con gradient checkpointing: 7.313 actualizaciones, 1 época, 1,96 horas, con `max_len` 1024 y 4.096 tokens por lote.

## Capacidades

- Clasificación de decisiones tipadas: distribuciones de probabilidad por pregunta sobre opciones de elección, niveles ordinales y valores booleanos.
- Calibración explícita: devuelve `confidence`, `answer_confidence` y un bloque `action` por pregunta.
- Decisión de acción: `act_head` emite `continue` o `escalate` con costes configurables.
- Procesamiento por lotes: `predict_batch` comparte pasadas hacia delante para puntuar colas de estados.
- Lectura de estados heterogéneos: mensajes, registros JSON y hilos de tickets.
- Sin tool calling ni function calling: no es un modelo generativo ni soporta agentes multi-paso.
- Sin capacidades multilingües: solo inglés.
- Sin modo thinking, visión ni audio.

## Casos de uso

- Atención al cliente automatizada: clasificar tickets entrantes en categorías (por ejemplo, `delivery`), estimar urgencia y riesgo de abandono, y decidir si se responde directamente o se escala a un humano, usando la `act_head` y la confianza por pregunta.
- Enrutado de incidencias de seguridad: dado un registro de incidente, asignar nivel de severidad ordinal y decidir si requiere intervención humana, con probabilidades calibradas para priorizar la cola de revisión.
- Procesamiento de facturas: clasificar documentos y extraer decisiones de validación (categoría, nivel de confianza) en un pipeline de back office, aprovechando el 0,824 de precisión reportado en el workflow `invoice_processing`.
- Observabilidad de trazas de agentes: evaluar trazas de ejecución y decidir si continuar o escalar, con la ventaja de que el modelo es determinista y no genera texto adicional.
- Moderación y triaje por lotes: puntuar colas de estados con `predict_batch` para filtrar casos que requieren revisión, usando la entropía y el gap top1−top2 como señal de incertidumbre.
- Automatización de decisiones auditables: registrar distribuciones completas por pregunta para auditoría, dado que el modelo devuelve probabilidades en lugar de texto libre, lo que facilita el cumplimiento y la trazabilidad.

## Benchmarks y rendimiento

400 casos de test × 5 preguntas = 2.000 decisiones, split oficial de test, medido por el entrenamiento:

| Modelo | Accuracy | Soft acc | Brier ↓ | ECE ↓ | Score MAE ↓ |
|---|---|---|---|---|---|
| Este checkpoint | 0,7715 | 0,5658 | 0,0507 | 0,1445 | 0,2223 |
| `convaiinnovations/laya-typed-decisions` (publicado) | 0,766 | 0,471 | 0,062 | 0,213 | 0,242 |
| TypeSafe Jev 1.13.0 (publicado) | 0,727 | 0,580 | 0,148 | 0,144 | 0,391 |
| ModernBERT-base specialist (publicado) | 0,646 | 0,542 | 0,119 | 0,179 | 0,444 |
| Mayoría por pregunta | 0,461 | — | — | — | — |
| Adivinanza aleatoria | 0,318 | — | — | — | — |

Latencia de 124,1 ms p50 y 164,5 ms p95 por decisión en 2×T4. El 99,38% de las decisiones caen dentro de un nivel ordinal del valor de referencia. Distancia a las distribuciones de voto de referencia: KL 0,0863, variación total 0,1319.

| Workflow | Decisiones | Accuracy |
|---|---|---|
| `invoice_processing` | 500 | 0,824 |
| `customer_service` | 500 | 0,772 |
| `security_incidents` | 500 | 0,764 |
| `agent_trace_observability` | 500 | 0,726 |

La ventaja sobre el checkpoint base es de 0,0055 de accuracy en 2.000 decisiones, dentro del ruido (1 EE ≈ 0,009); la diferencia principal está en la calibración (Brier y MAE menores, ECE 0,14 frente al 0,21 publicado del base).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en float16 ocupa 842 MB; con overhead del runtime, cabe holgadamente en GPUs de 4 GB o menos.
- GPU recomendadas: T4 (referencia medida), RTX 3060/4060, RTX 4090, A100, H100; el modelo es pequeño y no requiere GPUs de datacenter.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2-4 GB de VRAM; también ejecuta en CPU (carga en 1,3 s en CPU según la model card).
- Opciones de despliegue: runtime oficial `laya` (pip install laya); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: 124,1 ms p50 y 164,5 ms p95 por decisión en 2×T4; `predict_batch` comparte pasadas hacia delante para mejorar el throughput en colas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy (benchmark) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint | 421M | 1024 tokens | 0,7715 | Apache 2.0 | Hugging Face |
| `convaiinnovations/laya-typed-decisions` | 421M (misma arquitectura) | 1024 tokens | 0,766 | Apache 2.0 | Hugging Face |
| TypeSafe Jev 1.13.0 | no disponible | no disponible | 0,727 | no disponible | publicado |
| ModernBERT-base specialist | ~149M (base) | no disponible | 0,646 | no disponible | publicado |

La comparativa se limita a los modelos incluidos en el benchmark de la model card; no se dispone de datos de otros modelos de decisión tipada.

## Limitaciones y advertencias

- Especialista: entrenado en cuatro workflows sintéticos; fuera de ellos se comporta como el checkpoint base `laya` o peor.
- Solo inglés: no soporta otros idiomas.
- Contexto limitado a 1024 tokens, con presupuesto de 256 tokens para el bloque de opciones; los estados largos se truncan y el runtime reporta truncamiento en `usage`.
- Riesgo de alucinación bajo en el sentido generativo (no produce texto libre), pero las distribuciones pueden estar mal calibradas fuera de la distribución de entrenamiento.
- La ventaja sobre el checkpoint base está dentro del ruido estadístico; la mejora real es de calibración.
- No es una release oficial de Convai Innovations; es un fine-tune comunitario con 0 descargas y 0 likes en el momento de la consulta.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del checkpoint base y del dataset.
- Dependencia del runtime `laya` para carga e inferencia; no hay soporte documentado en frameworks de despliegue estándar.

## Enlaces

- Hugging Face: https://huggingface.co/Salmoncat/laya-typed-decisions
- Modelo base: https://huggingface.co/convaiinnovations/laya-typed-decisions
- Dataset: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Encoder: https://huggingface.co/answerdotai/ModernBERT-large
