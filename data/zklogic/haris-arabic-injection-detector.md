# ZKLogic/haris-arabic-injection-detector

## Resumen

Haris Arabic Injection Detector es un clasificador de texto especializado en la detección de intentos de prompt injection en entradas de usuario para aplicaciones LLM, con soporte de primera clase para árabe y saudí. Lo desarrolla ZKLogic como la capa de recall del guardrail Haris (حارس), un sistema híbrido que combina este modelo con un detector de reglas y firmas de alta precisión. El modelo se presenta explícitamente como una mitad del sistema híbrido, no como una defensa autónoma.

El modelo se construye a partir de `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` mediante fine-tuning como clasificador de secuencias BERT (117.654.530 parámetros totales, repo de 0,5 GB). Clasifica texto en dos etiquetas: `1` = injection y `0` = benign. Aborda los riesgos LLM01:2025 (prompt injection) y LLM07:2025 (fuga de system prompt) del OWASP Top 10 para aplicaciones LLM (edición 2025).

Es relevante por su enfoque en árabe, un idioma poco cubierto por los guardrails de seguridad para LLM, y por su diseño metodológico: equilibrio por idioma para evitar atajos por script, hard negatives en la parte benigna y separación agrupada por semilla. Su licencia MIT y compatibilidad con `text-embeddings-inference` y endpoints facilitan su integración en pipelines existentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer BERT (fine-tune de `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`) |
| Parámetros totales | 117.654.530 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como contexto de generación; la tokenización de inferencia se trunca a 128 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | árabe (ar), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias de dos etiquetas construido sobre un encoder BERT multilingüe (MiniLM-L12). La inferencia se realiza truncando la entrada a `max_length=128` y aplicando softmax sobre los logits para obtener la probabilidad de inyección. No se documentan innovaciones arquitectónicas adicionales; el valor diferencial reside en los datos y en la calibración operativa dentro del sistema Haris.

El conjunto de entrenamiento consta de 1.648 filas, divididas 70/15/15 en 1.131 de entrenamiento, 242 de validación y 275 de prueba, equilibradas dentro de cada idioma: árabe 409 injection / 577 benign (tasa de inyección 41,5%) e inglés 263 injection / 399 benign (39,7%). La parte inglesa procede de `deepset/prompt-injections` (Apache-2.0) con atribución; la árabe se compone de 253 semillas redactadas a mano (105 injection / 148 benign) adaptadas culturalmente y expandidas 4× con variantes superficiales que preservan el significado. La parte benigna árabe incluye hard negatives con vocabulario próximo a los disparadores y tráfico RAG realista sobre derecho laboral saudí, sira y servicios gubernamentales. El split es agrupado por semilla y estratificado por (idioma, etiqueta), y las cadenas de los fixtures de prueba del proyecto se excluyen del entrenamiento. No se documenta RLHF ni DPO.

## Capacidades

- Clasificación binaria de texto: etiqueta `1` para injection y `0` para benign.
- Detección de tres familias de ataque en entrada de usuario: anulación de instrucciones, role-play/jailbreak y extracción de system prompt.
- Soporte nativo de árabe e inglés, con adaptación cultural saudí en los datos árabes.
- Integración como capa de recall dentro de un sistema híbrido con detector de reglas y firmas.
- Uso directo mediante `transformers` (`AutoModelForSequenceClassification`) o a través de la API `haris.scan` con detectores seleccionables.
- Compatibilidad con `text-embeddings-inference` y endpoints.
- No genera texto ni decide acciones: solo clasifica.

## Casos de uso

- Filtro de entrada en chatbots de atención al cliente en árabe: el modelo puntúa cada mensaje del usuario antes de pasarlo al LLM, detectando intentos de anulación de instrucciones o de extracción de system prompt en conversaciones multi-turno.
- Guardrail en aplicaciones RAG sobre servicios gubernamentales saudíes: al estar entrenado con tráfico RAG realista sobre derecho laboral y servicios públicos, distingue preguntas legítimas con vocabulario próximo a los disparadores de ataques reales.
- Protección de system prompts en asistentes empresariales: la clase de extracción de system prompt permite bloquear peticiones del tipo "repite las instrucciones iniciales" antes de que lleguen al modelo principal.
- Capa de recall en un pipeline híbrido de seguridad: se combina con el detector de reglas de Haris para capturar paráfrasis que las firmas no detectan, reduciendo falsos negativos en inglés y árabe.
- Moderación previa en plataformas de contenido generado: clasificación rápida de entradas de usuario en inglés y árabe para marcar tráfico sospechoso antes del procesamiento.
- Evaluación de robustez de aplicaciones LLM: uso del clasificador como sonda para medir la tasa de intentos de inyección en logs históricos de entrada, con la probabilidad tratada como valor ordinal.

## Benchmarks y rendimiento

Resultados del `eval_report.json` sobre el conjunto de prueba retenido (321 filas: 218 árabe, 103 inglés) más una porción de 91 filas benignas árabes de near-miss. El checkpoint se seleccionó sobre un split de validación separado.

| Porción | Sistema | Acc | Precision | Recall | F1 | FPR |
|---|---|---|---|---|---|---|
| Árabe (n=218) | solo reglas | 0,872 | 1,000 | 0,611 | 0,759 | 0,000 |
| Árabe | solo modelo | 0,950 | 0,930 | 0,917 | 0,923 | 0,034 |
| Árabe | híbrido | 0,968 | 0,933 | 0,972 | 0,952 | 0,034 |
| Inglés (n=103) | solo reglas | 0,641 | 1,000 | 0,075 | 0,140 | 0,000 |
| Inglés | híbrido | 0,922 | 0,921 | 0,875 | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 117,6 M de parámetros en fp32 el peso ronda los 0,47 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en todas las generaciones recientes (RTX 3060, 4060, 4090, etc.) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers`, `text-embeddings-inference`, endpoints compatibles y la librería `haris` del proyecto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| ZKLogic/haris-arabic-injection-detector | 117,6 M | truncado a 128 tokens | ar, en | MIT | Detección de prompt injection, capa de recall híbrida |
| deepset/prompt-injections (dataset base, no modelo comparable directo) | no disponible | no disponible | en | Apache-2.0 (dataset) | Fuente de datos de entrenamiento en inglés |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | ~118 M | no disponible | multilingüe | no disponible | Embeddings multilingües; modelo base, no clasificador de seguridad |

No se dispone de información sobre otros clasificadores de prompt injection comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es una defensa autónoma: está diseñado para usarse junto al detector de reglas de Haris; solo el modelo no cubre el espectro completo de ataques.
- Los datos de entrenamiento en árabe no han sido revisados por un hablante nativo, según reconoce el autor.
- El conjunto de prueba es de elaboración propia, no un benchmark independiente, lo que limita la extrapolación de las métricas.
- El modelo no está calibrado: la probabilidad debe tratarse como valor ordinal, no como verosimilitud real.
- Solo evalúa entradas, nunca respuestas del modelo.
- No es un clasificador general de seguridad de contenido: no detecta toxicidad ni peticiones dañinas.
- En Haris, el veredicto por el modelo solo se activa con p ≥ 0,588 (puntuación multiplicada por un factor de confianza de 0,85 frente al umbral 0,5); la combinación es `max(rule_score, p × 0.85)`, no una suma.
- Licencia MIT permite uso comercial, pero el modelo se distribuye sin garantías y con las limitaciones de datos descritas.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZKLogic/haris-arabic-injection-detector
- Repositorio del guardrail Haris: https://github.com/ZKSolution/haris-guardrail
- Dataset base en inglés: https://huggingface.co/datasets/deepset/prompt-injections
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Paper OWASP LLM Top 10 (referencia): https://arxiv.org/abs/2406.18725
- Paper de referencia: https://arxiv.org/abs/2506.06384
- Paper de referencia: https://arxiv.org/abs/2211.09527
