# y3l/laya-ttc4900

## Resumen

`laya-ttc4900` es un modelo de clasificación de texto en turco desarrollado por el usuario y3l, obtenido mediante fine-tuning del modelo base `convaiinnovations/laya-multilingual` (322M parámetros) sobre el conjunto de datos `savasy/ttc4900`, compuesto por noticias en turco. Su tarea es asignar cada noticia a una de siete categorías: política, mundo, economía, cultura, salud, deportes y tecnología.

El modelo se enmarca en la familia Laya, que emplea un enfoque de "modelo de decisión" o "system-one": en lugar de generar texto libre, el modelo responde a preguntas estructuradas de tipo `choice` definidas en un fichero `questions.json`, devolviendo una etiqueta entre las opciones disponibles. Esta arquitectura está pensada para tareas de clasificación y enrutamiento con latencia baja y salida determinista.

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de fine-tuning de un modelo multilingüe pequeño para una tarea concreta de clasificación de noticias; por otro, el autor aplica calibración mediante temperature scaling, reportando mejoras en exactitud y en métricas de calibración sobre el mismo conjunto usado para calibrar, lo que exige leer los resultados con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de decisión Laya (system-one), basado en `convaiinnovations/laya-multilingual`; detalles internos de la arquitectura del modelo base no disponibles |
| Parámetros totales | 321.908.998 (según safetensors) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (repo en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de `convaiinnovations/laya-multilingual`, un modelo de 322M parámetros de la familia Laya orientado a decisión. Sobre él se aplica un fine-tuning supervisado para clasificación de noticias turcas en siete categorías, usando el dataset `savasy/ttc4900`. La interfaz de inferencia no es generativa libre, sino que consume una pregunta de tipo `choice` con las definiciones de categoría incluidas en `questions.json`, y devuelve la opción seleccionada.

Tras el fine-tuning se aplica una calibración de temperature scaling. Según el informe de entrenamiento del autor, sobre un segmento de calibración/validación de 400 ejemplos, la exactitud pasa del 68,25 % antes del entrenamiento al 88 % después de fine-tuning y calibración. En ese mismo segmento, el ECE baja de 0,0802 a 0,0392 y el Brier score de 0,4529 a 0,1908. El propio autor advierte que estas métricas se calculan sobre los mismos ejemplos usados para calibrar y no constituyen una evaluación en test independiente. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF/DPO.

## Capacidades

- Clasificación de texto en turco en siete categorías de noticias: política, mundo, economía, cultura, salud, deportes y tecnología.
- Respuesta a preguntas estructuradas de tipo `choice` mediante la API de Laya (`agent.predict`).
- Salida de etiqueta de categoría dentro del campo `answers` de la respuesta.
- Calibración de probabilidades mediante temperature scaling, orientada a mejorar la fiabilidad de las confianzas.
- Inferencia de tipo "system-one": respuesta directa sin cadena de razonamiento explícita.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni generación de texto libre.

## Casos de uso

- Enrutamiento de noticias en un agregador: el modelo clasifica cada titular o cuerpo de noticia en una de las siete categorías para dirigirlo a la sección correspondiente, con una única llamada de inferencia por artículo.
- Moderación y organización de contenidos editoriales: un medio turco puede usar el modelo para etiquetar automáticamente el archivo histórico de noticias y facilitar búsquedas por sección.
- Filtrado temático en pipelines de monitorización de medios: clasificar flujos de noticias entrantes por categoría antes de enviarlos a sistemas de análisis o alertas.
- Preetiquetado para anotación humana: el modelo genera una categoría inicial que los editores revisan, reduciendo el coste de curación manual en un corpus turco.
- Clasificación de boletines y newsletters: segmentar correos o resúmenes de prensa por temática para personalizar la distribución a suscriptores.
- Investigación en procesamiento de lenguaje natural en turco: servir como baseline reproducible de clasificación de noticias con licencia Apache 2.0 y pesos en safetensors.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden del informe de entrenamiento del autor y se miden sobre el segmento de calibración/validación de 400 ejemplos, no sobre un test independiente:

| Métrica | Antes del fine-tuning | Tras fine-tuning y calibración |
|---|---|---|
| Exactitud | 68,25 % | 88 % |
| ECE (Expected Calibration Error) | 0,0802 | 0,0392 |
| Brier score | 0,4529 | 0,1908 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 322M parámetros en safetensors, los pesos en fp32 ocupan aproximadamente 1,3 GB; en fp16, unos 0,65 GB; en cuantización de 8 bits, alrededor de 0,35 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente para fp16; una RTX 3060, RTX 4060 o superior cubre el caso con holgura.
- Cabe en GPU de consumo: sí, en la práctica totalidad de tarjetas actuales, incluidas las de gama de entrada con suficiente VRAM.
- Opciones de despliegue: la librería `laya` es la vía documentada por el autor; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables de otros modelos de clasificación de noticias en turco en la información proporcionada. Como referencia estructural, el modelo base `convaiinnovations/laya-multilingual` comparte la familia y el tamaño (322M), pero no se han publicado comparativas directas con este fine-tuning.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| laya-ttc4900 | 321,9M | No disponible | Apache 2.0 | Hugging Face |
| convaiinnovations/laya-multilingual | 322M (aprox.) | No disponible | No disponible en la información | Hugging Face |
| Alternativas de clasificación de noticias en turco | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las métricas reportadas (88 % de exactitud, ECE 0,0392, Brier 0,1908) se calculan sobre el mismo segmento usado para la calibración; no deben interpretarse como rendimiento en test independiente.
- El modelo está entrenado y evaluado únicamente en turco; no se documenta soporte para otros idiomas.
- Solo cubre siete categorías de noticias; textos fuera de ese dominio pueden recibir una etiqueta incorrecta sin señal clara de abstención.
- No se documentan sesgos específicos del dataset `savasy/ttc4900` ni del modelo base; al tratarse de noticias turcas, puede heredar sesgos editoriales del corpus.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea con confianza alta si la calibración no se traslada a datos fuera de distribución.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del dataset de entrenamiento antes de desplegar en producción.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- La API de carga depende de la librería `laya`; no se garantiza compatibilidad con ecosistemas estándar de transformers sin adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/y3l/laya-ttc4900
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Dataset: https://huggingface.co/datasets/savasy/ttc4900
- Blog del autor sobre el entrenamiento: https://www.ufuk.party/yazilar/karar-modeli
- Código de entrenamiento: https://github.com/ufuayk/model-egitmece
- Gráfico de métricas: https://raw.githubusercontent.com/ufuayk/model-egitmece/refs/heads/main/metrik-hf.png
