# turkerberkdonmez/TUSGPT-Decide-Reranker

## Resumen

TUSGPT-Decide Reranker es un modelo de *reranking* orientado a la codificación clínica en turco, publicado por el usuario turkerberkdonmez sobre el modelo base BILGEM-AI/Bilge-embedding-1B. Su tarea es reordenar candidatos de códigos ICD-10 (y códigos de morfología oncológica) a partir de un caso clínico escrito en turco, de modo que los códigos más plausibles aparezcan primero entre los cerca de 8.933 códigos de diagnóstico y 1.384 códigos de lesión del catálogo SKRS del Ministerio de Salud turco.

El modelo se entrenó con 252.784 casos sintéticos en turco derivados de 15.799 entradas del catálogo SKRS (16 casos por código para entrenamiento, dos para validación y dos para test, hasta un total de 315.980 casos en el archivo). La pipeline declarada en el Hub es `feature-extraction` y el modelo combina una fase de recuperación semántica mediante el modelo de embeddings Bilge-embedding-1B con una fase posterior de reordenación basada en la coocurrencia de hallazgos.

Su relevancia radica en que cubre un nicho poco atendido: la normalización de texto clínico turco a códigos ICD-10 con un modelo de casi 2.000 millones de parámetros, distribuido también en formato GGUF y con una aplicación de escritorio que ejecuta la inferencia en local para no enviar datos de pacientes a servidores. El modelo se declara de uso exclusivamente investigador y su licencia es la Bilge Community License 1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo derivado de Bilge-embedding-1B; la model card no detalla la arquitectura interna) |
| Parámetros totales | 1.964.535.388 (según metadatos del Hub) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens (según la información de la model card) |
| Tipos de cuantización | GGUF (versión Direct GGUF publicada en repositorio separado; niveles concretos no disponibles) |
| Idiomas soportados | Turco (código `tr`) |
| Licencia | Bilge Community License 1.0 (`bilge-community-1.0`, etiquetada como `other` en el Hub) |
| Formato de pesos | Safetensors y GGUF (tamaño del repositorio: 15,2 GB) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura del transformer subyacente, pero sí el procedimiento de *reranking*: primero se compara el texto del caso con los ejemplos de entrenamiento mediante Bilge-embedding-1B para recuperar candidatos semánticamente próximos y, a continuación, se reordenan esos candidatos atendiendo a cómo coocurren los hallazgos clínicos en el caso. El modelo base es un modelo de embeddings de aproximadamente 1.000 millones de parámetros según su nombre, y el checkpoint final declara 1.964.535.388 parámetros en los metadatos del Hub.

El entrenamiento se realizó con 252.784 casos clínicos sintéticos en turco generados a partir de las 15.799 entradas del catálogo SKRS, con 20 casos por entrada (algunos redactados en primera persona del paciente o de un familiar y otros como historias clínicas detalladas), lo que da un archivo total de 315.980 casos. El reparto es de 16 casos por código para entrenamiento y dos por código para validación y test. No se indica en la documentación disponible si se aplicaron técnicas de RLHF, DPO u otras fases de alineación, ni el número de tokens totales procesados.

## Capacidades

- Reordenación de candidatos ICD-10 para casos clínicos escritos en turco, con salida por defecto de los cinco primeros candidatos con sus nombres en turco.
- Selección entre 8.933 códigos de diagnóstico y 1.384 códigos de lesión del catálogo SKRS.
- Manejo de texto clínico en distintos registros: relatos en primera persona del paciente o de un familiar y descripciones clínicas detalladas.
- Coincidencia de términos médicos y hallazgos mediante representaciones de embeddings (Bilge-embedding-1B).
- Integración con la aplicación de escritorio TUSGPT-Decide, que añade códigos de morfología oncológica desde el catálogo local SKRS cuando el filtro está desactivado.
- Ejecución local y offline en la aplicación de escritorio tras la primera descarga.
- Capacidades de generación de texto, razonamiento general, código, matemáticas, visión, tool calling, agentes o modo de razonamiento: no disponibles (el modelo está orientado a *feature extraction* y *reranking*).

## Casos de uso

- Ayuda a la codificación clínica en hospitales turcos: dado un episodio narrado en turco, el modelo devuelve los códigos ICD-10 más plausibles para revisión humana, lo que reduce el tiempo de búsqueda manual en el catálogo SKRS de 10.317 códigos.
- Investigación en clasificación de enfermedades: permite estudiar qué códigos se activan ante un caso sintético o anonimizado y comparar el comportamiento del modelo con el de un codificador humano.
- Normalización de registros de texto libre: un pipeline de investigación puede usar el modelo para asignar códigos candidatos a notas clínicas y después validar los resultados con reglas o con un revisor.
- Extracción de códigos de morfología oncológica: en la aplicación de escritorio, con el filtro desactivado, el modelo complementa los códigos ICD-10 con códigos de morfología del catálogo SKRS local, útil en registros de tumores.
- Procesamiento confidencial de datos clínicos en local: la aplicación de escritorio ejecuta la inferencia en el dispositivo y no envía el texto a servidores, lo que permite trabajar con casos reales en entornos con restricciones de privacidad.
- Docencia y formación de codificadores: el modelo puede usarse en demos (por ejemplo, en el Space de Hugging Face con casos ficticios) para mostrar por qué un conjunto de códigos resulta prioritario ante un cuadro clínico concreto.
- Despliegue en un entorno de investigación offline: el formato GGUF y la aplicación de escritorio permiten usar el modelo en equipos sin conexión tras la descarga inicial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card ofrece ejemplos cualitativos de resultados (por ejemplo, los diez primeros candidatos para un caso de diarrea y pérdida de peso: C88.1, M9762/3, C88.3, R60, R60.9, K90.1, C88.0, C88.2, B81.1, D47.2), pero no tablas comparativas con métricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 1.964.535.388 parámetros, una cuantización de 16 bits requeriría aproximadamente 4 GB de memoria solo para los pesos, y las cuantizaciones GGUF reducen ese requisito en proporción al número de bits por parámetro.
- GPU recomendadas: no disponibles en la documentación. Los ejemplos de la model card indican que el modelo BF16 se ejecutó en la CPU de un ordenador, lo que sugiere que la inferencia no exige GPU.
- Cabe en GPU de consumo: probablemente sí para cuantizaciones GGUF, dado el tamaño del modelo; la información disponible no especifica modelos concretos.
- Opciones de despliegue: aplicación de escritorio TUSGPT-Decide (con inferencia local y ejecución offline tras la primera descarga), archivos GGUF distribuidos en el repositorio TUSGPT-Decide-GGUF, y los Space de Hugging Face para demos en línea.
- Latencia y throughput estimados: no disponibles. La model card advierte de que la primera respuesta en el Space puede tardar más de lo habitual.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de *reranking* clínico en turco, ni métricas comparativas del propio modelo frente a alternativas.

## Limitaciones y advertencias

- Uso exclusivamente investigador: la model card indica que el modelo es para investigación y que la ordenación de candidatos no representa una probabilidad de enfermedad.
- Riesgo de errores clínicos: el modelo genera candidatos y no diagnósticos; la decisión final debe recaer en profesionales sanitarios.
- Sesgos derivados de datos sintéticos: el entrenamiento se basa en casos generados a partir del catálogo SKRS, no en registros clínicos reales, por lo que puede reflejar la distribución y los sesgos de ese catálogo.
- Limitación de idioma: solo turco; no hay soporte declarado para otros idiomas.
- Limitación de contexto: 2.048 tokens, lo que restringe la longitud de las notas clínicas que pueden introducirse.
- Privacidad: los demos alojados en Hugging Face envían el texto al servidor, por lo que deben usarse solo casos ficticios; solo la aplicación de escritorio mantiene los datos en local.
- Licencia: Bilge Community License 1.0, etiquetada como `other` en el Hub; las condiciones de uso comercial no se detallan en la información disponible y deben consultarse antes de cualquier despliegue en producción.
- Madurez: se trata de una publicación reciente (creada el 2026-12-30) con cero descargas y cero *likes*, sin benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkerberkdonmez/TUSGPT-Decide-Reranker
- Demo del reranker: https://huggingface.co/spaces/turkerberkdonmez/TUSGPT-Decide-Reranker-Demo
- Comparador de modelos: https://huggingface.co/spaces/TUSGPT-Labs/TUSGPT-Decide
- Repositorio GitHub de la aplicación de escritorio: https://github.com/turkerbdonmez/TUSGPT-Decide/releases/latest
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge: https://bilge.gov.tr/license
- Fichero de licencia en el repositorio: https://huggingface.co/turkerberkdonmez/TUSGPT-Decide-Reranker/blob/main/LICENSE
- Versión GGUF: https://huggingface.co/turkerberkdonmez/TUSGPT-Decide-GGUF
- Clasificación de morfología oncológica de la OMS: https://www.who.int/standards/classifications/other-classifications/international-classification-of-diseases-for-oncology/
