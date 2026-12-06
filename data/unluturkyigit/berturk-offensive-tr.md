# unluturkyigit/berturk-offensive-tr

## Resumen

BERTurk-offensive-tr es un modelo de clasificación de texto en turco especializado en la detección de lenguaje ofensivo. Se trata de un ajuste fino (fine-tuning) del modelo base dbmdz/bert-base-turkish-cased, un BERT en versión cased entrenado específicamente para turco por el equipo de DBMDZ (Bavarian State Library). El modelo resultante clasifica una entrada de texto en dos categorías: `NOT` (no ofensivo) y `OFF` (ofensivo).

El modelo ha sido desarrollado por el usuario unluturkyigit en el contexto de un proyecto de fin de asignatura (CIF425), y se entrena sobre una versión limpiada del corpus OffensEval-TR 2020 de Çöltekin. Su relevancia es acotada: se trata de un artefacto académico con cero descargas y cero likes en el momento de la consulta, orientado a la moderación de contenido en turco y a la investigación en detección de toxicidad en lenguas de recursos limitados.

Arquitectura transformer encoder tipo BERT, con 110,6 millones de parámetros y pesos en formato safetensors. No se especifican en la información disponible la longitud de contexto efectiva, los detalles del proceso de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT, variante cased para turco) |
| Parametros totales | 110.618.882 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el BERT base suele operar a 512 tokens, pero no se confirma en la informacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | CC-BY-2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de dbmdz/bert-base-turkish-cased, un BERT base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención, ~110M de parámetros) entrenado sobre un corpus turco a gran escala. Sobre esta base se añade una cabeza de clasificación de secuencias para la tarea binaria de detección de lenguaje ofensivo, y se ajusta el conjunto de pesos sobre el dataset coltekin/offenseval2020_tr.

Según la model card, el ajuste se realiza sobre "una versión limpiada" de OffensEval-TR 2020 (Çöltekin, 2020), un corpus de referencia para la detección de lenguaje ofensivo en turco. No se detallan en la información disponible el número de épocas, la tasa de aprendizaje, el tamaño exacto del conjunto de entrenamiento tras la limpieza, ni si se aplicaron técnicas de regularización o balanceo de clases. Tampoco se documenta el uso de RLHF, DPO ni otras fases de alineación, algo esperable en un modelo de clasificación.

## Capacidades

- Clasificación binaria de texto en turco: etiqueta `NOT` (no ofensivo) u `OFF` (ofensivo).
- Detección de lenguaje ofensivo, insultos y toxicidad en textos cortos en turco.
- Procesamiento de entradas de texto plano; no genera texto.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingüe limitada al turco; no se reporta soporte para otras lenguas.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Moderación de comentarios en plataformas turcas: el modelo puede prefiltrar comentarios de usuarios y marcar como `OFF` aquellos que contengan lenguaje ofensivo, reduciendo la carga de revisión manual en foros, redes sociales o secciones de noticias en turco.
- Filtrado previo en pipelines de curación de datos: al construir corpus turcos para entrenamiento de modelos, se puede usar para descartar muestras ofensivas y mejorar la calidad y seguridad del dataset.
- Investigación académica en PLN turco: sirve como línea base reproducible para experimentos de detección de toxicidad, comparación de arquitecturas o evaluación de técnicas de limpieza de datos.
- Análisis de sentimiento y toxicidad en encuestas abiertas: clasificación automática de respuestas de texto libre en turco para identificar respuestas agresivas antes de su análisis.
- Prototipado rápido de sistemas de alerta temprana: al ser un modelo pequeño (0,4 GB), puede desplegarse en entornos con recursos limitados para experimentar con umbrales de decisión y flujos de escalado.
- Enriquecimiento de datasets de investigación: etiquetado automático de grandes volúmenes de texto turco para generar conjuntos de datos anotados de forma débil (weak supervision) que luego se revisen manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al informe del proyecto para métricas, pero dicho informe no se incluye en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en precisión completa (fp32), y menos de 0,5 GB en fp16 o int8. El tamaño del repositorio es de 0,4 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior permite inferencia por lotes con holgura. Para producción a gran escala, una T4 o A10 es más que suficiente.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: Hugging Face Transformers (pipeline de text-classification), Text Generation Inference no aplica (no es generativo), ONNX Runtime, TorchScript, o servidores de inferencia como FastAPI con Transformers. También es viable en CPU con quantización dinámica.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU y aceptable en CPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unluturkyigit/berturk-offensive-tr | 110,6 M | No disponible | Clasificacion ofensivo turco | CC-BY-2.0 | Hugging Face |
| dbmdz/bert-base-turkish-cased | ~110 M | 512 (tipico BERT) | Modelo base turco | No disponible en la informacion | Hugging Face |
| Otros ajustes de OffensEval-TR | No disponible | No disponible | Clasificacion ofensivo turco | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo académico con cero descargas y cero likes: no ha sido validado por la comunidad y carece de mantenimiento documentado.
- No se reportan métricas de evaluación (F1, precisión, recall) en la información disponible; no es posible estimar su calidad real.
- Riesgo de sesgos: al entrenarse sobre un corpus específico (OffensEval-TR 2020), puede heredar sesgos de anotación y de dominio (por ejemplo, sobrerrepresentación de ciertos registros o temas).
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación, especialmente en usos irónicos, contextos recuperados o lenguaje ofensivo implícito.
- Limitación de idioma: solo turco; no se garantiza comportamiento en textos mixtos turco-inglés u otras lenguas.
- Restricciones de licencia: CC-BY-2.0 permite uso comercial con atribución, pero conviene revisar las condiciones del corpus de entrenamiento original (OffensEval-TR 2020) por si impone restricciones adicionales.
- No recomendado para producción sin una evaluación previa sobre datos propios y sin un umbral de decisión calibrado.
- La model card remite a un informe de proyecto no incluido; la documentación es mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unluturkyigit/berturk-offensive-tr
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Dataset de entrenamiento: https://huggingface.co/datasets/coltekin/offenseval2020_tr
- Referencia del corpus: Çöltekin (2020), OffensEval-TR 2020 (no se proporciona URL directa en la información disponible)
