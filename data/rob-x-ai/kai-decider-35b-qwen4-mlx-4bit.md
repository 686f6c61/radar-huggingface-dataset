# rob-x-ai/kai-decider-35b-qwen4-MLX-4bit

## Resumen

kai-decider-35b-qwen4-MLX-4bit es una conversión a formato MLX con cuantización de 4 bits del modelo kroonen-ai/kai-decider-35b-qwen4, un modelo de decisión basado en la arquitectura Qwen4 MoE. Lo publica el usuario rob-x-ai y está pensado para ejecutarse en Apple silicon mediante mlx-lm. A diferencia de un modelo generativo al uso, no produce texto libre: dado un estado y un conjunto de preguntas tipadas (elección, booleano y puntuación), devuelve una probabilidad para cada opción leyendo la distribución del siguiente token sobre las etiquetas de cada opción.

El modelo resuelve el problema de tomar decisiones estructuradas y calibradas sobre datos de negocio (por ejemplo, clasificar una factura como pagada, vencida o borrador), devolviendo probabilidades en lugar de respuestas categóricas. Es relevante porque ofrece una interfaz tipada y calibrada para tareas de decisión, algo poco habitual en modelos de lenguaje, y porque su conversión a 4 bits permite desplegarlo en hardware de consumo con un peso de repositorio de 31,3 GB.

La arquitectura es Qwen4 MoE (mezcla de expertos) con 55.518.000.128 parámetros totales según los safetensors. La conversión se realizó con mlx-lm en un commit que añade soporte para Qwen4 MoE y que aún no está fusionado en la rama principal. La licencia es muse-spark-open, una licencia personalizada que no es de código abierto estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mezcla de expertos), transformer con expertos |
| Parámetros totales | 55.518.000.128 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits afín, group size 64 (MLX); existe también conversión de 8 bits y GGUF |
| Idiomas soportados | inglés (en) |
| Licencia | muse-spark-open (licencia personalizada, no estándar) |
| Formato de pesos | safetensors (MLX), 4 bits; también disponible bf16 y GGUF |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Qwen4 MoE, según la etiqueta `qwen4_moe` y el soporte añadido en el pull request #2140 de mlx-lm. La conversión a MLX se hizo con cuantización afín de 4 bits y group size 64, generando un repositorio de 31,3 GB. El modelo está diseñado como modelo de decisión: procesa un estado y preguntas tipadas (`choice`, `noul`, `score`) y extrae las probabilidades de cada opción a partir de los logits del token anterior a cada marca de etiqueta en la secuencia.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) se remiten en la model card al modelo base kroonen-ai/kai-decider-35b-qwen4, que no se detalla en la información disponible. La model card sí documenta un proceso riguroso de descontaminación: antes del entrenamiento se comprobó cada fila de entrenamiento contra todos los ítems de los benchmarks públicos (Typed Decisions, OpenDecisions, JevBench, DecisionPivot, BEV y la suite Decision Index 0.3) mediante hash exacto, MinHash de near-duplicates (5-gramas de caracteres, umbral 0,7) y coincidencia de secuencias de 13 palabras, descartando 45.385 filas. Persiste solapamiento a nivel de fuente con datasets públicos como ARC o Aegis 2.0. Las probabilidades se calibran con temperaturas por tipo en `decision.json` (choice 0,973; noul 1; score 0,91).

## Capacidades

- Clasificación y decisión estructurada: devuelve probabilidad por opción para preguntas de tipo `choice`, `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel y valor esperado).
- Salida calibrada con temperaturas específicas por tipo de pregunta.
- Procesamiento de estados estructurados (por ejemplo, objetos JSON con campos de negocio).
- Interfaz de pipeline `decision` compatible con transformers (>=5.26) y con mlx-lm.
- Capacidad de evaluar múltiples preguntas sobre un mismo estado en una sola pasada.
- Soporte multilingüe: limitado al inglés según la model card.
- No es un modelo generativo de texto libre; su función es la clasificación y decisión.

## Casos de uso

- Clasificación de facturas y cuentas por cobrar: dado un estado con proveedor, importe, estado de pago y fecha de vencimiento, el modelo devuelve la probabilidad de que la factura esté pagada, vencida o en borrador, y la urgencia de alertar a finanzas. Es adecuado por su interfaz tipada y sus probabilidades calibradas.
- Triaje de alertas operativas: con un estado que describa un incidente, el modelo puntúa la urgencia en niveles (puede esperar, esta semana, hoy, ahora) y decide si escalar, apoyándose en la salida `score` con valor esperado.
- Enrutamiento de tickets de soporte: usando preguntas `choice` sobre categorías de incidencia, se obtiene la distribución de probabilidad por categoría para asignar el ticket al equipo correcto con umbral de confianza.
- Evaluación de riesgo en onboarding de clientes: con un estado con datos del cliente, el modelo responde preguntas booleanas (`noul`) sobre si requiere revisión manual o si cumple criterios de riesgo.
- Control de calidad en pipelines de datos: clasificar registros como válidos, dudosos o inválidos y priorizar la revisión humana según la probabilidad de cada clase.
- Decisión en agentes automatizados: integrar el modelo como módulo de decisión que, dado el estado del entorno, elija la siguiente acción entre un conjunto de opciones tipadas con probabilidades asociadas.
- Moderación de contenido estructurada: preguntas `noul` sobre si un texto cumple políticas concretas, con probabilidad de verdadero como señal para revisión.

## Benchmarks y rendimiento

La model card reporta comparaciones de la conversión 4 bits frente a los resultados de evaluación del modelo bf16 en transformers, con las mismas preguntas:

| Benchmark | Preguntas | Coincidencia en opción top | Brecha media de probabilidad | Precisión 4 bits vs bf16 |
|---|---|---|---|---|
| OpenDecisions | 40 | 100% | 0,019 | no disponible |
| JevBench | 40 | 100% | 0,025 | no disponible |
| Typed Decisions | 200 | 75,0% | 0,190 (máx. 0,67) | 0,590 vs 0,665 |

La model card indica que la pérdida es la mayor entre las conversiones MLX de KAI Decider y recomienda la conversión de 8 bits para decisiones tipadas (coincidencia del 88,0%, precisión 0,620). No se han publicado resultados de benchmarks del modelo base en la información disponible más allá de estas comparaciones de fidelidad de la cuantización.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 31,3 GB en 4 bits; la inferencia requiere al menos esa cantidad de memoria unificada o VRAM, más overhead.
- GPU recomendadas: la model card reporta pruebas en una RTX PRO 6000 con el backend CUDA de MLX (MLX 0.32.5), no en Apple silicon.
- Cabe en GPU de consumo de gama alta con 32 GB o más de memoria (por ejemplo, RTX 5090) y en Apple silicon con memoria unificada de 32 GB o superior.
- Opciones de despliegue: mlx-lm (commit específico 7b35ab5, no fusionado), con transformers >=5.26 para el código de decisión; también existen formatos GGUF para Ollama y llama.cpp y una conversión MLX de 8 bits.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kai-decider-35b-qwen4-MLX-4bit (este) | 55.518.000.128 | no disponible | MLX 4 bits | muse-spark-open | Hugging Face |
| kai-decider-35b-qwen4-MLX-8bit | no disponible | no disponible | MLX 8 bits | muse-spark-open | Hugging Face |
| kai-decider-35b-qwen4 (bf16) | no disponible | no disponible | safetensors bf16 | muse-spark-open | Hugging Face |
| kai-decider-35b-qwen4-GGUF | no disponible | no disponible | GGUF | muse-spark-open | Hugging Face |

No se dispone de modelos comparables de otras familias en la información proporcionada; las alternativas listadas son variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantización a 4 bits degrada la fidelidad en decisiones tipadas: 75,0% de coincidencia con bf16 y precisión de 0,590 frente a 0,665; se recomienda la versión de 8 bits para ese caso de uso.
- El modelo solo soporta inglés según la model card.
- Requiere un commit no fusionado de mlx-lm (pull request #2140) para cargar la arquitectura Qwen4 MoE; la estabilidad de esa dependencia no está garantizada.
- No hay servidor MLX que responda a peticiones de decisión; es necesario ejecutar el forward pass manualmente y combinar con el código de decisión de transformers.
- Licencia muse-spark-open personalizada: es necesario revisar los términos antes de cualquier uso comercial; no es una licencia de código abierto estándar.
- Riesgo de alucinación y sesgos: no documentado en la información disponible, aunque al ser un modelo de clasificación el riesgo se manifiesta como probabilidades mal calibradas en dominios alejados del entrenamiento.
- Solapamiento a nivel de fuente con datasets públicos de los benchmarks (ARC, Aegis 2.0, entre otros), lo que puede inflar ligeramente las métricas reportadas.
- Longitud de contexto y parámetros activos no disponibles, lo que dificulta planificar despliegues con estados muy extensos.
- El modelo está verificado en el backend CUDA de MLX, no en Apple silicon, pese a estar orientado a ese hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-MLX-4bit
- Modelo base: https://huggingface.co/kroonen-ai/kai-decider-35b-qwen4
- Conversión GGUF: https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-GGUF
- Conversión MLX 8 bits: https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-MLX-8bit
- Licencia muse-spark-open: https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-MLX-4bit/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Pull request de mlx-lm con soporte Qwen4 MoE: https://github.com/ml-explore/mlx-lm/pull/2140
