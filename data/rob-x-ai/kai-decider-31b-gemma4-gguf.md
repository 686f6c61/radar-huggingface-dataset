# rob-x-ai/kai-decider-31b-gemma4-GGUF

## Resumen

kai-decider-31b-gemma4-GGUF es la versión cuantizada en formato GGUF del modelo kai-decider-31b-gemma4, publicado por rob-x-ai. No es un modelo generativo al uso: es un modelo de decisión que recibe un estado (state) y un conjunto de preguntas tipadas (`choice`, `noul`, `score`) y devuelve una probabilidad para cada opción planteada. Está pensado para integrarse en pipelines de clasificación y enrutamiento donde se necesita una distribución de probabilidad sobre alternativas, no texto libre.

El modelo base es un transformer de 30.697.345.596 parámetros (aproximadamente 31B) derivado de google/gemma-4-31B-it, según indica la model card. Esta versión GGUF incorpora la plantilla de decisión (clave `tokenizer.chat_template.systemone`) y las claves `decision.*` con temperaturas por tipo de pregunta (`choice` 1.02, `noul` 0.938, `score` 0.88), de modo que Ollama v0.40.21 o superior y llama.cpp b12973 o superior pueden servirlo directamente en el endpoint `POST /v1/systemone` sin necesidad de un Modelfile.

Su relevancia inmediata es acotada: se publicó el 6 de diciembre de 2026, no acumula descargas ni likes, y su licencia Muse Spark Open impone restricciones de uso. Resulta útil como referencia de un patrón emergente: modelos especializados en decisión estructurada servidos mediante llama.cpp/Ollama, con soporte de contexto largo (65536 tokens configurados en el ejemplo de llama-server).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de google/gemma-4-31B-it, segun la model card) |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65536 tokens (valor usado en el ejemplo de llama-server; no se confirma como maximo oficial) |
| Tipos de cuantizacion | Q8_0 (32.6 GB) y Q4_K_M (18.7 GB) |
| Idiomas soportados | en |
| Licencia | muse-spark-open (modelo derivado); modelo base google/gemma-4-31B-it bajo Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base más allá de identificarlo como derivado de google/gemma-4-31B-it, un transformer de aproximadamente 31B parámetros. Esta versión GGUF no reentrena el modelo: cuantiza los pesos del base y le añade la plantilla de decisión y los metadatos `decision.*` que definen cómo se formulan las preguntas tipadas y qué temperatura se aplica a cada tipo (`choice`, `noul`, `score`).

Sobre los datos de entrenamiento, la card remite a la del modelo base (kroonen-ai/kai-decider-31b-gemma4) y describe un proceso de descontaminación de benchmarks: antes del entrenamiento se comprobó cada fila contra cada ítem de los benchmarks públicos reportados (Typed Decisions, OpenDecisions, JevBench, DecisionPivot, BEV y la suite Decision Index 0.3) mediante hash exacto, MinHash de near-duplicates (5-gramas de caracteres, umbral 0.7) y coincidencia de secuencias de 13 palabras. Se descartaron 45.385 filas. La card reconoce solapamiento a nivel de fuente con datasets como BANKING77, CLINC150, ARC, MASSIVE, GoEmotions, UltraFeedback o xLAM function calling, entre otros, por lo que las puntuaciones en esos benchmarks no son estrictamente zero-shot a nivel de dataset. No se especifica el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de decisión estructurada: devuelve una probabilidad por cada opción ante preguntas de tipo `choice` (elegir entre criterios), `noul` (sí/no) y `score` (puntuación).
- Enrutamiento y asignación: selecciona la categoría o equipo adecuado a partir de un estado textual (por ejemplo, un ticket de soporte).
- Extracción de decisiones binarias: responde preguntas de sí/no con una distribución de probabilidad asociada.
- Puntuación de opciones: asigna un score a cada alternativa planteada.
- Integración con tool calling de servidores: expuesto vía endpoint `POST /v1/systemone` en Ollama y llama.cpp, compatible con el ecosistema de endpoints.
- Capacidades multilingües: limitadas al inglés según la card.
- No se documentan capacidades de visión, audio, generación de texto libre ni modo thinking.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de un ticket como estado, el modelo responde a una pregunta `choice` con criterios como facturación, envíos o técnico, devolviendo la probabilidad de cada equipo. Es el ejemplo canónico de la propia card.
- Decisión de reembolso: con el estado de un pedido o incidencia, una pregunta `noul` ("¿se solicita reembolso?") permite automatizar la primera capa de triaje con una probabilidad calibrada.
- Clasificación de intenciones en asistentes conversacionales: usando listas de etiquetas amplias (la card menciona BANKING77 con 77 opciones y CLINC150 con 151), el modelo puede asignar la intención del usuario a una categoría concreta.
- Moderación y análisis de sentimiento: preguntas `choice` sobre categorías de emoción o toxicidad permiten puntuar contenido entrante en pipelines de moderación.
- Verificación de afirmaciones y detección de alucinaciones: preguntas de tipo `noul` sobre si una respuesta está respaldada por el contexto, útil en sistemas RAG que necesitan un filtro de fidelidad.
- Preferencia entre respuestas: preguntas `score` o `choice` para ordenar pares de respuestas generadas, como capa de reranking en pipelines de evaluación automática.
- Razonamiento lógico y espacial acotado: la card cita benchmarks como BEV (Spatial and logical reasoning) y RuleTaker/ProofWriter, lo que sugiere uso en tareas de decisión sobre reglas y relaciones espaciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona los benchmarks usados para evaluación (Typed Decisions, OpenDecisions, JevBench public tiers, DecisionPivot, BEV y la suite Decision Index 0.3) y el proceso de descontaminación, pero no incluye puntuaciones numéricas.

## Requisitos de hardware

- VRAM estimada: Q8_0 ocupa 32.6 GB de pesos; Q4_K_M ocupa 18.7 GB. Hay que sumar el espacio de contexto (65536 tokens en el ejemplo) y los buffers de inferencia.
- GPU recomendadas: para Q8_0, GPUs con 40-48 GB o más (A100 40/80 GB, H100, L40S 48 GB). Para Q4_K_M, GPUs de 24 GB (RTX 3090, RTX 4090) pueden ser suficientes si se limita el contexto; con 65536 tokens conviene subir a 32 GB o más.
- Cabe en GPU de consumo: Q4_K_M sí en RTX 3090/4090 con contexto moderado; Q8_0 no en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp (llama-server, versión b12973 o superior) y Ollama (v0.40.21 o superior). No se documentan vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kai-decider-31b-gemma4-GGUF (este) | 30.7B | 65536 (ejemplo) | GGUF | muse-spark-open | Modelo de decisión tipada, solo inglés |
| kroonen-ai/kai-decider-31b-gemma4 (base) | 30.7B | no disponible | safetensors (presumible) | no disponible | Modelo original sin cuantizar |
| google/gemma-4-31B-it | ~31B | no disponible | no disponible | Apache-2.0 | Modelo base generativo del que deriva |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: Muse Spark Open incluye una Usage Policy que debe respetarse; no es una licencia permisiva tipo Apache o MIT. El uso comercial requiere revisar los términos del archivo `LICENSE-MUSE-SPARK-OPEN.md`.
- Idioma: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Especialización estrecha: no es un modelo generativo; no debe usarse para producir texto libre, resumir o conversar.
- Riesgo de alucinación: al devolver probabilidades sobre opciones, puede asignar alta confianza a opciones incorrectas si el estado es ambiguo o está fuera de distribución.
- Contaminación parcial: aunque se descontaminaron 45.385 filas, persiste solapamiento a nivel de fuente con datasets de los benchmarks citados, por lo que las puntuaciones no son estrictamente zero-shot.
- Estado vacío: Ollama rechaza un `state` vacío; llama-server lo acepta. Conviene validar la entrada en producción.
- Madurez: publicación reciente (diciembre de 2026) sin descargas ni validación comunitaria; no hay evidencia de uso en producción.
- Contexto: el valor de 65536 tokens aparece en el ejemplo de llama-server, no confirmado como máximo oficial; contextos más largos pueden degradar la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-GGUF
- Modelo base: https://huggingface.co/kroonen-ai/kai-decider-31b-gemma4
- Licencia Muse Spark Open: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-GGUF/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
