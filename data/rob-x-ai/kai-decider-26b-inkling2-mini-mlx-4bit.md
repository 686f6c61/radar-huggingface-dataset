# rob-x-ai/kai-decider-26b-inkling2-mini-MLX-4bit

## Resumen

kai-decider-26b-inkling2-mini es un modelo de decisión de 26.388.559.360 parámetros (26,4 mil millones) desarrollado por kroonen-ai y distribuido en formato MLX 4-bit por rob-x-ai. No es un generador de texto al uso: lee un estado (por ejemplo, un JSON con datos de negocio) y un conjunto de preguntas tipadas (`choice`, `noul`, `score`), y devuelve una probabilidad calibrada para cada opción, leída directamente de la distribución del siguiente token sobre las etiquetas de las opciones. Está pensado para integrarse en sistemas de decisión automatizados, no para conversación abierta.

El checkpoint aquí descrito es una conversión a MLX (Apple silicon) del modelo base bf16 `kroonen-ai/kai-decider-26b-inkling2-mini`, cuantizada a 4 bits afines con grupo de 64, lo que reduce el peso a 15,4 GB. La conversión se hizo con mlx-lm en el commit `de9a97b`, a partir de un pull request no fusionado (#2086) que añade soporte para la arquitectura Inkling 2. Requiere esa versión concreta de mlx-lm y transformers >= 5.26 con el módulo `transformers.decision`.

Es relevante ahora porque propone un paradigma distinto al de los LLM generativos: en lugar de pedir al modelo que escriba una respuesta, se extraen probabilidades calibradas de opciones cerradas, lo que facilita la integración en pipelines deterministas y auditables. La licencia es `muse-spark-open` (no estándar, con posibles restricciones de uso comercial que deben revisarse).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Inkling 2 (arquitectura propietaria del modelo base; detalles no disponibles) |
| Parámetros totales | 26.388.559.360 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit afín, group size 64 (este repo); 8-bit MLX y GGUF en repos hermanos |
| Idiomas soportados | en (inglés) |
| Licencia | muse-spark-open (licencia "other", ver enlace) |
| Formato de pesos | safetensors (MLX), 15,4 GB |

## Arquitectura y entrenamiento

El modelo base es Inkling 2, una arquitectura propietaria sobre la que no se publican detalles en la información disponible (no se especifica si es transformer denso, MoE o híbrido). El checkpoint aquí descrito es una conversión de pesos bf16 a MLX 4-bit; los expertos del modelo base están en bf16, y la conversión requirió ajustar una línea del cargador del pull request #2086 (que asumía pesos NVFP4 empaquetados) para limitar la vista a tensores uint8.

Sobre el entrenamiento del modelo base no hay datos en la información proporcionada: no se indica número de tokens, composición del dataset, ni si hubo RLHF/DPO. La model card sí documenta un esfuerzo de descontaminación: antes del entrenamiento, cada fila se comparó contra todos los ítems de los benchmarks públicos reportados (Typed Decisions, OpenDecisions, JevBench, DecisionPivot, BEV y la suite Decision Index 0.3) mediante hash exacto, MinHash de 5-gramas con umbral 0,7 y coincidencia de runs de 13 palabras, eliminando 45.385 filas. La calibración de probabilidades se hace con temperaturas por tipo en `decision.json` (`choice` 0,979, `noul` 0,882, `score` 1,07).

## Capacidades

- Clasificación de decisión tipada: responde preguntas `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel y valor esperado).
- Lectura de estado estructurado: procesa un estado (por ejemplo, JSON) junto con preguntas e instrucciones.
- Salida probabilística calibrada, apta para umbrales y lógica de negocio.
- Integración con el pipeline `decision` de transformers (`DecisionConfig`, `label_token_ids`, `process_scores`).
- Ejecución en Apple silicon vía MLX (y verificada en backend CUDA de MLX).
- No soporta generación de texto libre, tool calling, agentes ni multimodalidad según la información disponible.
- Solo inglés.

## Casos de uso

- Automatización de cuentas por pagar: dado un estado de factura (proveedor, importe, vencimiento, pagado), el modelo devuelve la probabilidad de que esté pagada, vencida o en borrador, y la urgencia esperada, como en el ejemplo de la model card.
- Triaje de alertas financieras: usar la salida `noul` ("¿debe avisarse a finanzas?") con un umbral calibrado para enrutar casos a revisión humana.
- Scoring de riesgo en flujos de aprobación: preguntas `score` con niveles ("puede esperar", "esta semana", "hoy", "ahora") y valor esperado para priorizar colas.
- Moderación o clasificación de contenido con criterios cerrados: definir criterios como etiquetas `choice` y usar las probabilidades para decidir.
- Enrutamiento de tickets de soporte: clasificar el estado de una incidencia y su urgencia a partir de un JSON de estado.
- Evaluación de elegibilidad en procesos internos: preguntas booleanas (`noul`) sobre condiciones documentadas en un estado estructurado.
- Prototipado local en Mac: al ser MLX 4-bit (15,4 GB), permite probar el modelo en hardware Apple sin GPU dedicada.

## Benchmarks y rendimiento

Resultados reportados en la model card (comparación de la conversión MLX 4-bit contra el modelo bf16 en transformers, mismas preguntas):

| Benchmark | Preguntas | Coincidencia opción top | Brecha media de probabilidad |
|---|---|---|---|
| OpenDecisions | 40 | 100% | 0,010 |
| JevBench | 40 | 100% | 0,020 |
| Typed Decisions | 200 | 85,0% | 0,096 (máx. 0,41) |

Precisión en Typed Decisions: 0,635 (MLX 4-bit) frente a 0,655 (bf16). Puntuación de decisión del modelo bf16 en el conjunto de test reservado: 81,79, frente a 73,56 de su modelo base. No se publican en esta información resultados de MMLU, HumanEval, GSM8K ni benchmarks generativos, lógicos para un modelo de clasificación de decisión.

## Requisitos de hardware

- VRAM/peso: 15,4 GB para el checkpoint 4-bit MLX; el bf16 original ocupa bastante más (no disponible el dato exacto).
- Verificado en una RTX PRO 6000 con el backend CUDA de MLX 0.32.5; el destino principal es Apple silicon.
- En Apple silicon, 16 GB de memoria unificada es el mínimo ajustado para el 4-bit; 24 GB o más recomendable.
- Despliegue: mlx-lm en el commit `de9a97b` (pull request #2086, no fusionado) más transformers >= 5.26. No hay servidor MLX que atienda peticiones de decisión: hay que ejecutar el forward pass a mano como en el ejemplo de la model card.
- Alternativas de despliegue: GGUF para Ollama/llama.cpp (`rob-x-ai/kai-decider-26b-inkling2-mini-GGUF`) y MLX 8-bit (`rob-x-ai/kai-decider-26b-inkling2-mini-MLX-8bit`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kai-decider-26b-inkling2-mini (bf16) | 26,4 B | no disponible | safetensors | muse-spark-open | Referencia de calidad; puntuación de decisión 81,79 |
| kai-decider-26b-inkling2-mini MLX 8-bit | 26,4 B | no disponible | safetensors (MLX) | muse-spark-open | Más precisión, más memoria |
| kai-decider-26b-inkling2-mini GGUF | 26,4 B | no disponible | GGUF | muse-spark-open | Para Ollama/llama.cpp |
| Modelos de clasificación tipo BERT | 0,1-0,3 B | 512 tokens típicamente | safetensors | variable | No comparables en paradigma de decisión tipada |

No se dispone de información sobre modelos de decisión comparables de otros autores.

## Limitaciones y advertencias

- Solo inglés; no hay soporte multilingüe documentado.
- No es un modelo generativo: no produce texto libre ni responde preguntas abiertas.
- La conversión 4-bit degrada ligeramente la precisión (0,635 frente a 0,655 en Typed Decisions) y la coincidencia con bf16 cae al 85% en ese conjunto.
- Requiere una versión no fusionada de mlx-lm (PR #2086) y transformers >= 5.26; la API puede cambiar.
- No hay servidor MLX que atienda peticiones de decisión; la integración es manual.
- Licencia `muse-spark-open`: revisar el texto completo antes de uso comercial; no es una licencia OSI estándar.
- Riesgo de alucinación inherente a modelos de lenguaje, aunque mitigado por la salida restringida a opciones cerradas.
- No se documentan sesgos específicos en la información disponible.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-MLX-4bit
- Modelo base bf16: https://huggingface.co/kroonen-ai/kai-decider-26b-inkling2-mini
- Versión GGUF: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-GGUF
- Versión MLX 8-bit: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-MLX-8bit
- Licencia: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-MLX-4bit/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Pull request de mlx-lm con soporte Inkling 2: https://github.com/ml-explore/mlx-lm/pull/2086
