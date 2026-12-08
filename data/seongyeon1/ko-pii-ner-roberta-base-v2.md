# seongyeon1/ko-pii-ner-roberta-base-v2

## Resumen

ko-pii-ner-roberta-base-v2 es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en texto jurídico y administrativo en coreano. Lo desarrolla el usuario seongyeon1 y se construye mediante fine-tuning del modelo base klue/roberta-base, un RoBERTa adaptado al coreano con 110 millones de parámetros. La versión v2 añade a la v1 un conjunto de ejemplos negativos difíciles (hard negatives) extraídos de contextos de sentencias judiciales y documentos oficiales, con el objetivo de reducir los falsos positivos que aquejaban a la versión anterior.

El problema que resuelve es concreto: los modelos de detección de PII tienden a confundir identificadores jurídicos (números de expediente, referencias de leyes, fechas de sentencia, marcadores de posición como "소외 1") con datos personales reales (números de tarjeta, pasaportes, fechas de nacimiento, nombres). v2 corrige estos patrones mediante una capa de plantillas sintéticas (L5) y mantiene el mismo esquema de 20 etiquetas y 41 clases BIO que v1, lo que permite sustituirlo sin cambiar el pipeline.

Es relevante porque aborda la desidentificación de documentos legales, un caso de uso con requisitos de privacidad estrictos y donde los falsos positivos degradan la utilidad del texto anonimizado. El modelo es pequeño (110 millones de parámetros, repo de 0,4 GB) y se entrenó en 59 minutos sobre Apple Silicon MPS, lo que lo hace desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa), token classification |
| Parametros totales | 110.059.049 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_length de entrenamiento, padding dinámico) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 según repo) |
| Idiomas soportados | Coreano (ko) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors |
| Modelo base | klue/roberta-base |
| Pipeline | token-classification |
| Etiquetas | 20 tipos de entidad / 41 clases BIO |
| Dataset de entrenamiento | seongyeon1/ko-pii-ner-100k (train 78.963) + L5 legal 2.400 = 81.363 ejemplos |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer tipo RoBERTa (klue/roberta-base) con cabeza de clasificación de tokens sobre el esquema BIO de 41 clases. El entrenamiento parte de los pesos de KLUE RoBERTa base y aplica fine-tuning supervisado con pérdida Focal (α=1.0, γ=2.0, peso 0.1 para la etiqueta O), 1 epoch, batch de 32, learning rate 2e-5 con warmup de 500 pasos y max_length de 256 con padding dinámico. El entrenamiento completo se ejecutó en Apple Silicon MPS en 59 minutos, con una pérdida final de train de 0.0544.

La innovación principal de v2 respecto a v1 es la incorporación de una capa de plantillas sintéticas denominada L5: 2.400 ejemplos generados a partir de 17 plantillas escritas manualmente que reproducen patrones de sentencias judiciales (encabezados, fallos, citas, fórmulas de modificación legal, notación de tribunales, tablas numéricas, números de reglamentos internos y documentos oficiales). Los números de expediente, referencias legales, marcadores de posición, fechas de sentencia y columnas numéricas se rellenan con un generador. Los nombres reales (partes, jueces, abogados, testigos) se etiquetan como PERSON_NAME incluso cuando aparecen tras sustantivos de rol, mientras que las cadenas no personales se etiquetan como O. No se utilizaron textos originales de sentencias externas en el entrenamiento.

## Capacidades

- Detección y clasificación de entidades PII en coreano sobre 20 tipos de entidad con esquema BIO de 41 clases.
- Reconocimiento de nombres de persona (PERSON_NAME), incluidos los que aparecen tras sustantivos de rol (partes, jueces, abogados, testigos).
- Detección de identificadores sensibles: RRN (número de registro de residente), número de tarjeta (CARD_NUM), pasaporte (PASSPORT_NUM), número de matrícula (PLATE_NUM), número de registro de empresa (BIZ_REG_NUM), dirección IP (IP_ADDRESS), identificador de usuario (USER_ID), fecha de nacimiento (DOB), afiliación (AFFILIATION), entre otros.
- Discriminación de falsos positivos jurídicos: números de expediente, referencias de leyes y decretos, fechas de sentencia, marcadores de posición y nombres de roles no se confunden con PII.
- Capacidad multilingüe: no disponible; el modelo está entrenado exclusivamente en coreano.
- Soporte de tool calling / function calling: no disponible (modelo de clasificación, no generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Desidentificación de sentencias judiciales: el modelo detecta y permite enmascarar nombres de partes, jueces, abogados, testigos y datos de contacto en resoluciones, reduciendo los falsos positivos sobre números de expediente y referencias legales gracias a la capa L5.
- Anonimización de documentos administrativos y oficiales: procesa oficios, notificaciones y reglamentos internos para eliminar PII antes de su publicación o archivo, aprovechando el entrenamiento específico sobre patrones de numeración oficial.
- Cumplimiento normativo de privacidad: integración en pipelines de preprocesado que deben cumplir requisitos de protección de datos en coreano, sirviendo como primera capa de detección antes de la revisión humana.
- Preparación de datasets para investigación: eliminación de PII en corpus jurídicos y administrativos antes de su uso en entrenamiento de otros modelos o en publicaciones académicas.
- Enmascaramiento en sistemas de gestión documental: detección automática de identificadores (RRN, tarjetas, pasaportes, IP) en repositorios de expedientes para control de acceso y auditoría.
- Pretratamiento en flujos de OCR y digitalización: limpieza de PII sobre texto extraído de documentos escaneados antes de indexación o búsqueda, con un modelo ligero (110 millones de parámetros) desplegable en CPU/GPU modestas.
- Filtrado previo en pipelines de generación aumentada (RAG) sobre corpus legales: evitar que documentos con datos personales entren en el índice de recuperación.

## Benchmarks y rendimiento

Resultados publicados en la model card. La comparación es entre v1 y v2 del mismo modelo; no se ofrecen comparaciones con modelos de terceros.

Holdout sobre KDPII test split (2.006 ejemplos reales no usados en entrenamiento ni validación):

| test_kdpii | n | P | R | F1 | F5 |
|---|---:|---:|---:|---:|---:|
| v1 | 2.006 | 0.9119 | 0.9354 | 0.9235 | 0.9344 |
| v2 | 2.006 | 0.9143 | 0.9372 | 0.9256 | 0.9363 |

Test interno (9.888 ejemplos): F5 de 0.9937 en ambos modelos; 0 falsos positivos en 580 documentos sin PII.

Falsos positivos sobre 100 sentencias reales no usadas en entrenamiento (predicciones que no coinciden con PII anotada, salida sin postproceso):

| Etiqueta | v1 | v2 |
|---|---:|---:|
| PLATE_NUM | 313 | 13 |
| DOB | 264 | 3 |
| USER_ID | 174 | 6 |
| RRN | 72 | 2 |
| BIZ_REG_NUM | 36 | 2 |
| IP_ADDRESS | 28 | 3 |
| CARD_NUM | 20 | 2 |
| PASSPORT_NUM | 14 | 0 |
| AFFILIATION | 320 | 146 |
| PERSON_NAME | 805 | 512 |

Sobre las mismas sentencias, la recuperación de nombres reales anotados fue de 39/39 en v1 y 38/39 en v2; las expresiones de dirección, 65/65 en v1 y 61/65 en v2.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (110 millones de parámetros, aproximadamente 0,44 GB de pesos) más memoria para activaciones; en la práctica cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes, cualquier GPU con al menos 2-4 GB de VRAM es suficiente (RTX 3060, RTX 4090, T4, A100, H100).
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas e incluso en CPU y en Apple Silicon (el propio entrenamiento se hizo en MPS).
- Opciones de despliegue: transformers pipeline, vLLM (soporte de token classification), TGI, ONNX Runtime, llama.cpp no aplica (no es modelo generativo).
- Latencia y throughput: no disponible en la información proporcionada; el tamaño reducido y el max_length de 256 sugieren latencias de milisegundos por secuencia en GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La model card solo compara v1 y v2 del mismo modelo. A continuación se recogen los datos estructurales disponibles frente a la versión anterior:

| Modelo | Parámetros | Contexto | Idioma | Licencia | F1 (KDPII test) |
|---|---|---|---|---|---|
| ko-pii-ner-roberta-base-v2 | 110 M | 256 tokens | Coreano | CC-BY-SA-4.0 | 0.9256 |
| ko-pii-ner-roberta-base (v1) | 110 M | 256 tokens | Coreano | CC-BY-SA-4.0 | 0.9235 |
| Otros modelos de PII en coreano | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las limitaciones de v1 se mantienen: 1 epoch de entrenamiento sobre un modelo base y ausencia de un conjunto de evaluación anotado por humanos sobre documentos de trabajo reales.
- La evaluación sobre sentencias se basa en una muestra de 100 documentos y el criterio de anotación difiere del del modelo (predominan instituciones, sin etiquetar nombres de jueces y abogados); los recuentos de falsos positivos son una tendencia observada, no una métrica de precisión.
- La capa L5 proviene de 17 plantillas; en documentos legales con estilos diferentes al de las plantillas el efecto puede ser menor.
- v2 responde menos que v1 ante nombres de distritos y localidades aislados (동/리); si el uso requiere eliminar también ese tipo de topónimos, conviene comparar con v1.
- Los nombres ya enmascarados por el tribunal (por ejemplo, 김○수) no se trataron específicamente en el entrenamiento.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de falsos negativos y falsos positivos en la clasificación; se recomienda reevaluar con texto real del dominio antes de producción.
- Licencia CC-BY-SA-4.0: la cláusula ShareAlike del modelo base KLUE se propaga a los derivados, lo que impone obligaciones de compartir bajo la misma licencia; revisar compatibilidad para uso comercial.
- Idioma limitado al coreano; no cubre otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seongyeon1/ko-pii-ner-roberta-base-v2
- Versión anterior (v1): https://huggingface.co/seongyeon1/ko-pii-ner-roberta-base
- Dataset de entrenamiento: https://huggingface.co/datasets/seongyeon1/ko-pii-ner-100k
- Modelo base KLUE RoBERTa: https://huggingface.co/klue/roberta-base
- Paper KLUE: https://arxiv.org/abs/2105.09680
- Dataset KDPII (DOI): https://doi.org/10.5281/zenodo.10968609
- Dataset ai4privacy: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
