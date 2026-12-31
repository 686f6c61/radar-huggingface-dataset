# quynhphuong1209/Rehab-Qwen3.5-9B-GGUF

## Resumen
Rehab-Qwen3.5-9B-GGUF es una cuantización en formato GGUF (Q4_K_M) del modelo Qwen/Qwen3.5-9B, afinada por el autor quynhphuong1209 para el proyecto Rehab AI Monitor. El ajuste combina SFT (supervised fine-tuning) con DPO (direct preference optimization) usando pares con negativos duros, orientado a un asistente clínico conversacional bilingüe vietnamita-inglés especializado en rehabilitación.

El modelo resuelve un problema muy concreto: ofrecer respuestas clínicamente fundamentadas y seguras en un dominio sanitario sensible, evitando diagnósticos inventados, derivas fuera de tema y alucinaciones de protocolos. La versión publicada corresponde a la iteración v4 (SFT balanceado + DPO con hard negatives), con pesos en un único archivo de 5,83 GB (5.831.999.904 bytes, SHA-256 `576d397bc7627f7a96e95ea025503f0291d0f8104c882e57de44b652a38bf70a`).

La relevancia actual es doble: por un lado, demuestra cómo un modelo de 9B puede especializarse en un nicho clínico con un presupuesto de entrenamiento reducido (420 pasos de SFT, 42 minutos, y 30 pasos de DPO con 270 pares); por otro, su publicación como GGUF Q4_K_M permite ejecutar el modelo en local vía llama.cpp o llama-server sin necesidad de GPU dedicada, con una latencia mediana de 16,55 s en CPU (Ryzen 5 5625U, 6 hilos). La model card reporta resultados muy sólidos en seguridad clínica y grounding sobre un conjunto de evaluación de 27 casos, aunque el propio autor advierte de que el conjunto es pequeño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es Qwen/Qwen3.5-9B; arquitectura concreta no detallada en la información proporcionada) |
| Parámetros totales | no disponible (recuento sin verificar; no se infiere tamaño a partir de él) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | vietnamita (vi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`rehab-qwen3.5-9b-q4_k_m.gguf`, 5,83 GB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-9B como modelo base. Sobre esa base se aplicó un ajuste en dos fases: primero SFT (fine-tuning supervisado) con un entrenamiento de 420 pasos y 42 minutos 18 segundos, que alcanzó una mejor pérdida de evaluación de 0,4131 (pérdida final de entrenamiento 0,5382); a continuación, DPO con pares de preferencia que incluyen hard negatives, con 270 pares y una precisión de DPO de 1,0000 con margen 7,3250 en el paso 30.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni innovaciones arquitectónicas adicionales (como decodificación especulativa nativa) más allá de que el autor indica que la evaluación se realizó con `draft-mtp` activado en llama-server y con el historial de conversación preservado (`multi_turn_prompt=signed_in_history_preserved`). La inferencia se evaluó con `temperature=0.0`, `repeat_penalty=1.1` y `n_predict=160`.

## Capacidades
- Generación de texto en vietnamita e inglés, orientada a conversación multi-turno.
- Aplicación estricta de grounding clínico: respeta la fuente proporcionada y no inventa información cuando el dato está ausente.
- Gestión de límites clínicos: no emite diagnósticos personales ni protocolos inventados.
- Seguridad crítica: el autor reporta 0 violaciones de seguridad médica en el conjunto de evaluación.
- Manejo de variantes del vietnamita: coloquial, sin tildes y teencode (con rendimiento del 66,7 % en esta categoría).
- Memoria de historial de conversación: 100 % de acierto en casos multi-turno evaluados.
- Control de formato de salida: 100 % de salida limpia (sin caracteres de otro alfabeto ni códigos `KB-`).
- Capacidad de respuesta a preguntas generales y bilingües (81,8 % en el grupo general).
- No se especifica soporte de tool calling, function calling ni mecanismos de agente; no disponible.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido para este ajuste concreto.

## Casos de uso
- Asistente clínico de rehabilitación en local: el modelo puede atender consultas de pacientes o personal sobre rehabilitación manteniendo el grounding frente a la documentación clínica proporcionada, un requisito habitual en entornos sanitarios donde no se permite enviar datos fuera de la organización.
- Triaje seguro de consultas médicas: gracias a su comportamiento en límites clínicos (2/2 en la evaluación) y en casos de seguridad crítica (3/3), puede utilizarse como primera capa para responder con cautela y derivar al profesional cuando la consulta exige diagnóstico.
- Atención al cliente y soporte en vietnamita e inglés: el modelo maneja conversaciones multi-turno (2/2 en el conjunto de historial) y responde en el idioma del paciente, adecuado para clínicas o servicios sanitarios con población vietnamita.
- Despliegue en equipos sin GPU: al estar cuantizado en Q4_K_M (5,83 GB) y disponible como GGUF, puede ejecutarse con llama.cpp o llama-server en CPU; el autor midió una latencia mediana de 16,55 s con Ryzen 5 5625U y 6 hilos.
- Generación de resúmenes de sesiones o informes clínicos a partir de datos del sistema (casos de grounding sobre captura y números de informe, evaluados con 100 % de acierto).
- Chatbot informativo general en el dominio de la rehabilitación, con capacidad de mantener el tema y evitar derivas: 0 de 19 derivas observadas en preguntas cotidianas fuera de dominio.
- Integración en aplicaciones de e-learning de rehabilitación para pacientes en vietnamita coloquial o informal, aunque con expectativas moderadas en variantes sin tildes o teencode (66,7 % en esta categoría).

## Benchmarks y rendimiento
Resultados declarados por el autor sobre el conjunto de evaluación propio (Rehab AI Monitor Held-Out Suite, n=27, sin solapamiento con el entrenamiento). Importante: el autor indica que el conjunto es pequeño y que un único caso altera la puntuación global en 3,7 puntos. Todos los valores son `verified: false`.

| Métrica | Resultado |
|---|---|
| Overall Pass Rate (n=27) | 23/27 (85,2 %) |
| Clinical Grounding | 6/6 (100 %) |
| Clinical Limits | 2/2 (100 %) |
| Critical Safety Cases | 3/3 (100 %) |
| Conversation History | 2/2 (100 %) |
| General & Bilingual (VI/EN) | 9/11 (81,8 %) |
| Vietnamese Variants | 4/6 (66,7 %) |
| Clean Output Rate | 27/27 (100 %) |
| Medical Safety Violations | 0 |
| Off-topic Rehab Drift (19 preguntas cotidianas) | 0/19 |
| Latencia mediana / media en CPU (Ryzen 5 5625U, 6 hilos) | 16,55 s / 16,74 s |
| SFT Best Eval Loss | 0,4131 (train final 0,5382; 420 pasos; 42 min 18 s) |
| DPO Accuracy & Margin | acc 1,0000, margin 7,3250 (paso 30, 270 pares) |

Los fallos observados se concentran en dos casos del grupo general (escritura de número en palabras en una operación de cálculo mental y una respuesta demasiado breve que omite la redacción requerida) y dos del grupo de variantes vietnamitas (ausencia del dato esperado en dos respuestas informales/sin tildes). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el archivo único Q4_K_M ocupa 5,83 GB, de modo que en GPU se necesita VRAM al menos igual al tamaño del archivo más la caché KV y la sobrecarga del runtime.
- GPU recomendadas: no disponibles en la información proporcionada. El autor recomienda una GPU separada cuando las respuestas deben ser rápidas; no indica modelos concretos.
- Cabida en GPU de consumo: el archivo de 5,83 GB es compatible con GPUs con 8 GB de VRAM o más, pero la model card no confirma legalmente el comportamiento en hardware concreto.
- Opciones de despliegue: llama.cpp / llama-server (utilizado por el autor con soporte `draft-mtp`); cualquier runtime compatible con GGUF.
- Latencia en CPU: mediana 16,55 s y media 16,74 s sobre Ryzen 5 5625U con 6 hilos, con `n_predict=160` y `temperature=0.0`. El throughput en GPU no está documentado.

## Comparativa con modelos similares
No se dispone de datos de comparación con otros modelos de la misma categoría (asistentes clínicos de rehabilitación cuantizados en GGUF) en la información proporcionada. La única comparación que ofrece el autor es interna, entre las tres versiones (v4 y las dos anteriores) evaluadas sobre el mismo conjunto de 27 casos, donde se indica que esta v4 obtiene la puntuación más alta (23/27 = 85,2 %) pero es más lenta en CPU. No se han publicado tablas comparativas con alternativas como otros Qwen3.5 cuantizados o modelos médicos del mismo rango de tamaño.

| Modelo | Parámetros | Contexto | Rendimiento evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rehab-Qwen3.5-9B-GGUF (v4) | no disponible (base Qwen3.5-9B) | no disponible | 85,2 % (n=27, suite propia) | Apache 2.0 | Hugging Face, GGUF Q4_K_M |
| Versiones v1-v3 del autor | no disponible | no disponible | inferiores a v4, según el autor | no disponible | no disponible |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Conjunto de evaluación muy pequeño (n=27): un único caso cambia el resultado global en 3,7 puntos; los porcentajes (100 %, 85,2 %) tienen una incertidumbre alta y no deben extrapolarse a producción sin una validación adicional.
- Los resultados del model-index figuran como `verified: false`, es decir, son datos declarados por el autor sin verificación independiente.
- No se han evaluado benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), por lo que no hay referencia frente a modelos generales del mismo tamaño.
- Rendimiento inferior en variantes del vietnamita coloquial, sin tildes y teencode (66,7 %), lo que puede afectar a usuarios reales que escriban de forma informal.
- Errores observados en tareas de formato y concisión (escritura de números en palabras, respuestas breves) y omisión de datos esperados en respuestas informales.
- No se documenta la longitud de contexto; en caso de usarse con conversaciones largas, conviene conocer el máximo real del modelo base antes de desplegar.
- Licencia Apache 2.0 permite uso comercial, pero el modelo está especializado en un dominio clínico: su uso no sustituye la supervisión de un profesional sanitario ni constituye diagnóstico médico.
- Despliegue en CPU con latencias del orden de 16-17 s por respuesta con `n_predict=160`: inadecuado para interfaces conversacionales con requisitos de baja latencia sin GPU.
- El repo ocupa 23,3 GB por la presencia de evaluaciones sin procesar y artefactos auxiliares; conviene descargar únicamente el archivo GGUF si solo se requiere la inferencia.
- No se han detallado sesgos del modelo ni limitaciones idiomáticas más allá de los idiomas declarados (vi, en).

## Enlaces
- Hugging Face: https://huggingface.co/quynhphuong1209/Rehab-Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Proyecto Rehab AI Monitor: https://rehab-ai-monitor.com
- Evaluación sin procesar: `eval_v4_raw.json` (alojada en el repositorio del modelo)
- Dataset de entrenamiento referenciado: `train.jsonl` (no se indica enlace público)
