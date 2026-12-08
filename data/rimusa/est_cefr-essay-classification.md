# rimusa/est_CEFR-essay-classification

## Resumen

El modelo `rimusa/est_CEFR-essay-classification` es un clasificador de texto basado en BERT, afinado a partir de `tartuNLP/EstBERT`, que asigna un nivel del Marco Común Europeo de Referencia (CEFR) a redacciones escritas en estonio por estudiantes de segunda lengua. Lo desarrolla el grupo Computational SLA de Språkbanken Text (Universidad de Gotemburgo) y lo publica en Hugging Face Ricardo Muñoz Sánchez. El modelo cubre únicamente cuatro niveles de la escala (A2, B1, B2 y C1), ya que los niveles A1 y C2 no cuentan con datos suficientes en el corpus de entrenamiento.

Se trata de un modelo encoder de 124,4 millones de parámetros, con arquitectura transformer tipo BERT y cabeza de clasificación de secuencias. Su relevancia radica en que automatiza una tarea de evaluación lingüística que normalmente requiere anotadores humanos expertos, y lo hace sobre una lengua de bajos recursos como el estonio, a partir de la versión UniversalCEFR del corpus ELLE (`UniversalCEFR/elle_et`).

El modelo está pensado para prototipos, demostraciones y herramientas de apoyo al aprendizaje de lenguas, no para evaluación oficial. El propio autor advierte que las predicciones son ilustrativas y que el rendimiento es bajo para contextos de alto impacto como decisiones migratorias, laborales o educativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT con cabeza de clasificación de secuencias |
| Parametros totales | 124.444.420 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (limitada por el tokenizador de EstBERT; no especificada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | estonio (et) |
| Licencia | GPL-3.0 (según la model card; el campo de licencia del repo figura como no disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `tartuNLP/EstBERT`, un encoder BERT preentrenado en estonio, al que se le añade una cabeza de clasificación para predecir una de las cuatro etiquetas CEFR (A2, B1, B2, C1). El proceso de afinado sigue la metodología descrita en el paper "NLP4CALL 2024" (enlace en la sección de enlaces) y emplea la versión UniversalCEFR del corpus ELLE en estonio.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en un clasificador encoder). Tampoco se especifican los hiperparámetros de entrenamiento ni el preprocesado aplicado; la propia model card incluye marcadores TODO indicando que esas secciones están pendientes de completar.

## Capacidades

- Clasificación de redacciones en estonio en uno de cuatro niveles CEFR: A2, B1, B2 o C1.
- Evaluación aproximada de la competencia escrita de aprendices de estonio como segunda lengua.
- Inferencia rápida y ligera al tratarse de un encoder de 124 millones de parámetros.
- Integración con la librería `transformers` mediante `pipeline("text-classification")`.
- Compatibilidad con Text Embeddings Inference (tag `text-embeddings-inference`) y con endpoints compatibles.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un clasificador.
- Capacidad multilingüe: no; está entrenado y orientado únicamente al estonio.

## Casos de uso

- Herramientas de autoaprendizaje para estudiantes de estonio: el modelo puede estimar el nivel CEFR de una redacción y ofrecer retroalimentación orientativa sobre el progreso del alumno entre niveles A2 y C1.
- Prototipos de investigación en adquisición de segundas lenguas (SLA computacional): permite etiquetar grandes volúmenes de redacciones para análisis estadísticos sin anotación manual.
- Filtrado y organización de corpus de aprendices: clasificar automáticamente textos por nivel para construir subconjuntos equilibrados en experimentos lingüísticos.
- Demos educativas en plataformas de aprendizaje de lenguas: mostrar al usuario una estimación aproximada de su nivel de escritura como complemento lúdico o informativo.
- Análisis de progresión longitudinal: aplicar el modelo a redacciones de un mismo estudiante a lo largo del tiempo para observar tendencias de mejora.
- Preetiquetado asistido para anotadores humanos: reducir la carga de trabajo en proyectos de anotación CEFR, dejando la decisión final a revisores expertos.
- Investigación sobre sesgos por lengua materna: el propio equipo indica que estudia el impacto de la L1 del autor en las predicciones, por lo que el modelo sirve como objeto de estudio en sí mismo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una sección de evaluación marcada como pendiente (TODO) y no proporciona métricas de precisión, F1 ni comparaciones numéricas con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,5 GB para los pesos (124 millones de parámetros), más el overhead del runtime.
- VRAM estimada en fp16: aproximadamente 0,25 GB para los pesos.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para volúmenes moderados.
- GPU recomendadas para alto throughput: A100, H100 o L4 para procesamiento por lotes a gran escala.
- Opciones de despliegue: `transformers` (pipeline de clasificación), Text Embeddings Inference (TEI), y servidores de inferencia compatibles con endpoints; también es viable exportarlo a ONNX para CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rimusa/est_CEFR-essay-classification | 124,4 M | no disponible | Clasificación CEFR en estonio | GPL-3.0 | Hugging Face |
| tartuNLP/EstBERT | ~124 M (BERT base) | no disponible | Encoder de propósito general en estonio | no disponible | Hugging Face |
| Modelos CEFR para otras lenguas (p. ej. suecos o ingleses del mismo grupo) | variable | variable | Clasificación CEFR | variable | no disponible en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre cuatro niveles (A2 a C1); no predice A1 ni C2 por falta de datos de entrenamiento.
- El autor advierte explícitamente que las predicciones son ilustrativas y no deben usarse como evaluación oficial.
- No apto para contextos de alto impacto: migración, decisiones laborales, admisión educativa o certificación lingüística.
- Sesgos potenciales por tema y formato, derivados de la heterogeneidad del corpus de redacciones de aprendices.
- Posible influencia de la lengua materna del autor en las predicciones; el equipo indica que está estudiando este efecto y actualizará la model card.
- Licencia GPL-3.0: impone obligaciones de copyleft que pueden condicionar el uso comercial y la distribución de derivados; conviene revisar su compatibilidad con el producto.
- La model card está incompleta: faltan detalles de entrenamiento, evaluación y datos, lo que dificulta la reproducibilidad.
- Solo funciona en estonio; no es multilingüe.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador), pero sí existe riesgo de clasificaciones erróneas o poco calibradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rimusa/est_CEFR-essay-classification
- Modelo base EstBERT: https://huggingface.co/tartuNLP/EstBERT
- Dataset UniversalCEFR ELLE estonio: https://huggingface.co/datasets/UniversalCEFR/elle_et
- Paper de referencia (NLP4CALL 2024): https://aclanthology.org/2024.nlp4call-1.11/
- Grupo Computational SLA, Språkbanken Text: https://spraakbanken.gu.se/en/projects/computational-sla
- Språkbanken Text: https://spraakbanken.gu.se/en
- Perfil del autor: https://huggingface.co/rimusa
- Contacto: ricardo.munoz.sanchez@gu.se, elena.volodina@gu.se
