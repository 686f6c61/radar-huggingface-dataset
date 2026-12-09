# rob-x-ai/kai-decider-31b-gemma4-MLX-4bit

## Resumen

kai-decider-31b-gemma4-MLX-4bit es una conversión a formato MLX y cuantización a 4 bits del modelo kroonen-ai/kai-decider-31b-gemma4, un modelo de decisión construido sobre la arquitectura Gemma 4. Lo publica el usuario rob-x-ai y está pensado para ejecutarse en Apple Silicon mediante la librería mlx-lm. No es un modelo generativo de propósito general: su función es leer un estado estructurado y un conjunto de preguntas tipadas (elección entre criterios, verdadero/falso y puntuación por niveles) y devolver una distribución de probabilidad sobre las opciones leyendo los logits del siguiente token correspondientes a las etiquetas de cada opción.

El modelo cuenta con 30.697.345.280 parámetros totales en safetensors y un repositorio de 17,3 GB tras la cuantización afina de 4 bits con tamaño de grupo 64. La conversión se realizó con mlx-lm en el commit 3c5fda5 mediante el comando de cuantización estándar. El autor verificó el resultado contra el modelo bf16 original en transformers usando el backend CUDA de MLX, obteniendo una coincidencia total en la opción superior en OpenDecisions (40 preguntas) y JevBench (40 preguntas), con una brecha media de probabilidad de 0,010 y 0,012 respectivamente, y una coincidencia del 94,0 % en 200 preguntas de Typed Decisions con una precisión de 0,670 frente a 0,675 del original.

La relevancia de esta ficha radica en que ejemplifica una categoría emergente: modelos de decisión que sustituyen la generación libre de texto por la evaluación calibrada de opciones discretas, con temperaturas por tipo de pregunta definidas en el propio repositorio (choice 1,02, noul 0,938, score 0,88). La licencia muse-spark-open y el hecho de que solo se declare inglés limitan su adopción fuera de ese ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 (modelo base kroonen-ai/kai-decider-31b-gemma4) |
| Parametros totales | 30.697.345.280 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afina, tamaño de grupo 64 (MLX); existe conversión MLX 8 bits y GGUF en repositorios hermanos |
| Idiomas soportados | en (inglés) |
| Licencia | muse-spark-open (other) |
| Formato de pesos | safetensors (MLX), librería mlx |
| Pipeline | text-classification |
| Tamaño del repositorio | 17,3 GB |
| Modelo base | kroonen-ai/kai-decider-31b-gemma4 |
| Relación con el base | quantized |
| Commit de conversión | mlx-lm 3c5fda5 |
| Temperaturas de calibración | choice 1,02; noul 0,938; score 0,88 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base kroonen-ai/kai-decider-31b-gemma4, un transformer Gemma 4 de aproximadamente 30,7 mil millones de parámetros. La conversión a MLX no altera la topología: solo transforma los pesos a un formato compatible con Apple Silicon y los cuantiza a 4 bits con cuantización afina y tamaño de grupo 64, lo que reduce el repositorio a 17,3 GB. La particularidad funcional es que el modelo no genera texto libre, sino que se evalúa la distribución del siguiente token sobre los identificadores de token de las etiquetas de cada opción; el repositorio incluye decision.json y decision_template.jinja, que construyen las peticiones y calibran las probabilidades con temperaturas específicas por tipo de pregunta.

Sobre el entrenamiento, la model card remite explícitamente a la del modelo base y no aporta detalles propios de número de tokens, composición del dataset ni si hubo RLHF o DPO. Sí documenta con rigor la exposición a benchmarks: antes del entrenamiento se comprobó cada fila de entrenamiento contra todos los ítems de los benchmarks públicos declarados (Typed Decisions, OpenDecisions, JevBench en sus niveles públicos, DecisionPivot, BEV y toda la suite pública Decision Index edición 0.3), mediante hash exacto, MinHash de near-duplicates con 5-gramas de caracteres y umbral 0,7, y cualquier secuencia compartida de 13 palabras. Se descartaron 45.385 filas, contabilizadas por fuente en el lock del dataset. Persiste solapamiento a nivel de fuente: la mezcla de entrenamiento contiene otros ejemplos de datasets públicos de los que se construyen esos benchmarks, como ARC, Aegis 2.0, Amazon ESCI, Amazon reviews, BANKING77 y CLINC150, entre otros.

## Capacidades

- Evaluación de decisiones tipadas: responde preguntas de tipo choice (probabilidad por criterio), noul (probabilidad de verdadero) y score (probabilidad por nivel y valor esperado).
- Lectura de estados estructurados: procesa estados en formato JSON con campos anidados, como facturas con proveedor, importe, estado de pago y fecha de vencimiento.
- Probabilidades calibradas: aplica temperaturas por tipo de pregunta definidas en decision.json para ajustar la confianza de las respuestas.
- Integración con transformers.decision: utiliza DecisionConfig, label_token_ids y process_scores del ecosistema transformers para construir peticiones e interpretar respuestas.
- Inferencia en Apple Silicon mediante mlx-lm, con forward pass directo sobre los logits de las etiquetas.
- No se declaran capacidades de generación de texto libre, código, matemáticas, visión, tool calling, agentes ni audio en la información disponible.
- Multilingüe: solo inglés declarado.

## Casos de uso

- Clasificación de estado de facturas en un flujo de cuentas por pagar: el modelo recibe el estado JSON de la factura (proveedor, total, pagado, vencimiento) y devuelve la probabilidad de cada estado (pagada, vencida, borrador) junto con una alerta booleana y una puntuación de urgencia, tal como muestra el ejemplo de la model card.
- Enrutamiento de tickets de soporte: con preguntas de tipo choice sobre criterios de categoría e intención, se obtiene una distribución de probabilidad que permite dirigir cada ticket al equipo adecuado y priorizar según la puntuación de urgencia.
- Triaje de alertas operativas: la pregunta noul devuelve la probabilidad de que sea necesario alertar a un equipo humano, lo que permite fijar umbrales de escalado calibrados en lugar de depender de reglas fijas.
- Puntuación de riesgo en procesos de revisión: la pregunta score con niveles ordenados (por ejemplo, puede esperar, esta semana, hoy, ahora) proporciona un valor esperado que ordena la cola de revisión de forma numérica.
- Validación de decisiones en pipelines automatizados: al devolver probabilidades en lugar de texto libre, la salida es directamente parseable y apta para integrarse en sistemas de decisión existentes sin postprocesado de lenguaje natural.
- Evaluación comparativa de modelos de decisión: sirve como referencia cuantizada para reproducir los resultados del modelo bf16 en entornos con recursos limitados, comparando la coincidencia de opción superior y la brecha media de probabilidad documentadas por el autor.

## Benchmarks y rendimiento

La model card no publica resultados absolutos de benchmarks del modelo, pero sí una comparación de fidelidad de la cuantización frente al modelo bf16 original, evaluada con mlx-lm sobre el backend CUDA de MLX (MLX 0.32.5, una RTX PRO 6000), no en Apple Silicon:

| Benchmark | Preguntas | Coincidencia en opción superior | Brecha media de probabilidad | Precisión 4-bit | Precisión bf16 |
|---|---|---|---|---|---|
| OpenDecisions | 40 | 100 % | 0,010 | no disponible | no disponible |
| JevBench | 40 | 100 % | 0,012 | no disponible | no disponible |
| Typed Decisions | 200 | 94,0 % | 0,064 (máxima 0,37) | 0,670 | 0,675 |

No se han publicado resultados de benchmarks absolutos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 17,3 GB en 4 bits, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM, más overhead de activaciones y contexto; una estimación prudente ronda los 20-24 GB.
- GPU recomendadas: el modelo está pensado para Apple Silicon con memoria unificada suficiente (configuraciones de 24 GB o más). El autor lo validó en una RTX PRO 6000 mediante el backend CUDA de MLX, no en Apple Silicon.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más de VRAM (por ejemplo, RTX 4090) usando MLX con backend CUDA, y en Mac con memoria unificada de 24 GB o superior.
- Opciones de despliegue: mlx-lm (commit 3c5fda5 o posterior), transformers >= 5.26 con el módulo transformers.decision, y torch. Existen formatos alternativos: GGUF para Ollama y llama.cpp en rob-x-ai/kai-decider-31b-gemma4-GGUF, y MLX 8 bits en rob-x-ai/kai-decider-31b-gemma4-MLX-8bit.
- Latencia y throughput: no disponibles en la información proporcionada. El autor advierte que ningún servidor MLX responde a peticiones de decisión, por lo que el forward pass debe ejecutarse manualmente en mlx-lm.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kai-decider-31b-gemma4-MLX-4bit (este) | 30,7 B | no disponible | safetensors MLX 4 bits | muse-spark-open | Hugging Face, 0 descargas |
| kroonen-ai/kai-decider-31b-gemma4 (base) | 30,7 B | no disponible | safetensors bf16 | no disponible en la información | Hugging Face |
| rob-x-ai/kai-decider-31b-gemma4-MLX-8bit | 30,7 B | no disponible | safetensors MLX 8 bits | muse-spark-open | Hugging Face |
| rob-x-ai/kai-decider-31b-gemma4-GGUF | 30,7 B | no disponible | GGUF | muse-spark-open | Hugging Face |

No se dispone de datos de rendimiento de modelos comparables de otras familias en la información proporcionada; la comparación se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Solo admite inglés; no se declaran otros idiomas.
- No es un modelo generativo: no produce texto libre ni código, y su uso requiere el código de decisión de transformers y los ficheros decision.json y decision_template.jinja del repositorio.
- La validación de la cuantización se realizó en el backend CUDA de MLX sobre una RTX PRO 6000, no en Apple Silicon, por lo que el comportamiento en Mac no está verificado por el autor.
- En Typed Decisions la coincidencia con el bf16 es del 94,0 %, con una brecha máxima de probabilidad de 0,37, lo que implica divergencias puntuales en la confianza de las respuestas.
- Persiste solapamiento a nivel de fuente con datasets públicos usados por los benchmarks (ARC, Aegis 2.0, Amazon ESCI, Amazon reviews, BANKING77, CLINC150, entre otros), aunque no haya ítems exactos de benchmark en el entrenamiento.
- Licencia muse-spark-open: es necesario revisar el fichero LICENSE-MUSE-SPARK-OPEN.md antes de cualquier uso comercial, ya que no es una licencia estándar.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al tratarse de un modelo de clasificación probabilística, el riesgo se manifiesta como calibración deficiente en estados o preguntas fuera de distribución.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema muy reducido, sin soporte comunitario verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-MLX-4bit
- Modelo base: https://huggingface.co/kroonen-ai/kai-decider-31b-gemma4
- Conversión GGUF: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-GGUF
- Conversión MLX 8 bits: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-MLX-8bit
- Licencia muse-spark-open: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-MLX-4bit/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Repositorio mlx-lm (commit de conversión): https://github.com/ml-explore/mlx-lm
