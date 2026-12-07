# Santi4914/beto-prostata-ner-mejor-bs16

## Resumen

beto-prostata-ner-mejor-bs16 es un modelo de reconocimiento de entidades nombradas (NER) especializado en textos clínicos sobre cáncer de próstata. Lo desarrolla el usuario Santi4914 en el contexto del Taller 2 de la asignatura de Procesamiento de Lenguaje Natural de la Universidad del Valle. Parte del checkpoint `dccuchile/bert-base-spanish-wwm-cased`, es decir, BETO, el BERT en castellano entrenado con whole word masking y casing sobre un corpus amplio de español.

El modelo resuelve una tarea concreta: etiquetar entidades en informes o notas clínicas relacionadas con la próstata (por ejemplo, hallazgos, localizaciones anatómicas o valores de PSA), de modo que pueda integrarse en pipelines de extracción de información biomédica en español. Su relevancia es acotada: no es un modelo generativo ni de propósito general, sino un encoder BERT de 109 millones de parámetros afinado para una tarea y un dominio muy específicos.

La información publicada es escasa: la model card solo indica el modelo base, la configuración de entrenamiento (batch 16, 6 épocas, mejor época la sexta) y métricas de prueba (precisión 0,9613, recall 0,9681, F1 0,9647). No hay datos sobre el esquema de etiquetas, el dataset exacto, la licencia ni los idiomas declarados, por lo que cualquier uso en producción requiere validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (BETO, `dccuchile/bert-base-spanish-wwm-cased`) |
| Parametros totales | 109.276.437 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BETO admite 512 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible a int8/fp16 mediante herramientas estándar, no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo base es de español; no declarado explícitamente) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de BETO: un transformer encoder de 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, con tokenización WordPiece y whole word masking, preentrenado sobre un corpus de español. Sobre ese checkpoint se añade una cabeza de clasificación token a token para NER. El número de etiquetas del esquema no se especifica en la model card.

El ajuste fino se realizó durante 6 épocas con batch de 16, seleccionando la época 6 como mejor modelo. No se documentan el número de ejemplos de entrenamiento, la composición del dataset, el esquema de etiquetas (BIO/BILUO, tipos de entidad), ni si hubo aumentación de datos o búsqueda de hiperparámetros más allá del batch y las épocas. Tampoco se indica qué partición se usó para validación ni cómo se eligió la mejor época.

## Capacidades

- Reconocimiento de entidades nombradas en textos clínicos en español sobre próstata.
- Clasificación token a token (extracción de spans de entidad), no generación de texto.
- Especialización de dominio: el vocabulario y los patrones aprendidos están sesgados hacia terminología urológica y oncológica.
- No soporta tool calling ni function calling: es un encoder de clasificación, no un modelo instruido.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no declaradas; el modelo base es monolingüe en español.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Extracción de entidades en informes de anatomía patológica de próstata: el modelo etiqueta términos como localizaciones, hallazgos o grados Gleason, permitiendo poblar bases de datos estructuradas a partir de texto libre.
- Preprocesado para sistemas de codificación clínica: las entidades extraídas pueden mapearse a terminologías (SNOMED CT, CIE-10) en un paso posterior.
- Anonimización asistida de notas clínicas: combinado con un detector de datos personales, ayuda a localizar menciones clínicas relevantes antes de enmascarar identificadores.
- Búsqueda semántica sobre corpus urológicos: indexar documentos por las entidades detectadas para facilitar recuperación de casos similares.
- Investigación en PLN clínico en español: sirve como baseline afinado para comparar arquitecturas o esquemas de etiquetado en el dominio de próstata.
- Filtrado y triaje de documentación médica: marcar automáticamente informes que contienen entidades de interés (por ejemplo, valores de PSA o metástasis) para revisión prioritaria por especialistas.

## Benchmarks y rendimiento

Únicos datos publicados en la model card (partición de prueba, sin detalle del conjunto):

| Metrica | Valor |
|---|---|
| Precisión | 0,9613 |
| Recall | 0,9681 |
| F1 | 0,9647 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con otros modelos NER en el mismo dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,44 GB para los pesos (109 M de parámetros); en fp16, unos 0,22 GB. El consumo real depende del tamaño de batch y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque para este tamaño las GPU consumer son más que suficientes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna (GTX 1650 en adelante) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: Hugging Face Transformers, pipelines de `token-classification`, ONNX Runtime, TorchScript, o servidores de inferencia como TGI o vLLM (aunque para un encoder pequeño el beneficio de vLLM es limitado).
- Latencia y throughput estimados: no disponibles; para un BERT-base en GPU moderna se espera del orden de milisegundos por secuencia corta, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beto-prostata-ner-mejor-bs16 | 109 M | no disponible | NER clínico (próstata) | no disponible | Hugging Face |
| dccuchile/bert-base-spanish-wwm-cased (BETO) | 110 M | 512 tokens | Modelo base de español (no NER específico) | no disponible en la información | Hugging Face |
| Modelos NER clínicos en español tipo PlanTL/BCN | variable | variable | NER biomédico general | variable | Hugging Face / repos públicos |

No se dispone de datos comparativos de rendimiento en el mismo dataset para estos modelos; la comparación se limita a tamaño, tarea y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre un dataset pequeño y de un dominio concreto (Taller 2, Universidad del Valle), puede sobrerrestringir el vocabulario y fallar ante variantes léxicas no vistas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí puede producir falsos positivos al etiquetar entidades en textos fuera de dominio.
- Limitaciones de contexto e idioma: el modelo base es monolingüe en español y el contexto máximo no está documentado; secuencias largas pueden truncarse.
- Restricciones de licencia: la licencia no está declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveats para producción: no se documentan el esquema de etiquetas, el dataset ni el proceso de validación; las métricas publicadas corresponden a una única partición de prueba y no hay garantía de generalización. Se recomienda validar en el corpus objetivo antes de cualquier despliegue.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido revisado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Santi4914/beto-prostata-ner-mejor-bs16
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Repositorio BETO (GitHub): https://github.com/dccuchile/beto
