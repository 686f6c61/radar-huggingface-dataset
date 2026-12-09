# rob-x-ai/kai-decider-30b-glimmer-MLX-4bit

## Resumen

kai-decider-30b-glimmer MLX 4-bit es una conversión cuantizada a 4 bits del modelo de decisión kroonen-ai/kai-decider-30b-glimmer, realizada por rob-x-ai para su ejecución sobre Apple silicon mediante la librería MLX. No es un modelo generativo de propósito general: es un modelo de decisión que recibe un estado y un conjunto de preguntas tipadas (choice, noul y score) y devuelve una distribución de probabilidad sobre las etiquetas de cada opción, leída directamente de la distribución del siguiente token. El pipeline declarado es text-classification y el idioma soportado es únicamente inglés.

El modelo cuenta con 27.854.780.928 parámetros totales (aproximadamente 27,85 mil millones) y un repositorio de 15,7 GB tras la cuantización afín de 4 bits con tamaño de grupo 64, generada con mlx-lm en el commit 3c5fda5. La ficha del autor indica que la verificación se realizó con mlx-lm sobre el backend CUDA de MLX (MLX 0.32.5, una RTX PRO 6000), no sobre hardware Apple, comparando contra los resultados de evaluación del modelo bf16 en transformers con las mismas preguntas.

La relevancia de esta conversión es práctica: permite ejecutar un modelo de decisión de casi 28 mil millones de parámetros en formato MLX 4-bit, con paridad de decisiones frente al modelo bf16 en los conjuntos reportados (coincidencia total en OpenDecisions y JevBench, y 91,0% en 200 preguntas de Typed Decisions). Está publicada bajo la licencia muse-spark-open y se enmarca en la White Circle Halo Competition.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo de decisión; pesos convertidos a MLX) |
| Parametros totales | 27.854.780.928 (~27,85 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín, group size 64 (MLX); existe también conversión MLX 8-bit y GGUF en repositorios del mismo autor |
| Idiomas soportados | inglés (en) |
| Licencia | muse-spark-open (license: other) |
| Formato de pesos | safetensors (MLX), 15,7 GB en el repositorio |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza transformer y de su función como modelo de decisión. El funcionamiento descrito en la model card es el siguiente: el modelo lee un estado y preguntas tipadas (choice, noul, score), construye los prompts a partir de decision.json y decision_template.jinja, y extrae las probabilidades de las opciones desde la distribución del siguiente token en la posición previa a cada marca (mark). Las respuestas se calibran con temperaturas por tipo definidas en decision.json: choice 1.01, noul 0.856 y score 1.16. Una respuesta noul representa la probabilidad de verdadero; una choice, la probabilidad de cada criterio; y una score, la probabilidad de cada nivel junto con su valor esperado.

Sobre el entrenamiento, la model card remite explícitamente a la ficha del modelo base kroonen-ai/kai-decider-30b-glimmer y no aporta detalles propios sobre número de tokens, composición del dataset ni uso de RLHF o DPO. Sí se documenta con precisión el control de contaminación: antes del entrenamiento, cada fila de entrenamiento se comparó contra todos los elementos de los benchmarks públicos reportados (Typed Decisions, OpenDecisions, JevBench en sus niveles públicos, DecisionPivot, BEV y toda la suite pública Decision Index, edición 0.3), mediante hash exacto, MinHash de near-duplicates (5-gramas de caracteres, umbral 0,7) y cualquier secuencia compartida de 13 palabras. Se descartaron 45.385 filas. El autor advierte de que persiste solapamiento a nivel de fuente, ya que la mezcla de entrenamiento contiene otros ejemplos de datasets públicos sobre los que se construyen esos benchmarks (por ejemplo ARC, Aegis 2.0, Amazon ESCI, BANKING77 o CLINC150).

## Capacidades

- Clasificación y decisión estructurada: responde preguntas tipadas choice (probabilidad por criterio), noul (probabilidad de verdadero) y score (probabilidad por nivel y valor esperado).
- Lectura de estados estructurados, incluidos objetos JSON con campos de texto que se incorporan al prompt.
- Calibración por tipo de pregunta mediante temperaturas específicas definidas en la configuración.
- Extracción de probabilidades desde la distribución del siguiente token sobre las etiquetas de las opciones, no mediante generación libre de texto.
- Integración con transformers mediante DecisionConfig, prepare_inputs, label_token_ids y process_scores, y con mlx-lm para el forward pass.
- Soporte multilingüe: no disponible; el modelo declara únicamente inglés.
- Tool calling, function calling, agentes multi-paso, visión, audio o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Triaje de facturas y alertas financieras: el ejemplo de la model card evalúa un estado de factura (proveedor, importe, estado de pago, vencimiento) y devuelve la probabilidad de cada estado (pagada, vencida, borrador), la probabilidad de alertar a finanzas y una puntuación de urgencia con valor esperado. Encaja porque el modelo está diseñado exactamente para ese patrón estado-preguntas-respuesta probabilística.
- Enrutamiento de soporte e intención: el autor cita BANKING77 y CLINC150 como fuentes compartidas con el benchmark BEV de enrutamiento de soporte e intención, lo que hace plausible su uso para clasificar consultas entrantes en categorías con probabilidad asociada.
- Decisión con umbrales calibrados en pipelines automáticos: al devolver probabilidades calibradas por tipo, permite fijar umbrales de actuación (por ejemplo, alertar solo si la probabilidad de noul supera 0,8) en lugar de depender de texto generado.
- Evaluación de riesgo y puntuación ordinal: las preguntas de tipo score con niveles ordenados y valor esperado sirven para priorizar colas de trabajo (urgencia, severidad, criticidad) de forma numérica y comparable.
- Ejecución local en Apple silicon para prototipado: la conversión MLX 4-bit (15,7 GB) permite probar el modelo en equipos con memoria unificada suficiente sin depender de GPUs dedicadas, útil para experimentación y validación de flujos de decisión.
- Sustitución de reglas heurísticas en back office: para clasificar documentos o incidencias con criterios definidos por el equipo, el modelo acepta los criterios como etiquetas con descripción y devuelve su probabilidad, lo que facilita auditar por qué se tomó una decisión.
- Comparación de variantes de despliegue: al existir versiones bf16, GGUF (Ollama y llama.cpp), MLX 8-bit y MLX 4-bit, permite medir el impacto de la cuantización en la precisión de decisión antes de fijar una variante en producción.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la comparación de esta conversión 4-bit frente a los resultados de evaluación del modelo bf16 en transformers, con las mismas preguntas:

| Conjunto | Preguntas | Coincidencia en la opción superior | Brecha media de probabilidad | Precisión 4-bit vs bf16 |
|---|---|---|---|---|
| OpenDecisions | 40 | 100% | 0,012 | no disponible |
| JevBench | 40 | 100% | 0,009 | no disponible |
| Typed Decisions | 200 | 91,0% | 0,059 (máxima 0,32) | 0,605 vs 0,610 |

No se han publicado en la información disponible resultados absolutos de MMLU, HumanEval, GSM8K ni de otros benchmarks de propósito general para este modelo.

## Requisitos de hardware

- Memoria estimada: el repositorio ocupa 15,7 GB en 4 bits, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM, más overhead de ejecución; en la práctica, un equipo Apple silicon con 24 GB o más de memoria unificada es el mínimo razonable, y 32 GB ofrece margen.
- GPU recomendadas: la verificación del autor se hizo con una RTX PRO 6000 usando el backend CUDA de MLX; para la variante bf16 o 8-bit hacen falta GPUs con más memoria (A100 80 GB, H100, o varias RTX 4090/RTX PRO).
- GPU de consumo: la versión MLX 4-bit está pensada para Apple silicon; en GPUs consumer NVIDIA el camino natural es la variante GGUF publicada por el mismo autor para Ollama y llama.cpp.
- Opciones de despliegue: mlx-lm (commit 3c5fda5 o posterior) junto con transformers >= 5.26 y torch; GGUF para Ollama y llama.cpp; la variante MLX 8-bit como alternativa de mayor precisión.
- Latencia y throughput: no disponibles. La model card advierte de que no existe un servidor MLX que responda peticiones de decisión, por lo que el forward pass debe ejecutarse en mlx-lm y delegar la construcción de prompts y la lectura de respuestas al código de decisión de transformers.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| rob-x-ai/kai-decider-30b-glimmer-MLX-4bit | ~27,85 mil M | no disponible | MLX safetensors 4-bit (15,7 GB) | muse-spark-open | Conversión 4-bit para Apple silicon; paridad alta con bf16 en los conjuntos reportados |
| rob-x-ai/kai-decider-30b-glimmer-MLX-8bit | no disponible | no disponible | MLX 8-bit | muse-spark-open | Misma conversión en 8 bits, mayor precisión y mayor huella de memoria |
| rob-x-ai/kai-decider-30b-glimmer-GGUF | no disponible | no disponible | GGUF | muse-spark-open | Para Ollama y llama.cpp |
| kroonen-ai/kai-decider-30b-glimmer | ~27,85 mil M (según safetensors de esta conversión) | no disponible | safetensors bf16 | muse-spark-open | Modelo base de referencia; sirve como patrón de comparación de precisión |

No se dispone en la información proporcionada de comparaciones con modelos de decisión de otros autores ni de datos de rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de un solo idioma: solo inglés; no se declara soporte de castellano ni de otras lenguas.
- No es un modelo generativo: no produce texto libre, solo distribuciones de probabilidad sobre etiquetas definidas por el usuario; usarlo fuera de ese contrato requiere adaptar el código.
- Dependencia de la configuración: las temperaturas de calibración (choice 1.01, noul 0.856, score 1.16) están fijadas en decision.json; alterarlas cambia la calibración de las probabilidades.
- Sin servidor MLX de decisión: la model card indica que el forward pass debe hacerse en mlx-lm y el resto del proceso en transformers, lo que añade complejidad de integración y versiones pinned (mlx-lm en el commit 3c5fda5, transformers >= 5.26).
- Verificación no realizada en Apple silicon: las comprobaciones reportadas se hicieron sobre el backend CUDA de MLX con una RTX PRO 6000; el rendimiento y la paridad en hardware Apple no se documentan.
- Solapamiento de fuentes en entrenamiento: aunque se eliminaron 45.385 filas contaminantes por hash, MinHash y secuencias de 13 palabras, el autor reconoce solapamiento a nivel de fuente con datasets que alimentan los benchmarks (ARC, Aegis 2.0, Amazon ESCI, BANKING77, CLINC150, entre otros), lo que puede inflar ligeramente las métricas.
- Precisión limitada en Typed Decisions: 0,605 frente a 0,610 del bf16, con una coincidencia del 91,0% y una brecha máxima de probabilidad de 0,32, lo que indica que en una de cada diez preguntas la opción superior puede cambiar.
- Licencia muse-spark-open: es una licencia "other" con texto propio; es imprescindible revisar LICENSE-MUSE-SPARK-OPEN.md antes de cualquier uso comercial.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de calibración incorrecta cuando el estado de entrada queda fuera de la distribución de entrenamiento.
- Popularidad y soporte: el repositorio registra 0 descargas y 1 like en el momento de la consulta, por lo que la comunidad y el mantenimiento son mínimos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-MLX-4bit
- Modelo base: https://huggingface.co/kroonen-ai/kai-decider-30b-glimmer
- Conversión GGUF: https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-GGUF
- Conversión MLX 8-bit: https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-MLX-8bit
- Licencia muse-spark-open: https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-MLX-4bit/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Repositorio mlx-lm (commit de referencia 3c5fda5): https://github.com/ml-explore/mlx-lm
