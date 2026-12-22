# SZLHOLDINGS/a11oy-code-r1-candidate

## Resumen

`SZLHOLDINGS/a11oy-code-r1-candidate` es un adaptador PEFT (LoRA) publicado por SZL Holdings sobre el modelo base `Qwen/Qwen2.5-Coder-3B-Instruct`. No es un modelo completo, sino un conjunto de pesos de adaptador que se carga sobre el modelo base de 3 000 millones de parámetros de Qwen para ajustar su comportamiento hacia la línea de producto «a11oy-code» de la organización. El repositorio ocupa 0,3 GB, lo que confirma que se trata únicamente del adaptador y no de los pesos completos.

El modelo se presenta como candidato de línea de producto («r1-candidate») con recibos de entrenamiento y evaluación publicados en el propio repositorio. Según la model card, el adaptador se entrenó sobre el conjunto `SZLHOLDINGS/a11oy-code-sft-v1`, compuesto por 2 658 pares de instrucción y respuesta procedentes de fuentes internas de la organización y de su «doctrina». La model card incluye un nombre de visualización en quechua, «Siq'iq», que es solo de exhibición y no altera el identificador del repositorio.

Su relevancia es limitada y de nicho: se trata de un adaptador de investigación con 259 descargas y cero «likes» en el momento de la consulta, sin resultados de benchmarks estándar publicados (MMLU, HumanEval, GSM8K) y con una licencia heredada del modelo base que restringe el uso comercial. Es útil como ejemplo de adaptador LoRA sobre un modelo de código de 3B, pero no como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only Qwen2.5-Coder-3B-Instruct |
| Parametros totales | No disponible (el adaptador ocupa 0,3 GB; el modelo base tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-3B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | `qwen-research` (licencia de investigacion de Qwen, heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen2.5-Coder-3B-Instruct |
| Relacion con el base | adapter |
| Tamano del repositorio | 0,3 GB |
| Fecha de creacion | 2026-11-10 |
| Ultima actualizacion | 2026-12-21 |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de tipo LoRA que se aplica sobre `Qwen/Qwen2.5-Coder-3B-Instruct`, un transformer decoder-only de 3 000 millones de parámetros especializado en código. La model card no detalla el rango del adaptador, los módulos objetivo ni los hiperparámetros de entrenamiento (tasa de aprendizaje, épocas, tamaño de lote). Tampoco se especifica si hubo fases de RLHF, DPO o ajuste supervisado adicional más allá del SFT declarado.

Según los recibos enlazados en la propia model card, el entrenamiento se realizó sobre el conjunto `SZLHOLDINGS/a11oy-code-sft-v1`, con 2 658 pares de instrucción y respuesta («estate source + doctrine»). El repositorio incluye `receipts/training_receipt.json` y `training_report.json`, pero los valores numéricos de pérdida, pasos o duración no se han reproducido en la información disponible. La model card etiqueta el estado como «MEASURED» y publica recibos de evaluación con una puntuación de 3/6 en dos baterías internas (`eval_battery.json` y `estate-battery-a11oy-code-r1-candidate.json`), aunque no se describe qué mide cada una de las seis pruebas ni cómo se puntúan.

## Capacidades

- Generación de texto y código en el dominio de programación, heredada del modelo base Qwen2.5-Coder-3B-Instruct.
- Conversación multi-turno en formato `conversational`, según el pipeline declarado.
- Ajuste específico hacia el estilo y las convenciones de la «doctrina» interna de SZL Holdings, según la model card.
- Capacidad de razonamiento y matemáticas: no documentada para este adaptador.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas aparece vacío en los metadatos).
- Modo de razonamiento explícito (etiquetas think): no documentado.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Evaluación de adaptadores LoRA sobre modelos de código: el repositorio sirve como ejemplo reproducible de cómo se estructura un adaptador PEFT con recibos de entrenamiento y evaluación, útil para investigadores que quieran auditar el flujo de trabajo de SZL Holdings.
- Experimentación académica con ajuste fino de modelos de 3B: al cargarse sobre `Qwen/Qwen2.5-Coder-3B-Instruct`, el adaptador permite comparar el comportamiento del base frente al ajustado en tareas de generación de código, siempre dentro del ámbito de la licencia `qwen-research`.
- Prototipado interno de asistentes de código en un entorno de investigación: el modelo puede generar fragmentos de código y mantener conversaciones multi-turno, aunque sin garantías de calidad de producción al no haber benchmarks públicos.
- Reproducción de la batería de evaluación interna: los recibos `eval_battery.json` y `estate-battery-a11oy-code-r1-candidate.json` permiten a terceros replicar las seis pruebas internas y verificar la puntuación 3/6 declarada.
- Estudio de sesgos y comportamiento de adaptadores de bajo rango: el tamaño reducido del adaptador (0,3 GB) facilita analizar qué cambia exactamente respecto al modelo base en un conjunto controlado de 2 658 pares.
- Integración en pipelines de investigación con vLLM o llama.cpp (previa fusión del adaptador con el base): útil para medir latencia y throughput de un modelo de 3B ajustado en hardware consumer, aunque no hay datos publicados de rendimiento.

## Benchmarks y rendimiento

La model card publica únicamente resultados de baterías internas de SZL Holdings, no de benchmarks estándar:

| Bateria | Puntuacion | Estado | Conjunto de curriculum |
|---|---|---|---|
| `eval_battery.json` | 3/6 | MEASURED | SZLHOLDINGS/a11oy-code-sft-v1 |
| `estate-battery-a11oy-code-r1-candidate.json` | 3/6 | MEASURED | - |
| `mass-battery-a11oy_code_r1_trained.json` | 3/6 | MEASURED | SZLHOLDINGS/a11oy-code-sft-v1 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible. Tampoco se describe qué mide cada una de las seis pruebas de la batería interna ni cómo se calcula la puntuación 3/6.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el modelo base Qwen2.5-Coder-3B-Instruct en precisión FP16 requiere aproximadamente 6-7 GB de VRAM; en cuantización de 4 bits, alrededor de 2-3 GB. El adaptador añade una sobrecarga mínima (0,3 GB).
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo base, cabría en GPUs consumer como RTX 3060 12 GB, RTX 4070 o RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: previsiblemente sí, dado que el modelo base es de 3B, aunque no hay confirmación en la documentación.
- Opciones de despliegue: no documentadas para este adaptador. Al ser PEFT, requeriría cargarse sobre el base con la librería `peft`; para vLLM, llama.cpp u Ollama sería necesario fusionar el adaptador con el modelo base previamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZLHOLDINGS/a11oy-code-r1-candidate | Adaptador sobre 3B | No disponible | qwen-research | Hugging Face (259 descargas) | Adaptador PEFT, sin benchmarks estándar |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3B | No disponible en esta ficha | qwen-research | Hugging Face | Modelo base; benchmarks públicos en su model card |
| Adaptadores LoRA comparables sobre Qwen2.5-Coder-3B | Variable | Heredado del base | Depende del autor | Hugging Face | No se han identificado alternativas concretas en la información proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría (adaptadores LoRA sobre modelos de código de 3B), ya que no se han publicado benchmarks estándar del adaptador.

## Limitaciones y advertencias

- Licencia `qwen-research`: restringe el uso comercial. Cualquier despliegue en producción requeriría revisar los términos de la licencia de Qwen2.5-Coder-3B-Instruct enlazada en la model card.
- Ausencia de benchmarks estándar: no hay resultados de MMLU, HumanEval ni GSM8K, por lo que no es posible evaluar su calidad frente a alternativas.
- Batería interna opaca: la puntuación 3/6 en las baterías de SZL Holdings no se acompaña de descripción de las pruebas ni de metodología, lo que limita su interpretabilidad.
- Idioma no especificado: el campo de idiomas está vacío en los metadatos; no se puede asumir soporte multilingüe más allá del que herede del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible; como cualquier modelo de 3B, es previsible que tenga tasas de alucinación superiores a modelos de mayor tamaño.
- Sesgos conocidos: no documentados en la model card.
- Conjunto de entrenamiento pequeño: 2 658 pares de instrucción y respuesta es un volumen reducido, lo que puede provocar sobreajuste a la «doctrina» interna de SZL Holdings y degradar el rendimiento fuera de ese dominio.
- Estado de candidato: la propia model card lo etiqueta como «r1-candidate» y «hedge keep», lo que indica que no es una versión estable ni promocionada a producción.
- Dependencia del modelo base: el adaptador no funciona de forma autónoma; requiere cargar `Qwen/Qwen2.5-Coder-3B-Instruct` y la librería `peft`.
- Fechas futuras en los metadatos: el repositorio muestra fechas de creación (2026-11-10) y auditoría (2026-12-21) posteriores a la fecha habitual de consulta, lo que conviene verificar antes de confiar en los recibos.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/SZLHOLDINGS/a11oy-code-r1-candidate
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Organizacion SZL Holdings en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub de SZL Holdings: https://github.com/szl-holdings
- Recibo de evaluacion: https://huggingface.co/SZLHOLDINGS/a11oy-code-r1-candidate/blob/main/receipts/eval_battery.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/a11oy-code-r1-candidate/blob/main/receipts/training_receipt.json
- Informe de entrenamiento: https://huggingface.co/SZLHOLDINGS/a11oy-code-r1-candidate/blob/main/training_report.json
- Bateria de evaluacion del estate: https://huggingface.co/datasets/SZLHOLDINGS/frontier-54-runs/blob/main/benchmark/estate-battery-a11oy-code-r1-candidate.json
- Bateria masiva de evaluacion: https://huggingface.co/datasets/SZLHOLDINGS/frontier-54-runs/blob/main/benchmark/mass-battery-a11oy_code_r1_trained.json
