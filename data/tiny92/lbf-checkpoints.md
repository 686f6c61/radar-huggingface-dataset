# Tiny92/lbf-checkpoints

## Resumen

`Tiny92/lbf-checkpoints` no es un modelo generativo al uso, sino un repositorio de artefactos de investigación que agrupa checkpoints históricos de traducción automática neuronal (NMT) y predictores de rendimiento denominados LBF, procedentes de una serie de experimentos del autor Tiny92. El repositorio se estructura en directorios versionados por fecha y protocolo (`a7_protocol_matched_20261019_v1`, `diagnostic_studies_20261109_v1`, `qwen_diagnostic_20261116_v1`, `v25_fusion_mechanisms_20261125_v1`, `v26_bootstrap_audit_20261128_v1`) que contienen pesos, código científico, scripts de verificación y predicciones en formato `.npz`.

El material se centra en estudios de diagnóstico sobre tokens débiles ("weak-token screening") en modelos congelados como Qwen3-8B, Mistral-7B-Instruct-v0.3 y Llama-3.1-8B-Instruct, así como en líneas base de frecuencia para NMT en pares como De→En, Zh→En, En→De y Ru→Chv. La relevancia es metodológica: el repositorio documenta protocolos de evaluación, reproducción determinista de salidas fijas y auditorías de bootstrap sobre predicciones retenidas.

El tamaño del repositorio es de 39,2 GB, con licencia e idiomas no declarados en los metadatos de Hugging Face. No se trata de un modelo listo para inferencia conversacional, sino de un paquete de reproducibilidad científica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (incluye checkpoints NMT y estimadores neuronales/Ridge; no se declara arquitectura base) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (los experimentos cubren De→En, Zh→En, En→De y Ru→Chv) |
| Licencia | no disponible en metadatos; el módulo `v25_fusion_mechanisms_20261125_v1` se declara con código sanitizado bajo licencia MIT |
| Formato de pesos | `.npz` para predicciones y arrays numéricos; pesos de modelos en formato no especificado; el módulo Qwen referencia Qwen3-8B en su revisión oficial `b968826d9c46dd6066d109eabc6255188de91218` |

## Arquitectura y entrenamiento

El repositorio no describe una arquitectura de modelo única. Agrupa, por un lado, checkpoints históricos de traducción automática neuronal (incluidos tres checkpoints de continuación NMT en `diagnostic_studies_20261109_v1`) y, por otro, estimadores de rendimiento LBF: seis estimadores neuronales y un fichero de parámetros Ridge en el módulo de diagnóstico Qwen, además de líneas base de frecuencia (Frequency XGBoost y Frequency Ridge) y variantes de fusión multi-fuente como `Quota 64/64`, `Quota 32/96` y `LBF-GlobalQuery`.

Los experimentos se realizan sobre modelos LLM congelados de terceros (Mistral-7B-Instruct-v0.3 con 32k de contexto, Llama-3.1-8B-Instruct con 128k y Qwen3-8B con 152k), sin reentrenarlos ni duplicar sus pesos. El protocolo A7 refitea pares De→En y Zh→En completos y sin offset. La verificación de reproducibilidad es explícita: el módulo Qwen supera 72 comprobaciones numéricas y 4.004 predicciones de test guardadas con tolerancia absoluta de 0,00001 (diferencia máxima observada inferior a 0,00000036). No se declara número de tokens de entrenamiento ni composición de dataset; los datos derivados de corpus permanecen en archivos Zenodo restringidos bajo los términos originales de WMT e IWSLT14/TED.

## Capacidades

- Generación de predicciones numéricas de rendimiento (predictores LBF) sobre entradas retenidas.
- Screening de tokens débiles sobre LLM congelados de tres familias (Mistral, Llama, Qwen).
- Líneas base de frecuencia para NMT en ocho direcciones.
- Retención de cuotas multi-fuente con cuatro semillas y fusión global-query sin identidad.
- Decodificación libre greedy sobre 2.000 frases con estratificación por límites de subpalabra (Qwen3-8B congelado).
- Auditoría estadística mediante bootstrap sobre tablas de resultados (Tablas 19B, 22A y 22C del manuscrito asociado).
- Verificación determinista de releases mediante scripts (`verify_release.py`, `recompute_v25_tables.py`, `recompute_table19b_22c_bootstrap.py`, `replay_summaries.py`).
- No se declaran capacidades de chat, tool calling, agentes, visión ni audio.

## Casos de uso

- Reproducción de experimentos publicados: un investigador puede descargar los `.npz` de predicciones retenidas y ejecutar `recompute_v25_tables.py` para regenerar las tablas del manuscrito sin acceso al corpus original.
- Auditoría de significación estadística: los scripts de bootstrap permiten recalcular intervalos de confianza sobre las predicciones de Task-gram en los tres LLM evaluados.
- Evaluación comparativa de familias de LLM: el módulo v25 permite contrastar el comportamiento de screening de tokens débiles entre Mistral-7B, Llama-3.1-8B y Qwen3-8B bajo un protocolo común.
- Estudio de líneas base para NMT: los baselines Frequency XGBoost y Frequency Ridge sirven como referencia para validar si un estimador neuronal aporta ganancia real sobre métodos simples.
- Análisis de fusión multi-fuente: las variantes de cuota y `LBF-GlobalQuery` permiten estudiar el efecto de la retención de fuentes en tareas de traducción en cuatro direcciones.
- Verificación de integridad de releases: los scripts de checksum y `verify_release.py` son útiles en pipelines de CI para validar artefactos científicos antes de su publicación.
- Docencia y formación en metodología experimental: el repositorio documenta de forma explícita el alcance de cada reproducción (qué se recalcula y qué no), lo que sirve como ejemplo de buenas prácticas de reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye comprobaciones de reproducibilidad numérica (72 comprobaciones en el módulo Qwen, 4.004 predicciones verificadas con tolerancia 0,00001) y resúmenes de evaluación, pero no cifras de MMLU, HumanEval, GSM8K ni equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no distribuye un modelo generativo propio; la inferencia se ejecuta sobre LLM de terceros de 7-8B (Mistral-7B, Llama-3.1-8B, Qwen3-8B) que el usuario debe descargar por separado.
- GPU recomendadas: no disponible. Para los LLM referenciados de 7-8B se requeriría hardware capaz de cargarlos (no especificado en la información).
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: los scripts de verificación y recomputación están diseñados para ejecutarse en CPU (`recompute_v25_tables.py`, `verify_release.py`, `replay_summaries.py`); la extracción de respuestas de los LLM no se reproduce en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo comparable a otros modelos de la misma categoría; es un paquete de artefactos de investigación. Como referencia, los LLM evaluados en sus experimentos son Mistral-7B-Instruct-v0.3, Llama-3.1-8B-Instruct y Qwen3-8B, pero el repositorio no contiene sus pesos ni ofrece una comparativa de rendimiento entre ellos más allá de los resúmenes de evaluación mencionados.

## Limitaciones y advertencias

- No es un modelo desplegable: no hay pipeline, arquitectura ni pesos de un modelo generativo propio declarados; los pesos de los LLM referenciados viven en sus repositorios oficiales.
- Licencia no declarada en los metadatos de Hugging Face; solo el módulo `v25_fusion_mechanisms_20261125_v1` se identifica como código sanitizado bajo MIT. El uso comercial del resto de artefactos no está claro.
- Los datos derivados de corpus (entradas numéricas, etiquetas, hipótesis de traducción a nivel de frase) permanecen en archivos Zenodo restringidos sujetos a los términos de WMT e IWSLT14/TED, por lo que no todo el material es públicamente descargable.
- Las comprobaciones de reproducibilidad no reejecutan la extracción de respuestas de Qwen, la construcción de datos crudos ni el ajuste de estimadores; solo validan salidas fijas.
- El repositorio no declara idiomas soportados ni sesgos conocidos; los experimentos cubren únicamente los pares De→En, Zh→En, En→De y Ru→Chv.
- El tamaño de 39,2 GB y la estructura de directorios versionados por fecha implican que partes del contenido pueden quedar obsoletas respecto a releases posteriores; el README indica que los checkpoints A7 nuevos no reemplazan a sus modelos de referencia.
- Riesgo de alucinación: no aplica como modelo generativo, pero los predictores LBF y los estimadores deben interpretarse dentro del dominio de los datos retenidos; no se declara generalización fuera de ese ámbito.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tiny92/lbf-checkpoints
- Nota de release A7 (referenciada en la model card): `A7_RELEASE.md` dentro del repositorio
- Zenodo A7: https://doi.org/10.5281/zenodo.23486345
- Zenodo estudios de diagnóstico: https://doi.org/10.5281/zenodo.24063511
- Zenodo módulo Qwen: https://doi.org/10.5281/zenodo.24283484
- Zenodo módulo v25: https://doi.org/10.5281/zenodo.24530608
- Zenodo concepto: https://doi.org/10.5281/zenodo.21138390
- Qwen3-8B (revisión fijada): https://huggingface.co/Qwen/Qwen3-8B (revisión `b968826d9c46dd6066d109eabc6255188de91218`)
- Mistral-7B-Instruct-v0.3: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Llama-3.1-8B-Instruct: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
