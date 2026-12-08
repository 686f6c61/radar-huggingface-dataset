# rob-x-ai/kai-decider-35b-qwen4-GGUF

## Resumen

kai-decider-35b-qwen4 es un modelo de decisión desarrollado por rob-x-ai como cuantización GGUF del modelo base kroonen-ai/kai-decider-35b-qwen4, construido con Muse Spark Open para la competición White Circle Halo. No es un modelo generativo al uso: recibe un estado (state) y un conjunto de preguntas tipadas (choice, noul, score) y devuelve una probabilidad para cada opción, funcionando como un clasificador de decisiones estructurado en lugar de un generador de texto libre.

El modelo se distribuye exclusivamente en formato GGUF con dos cuantizaciones (Q8_0 y Q4_K_M) y está pensado para servirse mediante Ollama v0.40.21 o superior y llama.cpp b12973 o superior a través del endpoint POST /v1/systemone, sin necesidad de Modelfile. Cada fichero incorpora la plantilla de decisión (tokenizer.chat_template.systemone) y las claves decision.* con temperaturas específicas por tipo de pregunta (choice 0.973, noul 1, score 0.91).

Con 56.376.690.560 parámetros reales según safetensors, el modelo está orientado a tareas de clasificación y enrutamiento con contexto largo (hasta 65.536 tokens según el ejemplo de llama-server), lo que lo hace relevante para pipelines de agentes donde se necesita decidir entre opciones discretas sobre trazas extensas en lugar de generar respuestas abiertas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decisión sobre base Qwen, según nomenclatura qwen4) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (valor usado en el ejemplo de llama-server con -c 65536) |
| Tipos de cuantizacion | Q8_0 (60,0 GB, en 2 partes) y Q4_K_M (36,1 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | muse-spark-open (license: other) |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectónicos en la información proporcionada más allá de que el modelo base es kroonen-ai/kai-decider-35b-qwen4 y que la nomenclatura sugiere una base de la familia Qwen. El modelo se presenta como un decision model que lee un estado y preguntas tipadas (choice, noul, score) y devuelve una probabilidad por opción, con temperaturas diferenciadas por tipo de pregunta configuradas en las claves decision.* del propio fichero GGUF.

Sobre el entrenamiento, la model card remite a la del modelo base y detalla el proceso de descontaminación de benchmarks: antes del entrenamiento, cada fila de entrenamiento se comparó contra todos los ítems de los benchmarks públicos reportados (Typed Decisions, OpenDecisions, JevBench, DecisionPivot, BEV y la suite Decision Index 0.3) mediante hash exacto, MinHash de near-duplicates (5-gramas de caracteres, umbral 0,7) y coincidencia de secuencias de 13 palabras. Se descartaron 45.385 filas. Persiste solapamiento a nivel de fuente con datasets públicos como BANKING77, CLINC150, MASSIVE, GoEmotions, CUAD, SQuAD 2.0, FOLIO, RuleTaker/ProofWriter, UltraFeedback, HelpSteer2, entre otros, lo que implica que las puntuaciones en esos benchmarks no son zero-shot a nivel de dataset. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de decisiones estructurada: recibe un estado y preguntas tipadas (choice, noul, score) y devuelve una probabilidad por opción.
- Preguntas de tipo choice: selección entre un conjunto de criterios con etiquetas definidas por el usuario.
- Preguntas de tipo noul: decisión binaria sí/no con instrucciones en lenguaje natural.
- Preguntas de tipo score: puntuación probabilística sobre una escala.
- Procesamiento de estados largos: validado sobre 200 preguntas de Typed Decisions cuyos estados son trazas de agente extensas, con 96,5 % de acuerdo frente a la versión bf16.
- Servido mediante API compatible con POST /v1/systemone en Ollama (v0.40.21+) y llama.cpp (b12973+).
- Soporte de contexto largo: el ejemplo de despliegue usa -c 65536.
- Capacidad conversacional (tag conversational) y endpoints_compatible.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de un ticket como estado, plantear una pregunta choice con criterios (billing, shipping, tech) para asignar el equipo correcto, como muestra el ejemplo de la model card con el ticket 4411.
- Decisión de reembolso: usar una pregunta noul ("Is a refund requested?") sobre el estado del ticket para determinar si procede reembolso, aprovechando la temperatura específica de 1 para este tipo.
- Clasificación de intenciones en atención al cliente: con contexto de hasta 65.536 tokens, procesar conversaciones multi-turno completas y decidir la intención sobre conjuntos amplios de etiquetas (el modelo base se evalúa sobre BANKING77 con 77 opciones y CLINC150 con 151).
- Moderación y análisis de sentimiento: plantear preguntas score sobre el estado de un mensaje para obtener una puntuación probabilística de toxicidad o emoción.
- Verificación de respuestas en pipelines RAG: usar el modelo para decidir si una respuesta generada está soportada por el contexto, en línea con los benchmarks RAGTruth del ecosistema del modelo base.
- Puntuación de preferencias en evaluación de respuestas: preguntas score para comparar la calidad de dos respuestas generadas en un pipeline de evaluación automática.
- Decisión sobre trazas de agente: dado el historial completo de un agente como estado, decidir el siguiente paso o la clasificación final, validado sobre las 200 preguntas de Typed Decisions con trazas largas.

## Benchmarks y rendimiento

La model card reporta comparaciones de la cuantización Q8_0 servida con Ollama v0.40.21 frente a transformers pipeline("decision") sobre los pesos bf16, con las mismas preguntas:

| Benchmark | Preguntas | Acuerdo en opción top | Diferencia media de probabilidad |
|---|---:|---:|---:|
| OpenDecisions | 40 | 100 % | 0,004 |
| JevBench | 40 | 100 % | 0,008 |
| Typed Decisions | 200 | 96,5 % | 0,036 (máx. 0,175) |

En Typed Decisions, la precisión de la cuantización fue 0,595 frente a 0,600 del modelo bf16. No se han publicado en la información disponible resultados absolutos de benchmarks frente a otros modelos (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada: aproximadamente 60 GB para Q8_0 y 36 GB para Q4_K_M, más overhead de contexto KV; con -c 65536 el consumo adicional de caché es significativo.
- GPU recomendadas: A100 80 GB o H100 80 GB para Q8_0; para Q4_K_M, GPU de 48 GB (A6000, L40S) o configuraciones multi-GPU.
- GPU de consumo: Q4_K_M (36,1 GB) no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) en una sola tarjeta; requeriría offload parcial a CPU o múltiples GPU.
- Opciones de despliegue: Ollama v0.40.21 o superior (ollama pull hf.co/rob-x-ai/kai-decider-35b-qwen4-GGUF:Q4_K_M) y llama.cpp b12973 o superior (llama-server con -ngl 999 -c 65536 -fa on).
- El fichero Q8_0 está dividido en 2 partes por el límite de 50 GB del Hub; deben descargarse ambas en la misma carpeta y apuntar llama.cpp a la primera parte.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| kai-decider-35b-qwen4-GGUF (este) | 56,4 B | 65.536 | GGUF (Q8_0, Q4_K_M) | muse-spark-open | Decision model tipado |
| kroonen-ai/kai-decider-35b-qwen4 (base) | 56,4 B | no disponible | bf16 (safetensors) | no disponible | Decision model tipado |
| Alternativas de clasificación generativa | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría (decision models con API /v1/systemone) para establecer una comparativa más amplia.

## Limitaciones y advertencias

- El modelo solo soporta inglés (language: en); no se garantiza comportamiento en castellano u otros idiomas.
- No es un modelo generativo: no produce texto libre, solo probabilidades sobre opciones; usarlo fuera de su API de decisión no es su propósito.
- Riesgo de alucinación no evaluado de forma estándar; la validación disponible se limita al acuerdo con la versión bf16, no a la corrección absoluta de las decisiones.
- Solapamiento a nivel de fuente con datasets de benchmark (BANKING77, CLINC150, MASSIVE, GoEmotions, CUAD, SQuAD 2.0, FOLIO, entre otros): las puntuaciones en esos benchmarks no son zero-shot a nivel de dataset y pueden estar infladas.
- La licencia muse-spark-open es de tipo "other"; es necesario revisar el fichero LICENSE-MUSE-SPARK-OPEN.md antes de cualquier uso comercial.
- Ollama rechaza un estado vacío ("state": ""); solo llama-server lo acepta.
- El fichero Q8_0 requiere descargar dos partes y cargarlas desde la primera; un manejo incorrecto impide la carga.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación externa muy limitado.
- El modelo base está orientado a la competición White Circle Halo; su madurez para producción general no está documentada.

## Enlaces

- Hugging Face (este repositorio GGUF): https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-GGUF
- Modelo base: https://huggingface.co/kroonen-ai/kai-decider-35b-qwen4
- Licencia Muse Spark Open: https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-GGUF/blob/main/LICENSE-MUSE-SPARK-OPEN.md
