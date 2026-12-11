# QomSSLab/etghan_tagging_v1_3

## Resumen

etghan_tagging_v1_3 es un modelo de clasificación de tokens (token classification) publicado por QomSSLab sobre una base XLM-RoBERTa, especializado en la extracción de entidades nombradas de documentos judiciales en persa (farsi). El modelo resuelve el problema de estructurar información no estructurada de resoluciones y sentencias, identificando hasta 25 tipos de entidades legales distintas (nombres de demandante y demandado, cargos, fechas, tribunales, plazos de apelación, etc.).

Con 558.867.482 parámetros reales (según los pesos en safetensors) y un repositorio de 2,3 GB, se trata de un modelo de tamaño medio-alto dentro de la familia XLM-RoBERTa, adecuado para tareas de extracción de información en un dominio vertical muy específico. El pipeline declarado es `token-classification` y la librería es `transformers`, con pesos en formato safetensors.

La relevancia actual del modelo radica en su aplicación al procesamiento de lenguaje natural jurídico en persa, un idioma con relativamente pocos recursos anotados en el dominio legal. El modelo reporta métricas de validación (F1 global de 0,7823, accuracy de 0,9636) y un desglose por etiqueta, lo que permite evaluar su viabilidad por tipo de entidad antes de desplegarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) con cabeza de clasificación de tokens |
| Parametros totales | 558.867.482 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | fa (persa) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Libreria | transformers |
| Tamano del repositorio | 2,3 GB |
| Etiquetas | 26 (25 entidades + O) |

## Arquitectura y entrenamiento

El modelo se basa en XLM-RoBERTa, un transformer encoder multilingüe preentrenado, al que se le añade una cabeza de clasificación de tokens para la tarea de reconocimiento de entidades nombradas (NER). La arquitectura es la estándar de RoBERTa: atención bidireccional completa sobre la secuencia de entrada y una capa lineal de proyección sobre la representación de cada token hacia el espacio de etiquetas.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste fino adicionales como RLHF o DPO (poco habituales en tareas de token classification). El dominio de entrenamiento es claramente jurídico-judicial en persa, dado el conjunto de etiquetas: nombres de demandante y demandado (naturales y jurídicos), padres de las partes, direcciones, cargos legales, fechas de sentencia, plazos y autoridades de apelación, nombre y cargo del juez, firma del juez, lugar y fecha del delito, pretensión del demandante, objeto de la pretensión, representante legal, presencia/ausencia y firmeza de la resolución. No se documentan innovaciones técnicas destacables (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Extracción de entidades nombradas en textos judiciales en persa con 25 tipos de entidad específicos del dominio legal.
- Identificación de partes procesales: demandante y demandado, tanto personas naturales como jurídicas, incluyendo nombre del padre y dirección.
- Extracción de metadatos judiciales: nombre del tribunal, nombre y cargo del juez, fecha de sentencia, firma del juez.
- Detección de elementos procesales: plazo de apelación, autoridad de apelación, apelabilidad, firmeza de la resolución, presencia o ausencia.
- Extracción de elementos del delito: cargo legal, lugar del delito, fecha del delito.
- Identificación de la pretensión del demandante y del objeto de la pretensión.
- Reconocimiento del representante legal.
- Salida con estrategia de agregación simple (agrupación de subtokens en entidades completas).
- Compatibilidad con el pipeline `token-classification` de Hugging Face y con endpoints compatibles.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Digitalización y estructuración de archivos judiciales: procesar lotes de sentencias en persa y extraer automáticamente campos estructurados (partes, juez, fechas, cargos) para poblar bases de datos o sistemas de gestión documental.
- Búsqueda y recuperación de jurisprudencia: indexar resoluciones por entidades extraídas (tribunal, juez, cargo legal, partes) para permitir búsquedas facetadas sobre un corpus legal.
- Automatización de flujos de registro de causas: extraer nombres de demandante y demandado, sus representantes y direcciones para prellenar formularios de registro procesal.
- Análisis de plazos y apelaciones: detectar plazos de apelación, autoridad de apelación y apelabilidad para alimentar sistemas de alertas y seguimiento de vencimientos.
- Control de calidad y auditoría documental: verificar que las resoluciones contienen los campos obligatorios (juez, fecha, firma, partes) y marcar documentos incompletos.
- Anonimización o seudonimización de documentos: localizar nombres de personas naturales, direcciones y nombres del padre para aplicar políticas de protección de datos antes de publicar resoluciones.
- Extracción de estadísticas judiciales: agregar cargos legales, lugares y fechas de delito para construir informes y dashboards sobre tipología delictiva y carga judicial.

## Benchmarks y rendimiento

Métricas de validación reportadas en la model card:

| Metrica | Valor |
|---|---|
| Precision | 0,7687 |
| Recall | 0,7964 |
| F1 | 0,7823 |
| Accuracy | 0,9636 |

Desglose por etiqueta (precisión / recall / F1 / soporte):

| Etiqueta | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| ABSENCE | 0,8929 | 0,9740 | 0,9317 | 77 |
| APPEALABILITY | 0,8675 | 0,9774 | 0,9192 | 576 |
| APPEAL_AUTHORITY | 0,9002 | 0,9932 | 0,9444 | 590 |
| APPEAL_DEADLINE | 0,8152 | 0,9011 | 0,8560 | 465 |
| COURT_NAME | 0,7615 | 0,7429 | 0,7521 | 245 |
| DEFENDANT_ADDRESS | 0,9798 | 0,9372 | 0,9580 | 207 |
| DEFENDANT_FATHER | 0,9695 | 0,9722 | 0,9709 | 360 |
| DEFENDANT_NAME_LEGAL | 0,7439 | 1,0000 | 0,8531 | 61 |
| DEFENDANT_NAME_NATURAL | 0,9479 | 0,8719 | 0,9083 | 960 |
| FINALITY | 0,8955 | 0,8108 | 0,8511 | 74 |
| JUDGE_NAME | 0,9187 | 0,9491 | 0,9337 | 393 |
| JUDGE_POSITION | 0,8127 | 0,8912 | 0,8501 | 331 |
| JUDGE_SIGNATURE | 1,0000 | 1,0000 | 1,0000 | 0 |
| JUDGMENT_DATE | 0,8966 | 0,8992 | 0,8979 | 357 |
| LEGAL_CHARGE | 0,9172 | 0,8854 | 0,9010 | 838 |
| LEGAL_REPRESENTATIVE | 0,8413 | 0,8931 | 0,8664 | 552 |
| O | 0,9827 | 0,9792 | 0,9810 | 84515 |
| PLACE_OF_OFFENSE | 1,0000 | 0,1515 | 0,2632 | 33 |
| PLAINTIFF_ADDRESS | 0,9583 | 0,9746 | 0,9664 | 118 |
| PLAINTIFF_CLAIM | 0,6355 | 0,6905 | 0,6618 | 2242 |
| PLAINTIFF_FATHER | 0,9647 | 0,9750 | 0,9698 | 280 |
| PLAINTIFF_NAME_LEGAL | 1,0000 | 1,0000 | 1,0000 | 88 |
| PLAINTIFF_NAME_NATURAL | 0,9517 | 0,8904 | 0,9200 | 730 |
| PRESENCE | 0,9375 | 0,9653 | 0,9512 | 202 |
| SUBJECT_OF_CLAIM | 0,7655 | 0,7684 | 0,7670 | 1559 |
| TIME_OF_OFFENSE | 0,8268 | 0,8268 | 0,8268 | 127 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores corresponden a validación sobre el conjunto de datos del autor.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB para los pesos (558,9 M de parámetros × 4 bytes), más memoria de activaciones según la longitud de secuencia.
- VRAM estimada en fp16/bf16: aproximadamente 1,1 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100, L4, T4 o RTX 3090/4090 son sobradamente suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más (RTX 3060, RTX 4060, GTX 1660, etc.).
- Opciones de despliegue: `transformers` con pipeline `token-classification`, servidores de inferencia compatibles con Hugging Face Endpoints, ONNX Runtime para optimización, y despliegue en CPU para lotes pequeños.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QomSSLab/etghan_tagging_v1_3 | 558,9 M | no disponible | NER legal | fa | no disponible | Hugging Face |
| xlm-roberta-large (base) | 560 M | 512 tokens | encoder multilingüe | 100 idiomas | MIT | Hugging Face |
| Modelos NER legales en persa específicos | no disponible | no disponible | NER legal | fa | no disponible | no disponible |

No se dispone de información sobre modelos alternativos directamente comparables en la misma categoría (NER legal en persa) en la información proporcionada. La comparación con xlm-roberta-large es estructural (misma familia y tamaño), pero no de rendimiento en la tarea.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor; tratar como restringido hasta verificación.
- Modelo especializado exclusivamente en persa (fa); no se garantiza su funcionamiento en otros idiomas.
- Dominio muy restringido a documentos judiciales; el rendimiento fuera de ese registro puede degradarse notablemente.
- Etiquetas con rendimiento pobre: PLACE_OF_OFFENSE (F1 0,2632, recall 0,1515) y PLAINTIFF_CLAIM (F1 0,6618) son las más débiles; no son fiables para extracción automática sin revisión humana.
- JUDGE_SIGNATURE y PLAINTIFF_NAME_LEGAL reportan F1 1,0 con soportes muy bajos (0 y 88 respectivamente), lo que sugiere métricas poco representativas o sobreajuste a esos casos.
- Riesgo de alucinación no aplica en sentido generativo (es un modelo discriminativo), pero sí existe riesgo de falsos positivos y negativos en la extracción de entidades.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre un corpus judicial persa, puede reflejar sesgos del dominio legal de origen.
- Longitud de contexto no documentada; XLM-RoBERTa estándar soporta 512 tokens, lo que puede ser insuficiente para documentos judiciales largos sin segmentación previa.
- Sin datos de benchmarks estándar ni comparativas con alternativas; la evaluación se limita al conjunto de validación del autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: modelo muy reciente y sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QomSSLab/etghan_tagging_v1_3
- Perfil del autor: https://huggingface.co/QomSSLab
- Documentación de XLM-RoBERTa: https://huggingface.co/docs/transformers/model_doc/xlm-roberta
- Pipeline de token classification: https://huggingface.co/docs/transformers/tasks/token_classification
