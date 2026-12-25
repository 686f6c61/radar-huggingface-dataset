# salestra/icd11-text2code-starter

## Resumen

`salestra/icd11-text2code-starter` no es un modelo de lenguaje entrenado, sino un repositorio de recursos de arranque para investigacion sobre codificacion automatica de texto clinico a la clasificacion ICD-11 de la OMS. Lo publica el usuario `salestra` en Hugging Face y contiene un script de exportacion (`export_mms.py`) de la linearizacion MMS de ICD-11 mediante la API oficial, junto con una recopilacion comentada de conjuntos de datos de evaluacion publicos y verificados.

El problema que aborda es la asignacion automatica de codigos ICD-11 a partir de texto clinico, una tarea distinta de la clasificacion multietiqueta clasica sobre ICD-10: los codigos raiz se combinan con codigos de extension en clusters de post-coordinacion sujetos a reglas de sancion, con millones de combinaciones validas. La model card senala que no existe ningun sistema publicado que haga prediccion end-to-end de clusters con decodificacion restringida por legalidad, ni un corpus publico con anotaciones nativas de cluster.

Es relevante ahora porque la linearizacion de ICD-11 se actualiza aproximadamente cada cuatro meses y porque los recursos de evaluacion existentes (benchmark en seis idiomas, piloto de West China, MIMIC-SR-ICD11, MAX-EVAL-11) permiten fijar lineas base reproducibles. El repositorio no incluye pesos, arquitectura ni datos de entrenamiento propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo entrenado; incluye un script de exportacion de la linearizacion MMS de ICD-11) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la API de ICD-11 sirve etiquetas en 14 o mas idiomas; el script admite el parametro `--language`) |
| Licencia | no disponible para el repositorio; los datos de la OMS citados se distribuyen bajo CC BY-ND 3.0 IGO |
| Formato de pesos | no disponible (el script genera un fichero JSONL con codigo, titulo, URI, padres y marcas de hoja/codificable) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento descritos en la informacion disponible. El componente tecnico principal es `export_mms.py`, portado del cliente de referencia de la OMS (`ICD-API/Python-samples`), que consulta la API oficial de ICD-11 para extraer la linearizacion MMS: codigo, titulo, URI, entidades padre y marcas de hoja o codificable. El script es reanudable, aplica limitacion de tasa y dispone de un modo de prueba con `--limit` (50 entidades en aproximadamente un minuto; la exportacion completa abarca unas 17.000 entidades en una o dos horas).

La model card describe la hoja de ruta experimental propuesta: solicitud de credenciales en PhysioNet para regenerar las etiquetas de MIMIC-SR-ICD11, exportacion completa de MMS por idioma con indexacion de recuperacion mediante SBERT, lineas base con adaptadores tipo PLM-ICD, re-ranking LL-Rank (arXiv 2511.05485) y LLM en zero-shot con recuperacion sobre la API de la OMS, y como contribucion final decodificacion de clusters restringida por legalidad validada contra las reglas de sancion de ICD-API.

## Capacidades

- Exportacion de la linearizacion MMS de ICD-11 en JSONL mediante la API oficial, con soporte de reanudacion y limitacion de tasa.
- Extraccion de etiquetas en varios idiomas mediante el parametro `--language` (zh, es, fr, ru, ar, entre otros).
- Flag `--with-definitions` para indexacion interna de textos de definicion, con restriccion explicita de no redistribuirlos.
- Recopilacion documentada de conjuntos de evaluacion publicos: benchmark en seis idiomas (Tajima et al., NEJLT 2026), piloto West China (Ming et al., Sci Rep 2026), MIMIC-SR-ICD11 (Wu et al., ML4H 2025) y MAX-EVAL-11.
- Referencia a vocabularios de etiquetas y sinonimos: `manjunathshiva/ICD11-Clinical-Terminology` (34.700 codigos MMS, Apache-2.0) y `seanfarrell/ICD-11_synonyms`.
- No es un modelo generativo: no ofrece generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente.

## Casos de uso

- Construccion de un indice de recuperacion de codigos ICD-11: exportar la MMS completa y embeber codigo y titulo con SBERT para servir como recuperador en un pipeline de codificacion automatica.
- Linea base de evaluacion reproducible: usar el manifiesto de 300 entidades hoja del benchmark en seis idiomas (DOI 10.5281/zenodo.20522937) para medir cualquier sistema de codificacion sobre la misma referencia.
- Investigacion sobre post-coordinacion: el piloto de West China (25.879 pacientes, 137.998 codigos duales, 41,1 % con post-coordinacion y hasta 8 codigos por cluster) sirve como medida empirica del tamano real de la tarea de clusters.
- Generacion de etiquetas a escala para entrenamiento: aplicar el pipeline de MIMIC-SR-ICD11 a los 119.000 autoinformes de MIMIC-IV con credenciales de PhysioNet y mapeo ICD-9 a ICD-10 a ICD-11.
- Evaluacion jerarquica de sistemas de codificacion: usar MAX-EVAL-11 (10.000 resumenes de MIMIC-III, puntuacion parcial jerarquica en 5 niveles) porque el mejor resultado publicado es 0,433 ponderado con exact match de 0 a 4,8 %.
- Prototipado de decodificacion restringida por legalidad: consumir las reglas de sancion de la API oficial para validar combinaciones de codigos raiz y extension antes de emitir un cluster.
- Planificacion de tesis doctoral o proyecto de investigacion: la model card documenta lagunas verificadas y ausencias de datos (corpus clinicos en finlandes, turco y espanol no publicos; todos los corpus de hospitales chinos son "data on request").

## Benchmarks y rendimiento

El repositorio no publica resultados de benchmarks propios. La informacion disponible incluye cifras de terceros citadas en la model card:

| Referencia | Metrica | Valor |
|---|---|---|
| MAX-EVAL-11 | Puntuacion ponderada jerarquica (mejor publicada) | 0,433 |
| MAX-EVAL-11 | Exact match | 0 - 4,8 % |
| West China ICD-11 pilot | Proporcion de codigos con post-coordinacion | 41,1 % |
| West China ICD-11 pilot | Codigos por cluster (maximo) | 8 |
| West China ICD-11 pilot | Tamano del corpus | 25.879 pacientes, 137.998 codigos |

## Requisitos de hardware

- El repositorio no requiere GPU: el unico componente ejecutable es `export_mms.py`, que consume la API HTTP de la OMS y escribe JSONL en disco. Necesita credenciales de cliente de `icd.who.int/icdapi` exportadas como `WHO_CLIENT_ID` y `WHO_CLIENT_SECRET`.
- Tiempo de ejecucion: aproximadamente un minuto para 50 entidades con `--limit`; de una a dos horas para la exportacion completa de unas 17.000 entidades.
- Espacio en disco: no disponible; el fichero resultante es un JSONL con una linea por entidad.
- Inferencia de modelos: no aplica, ya que el repositorio no incluye pesos.
- Opciones de despliegue: ejecucion directa con Python desde el repositorio de Hugging Face; para las lineas base propuestas (adaptadores PLM-ICD, SBERT, LLM) la model card no especifica requisitos de hardware.
- Latencia y throughput: limitados por la API oficial de ICD-11 y por la limitacion de tasa implementada en el script.

## Comparativa con modelos similares

No hay modelos comparables en sentido estricto: el repositorio es un kit de recursos, no un modelo. Se comparan a continuacion los recursos de datos y codigo citados en la model card:

| Recurso | Tipo | Escala | Acceso | Licencia |
|---|---|---|---|---|
| `salestra/icd11-text2code-starter` | Repositorio de script y hoja de ruta | ~17.000 entidades MMS exportables | Publico | no disponible |
| Benchmark en seis idiomas (Zenodo 20522937) | Datos de evaluacion | 300 entidades hoja MMS 2025-01 | Publico | no disponible |
| MIMIC-SR-ICD11 | Datos derivados | 119.000 autoinformes MIMIC-IV | Credenciales PhysioNet | no disponible |
| MAX-EVAL-11 | Datos de evaluacion | 10.000 resumenes MIMIC-III | Gated en Hugging Face | no disponible |
| `manjunathshiva/ICD11-Clinical-Terminology` | Vocabulario de etiquetas | 34.700 codigos MMS | Publico | Apache-2.0 |

## Limitaciones y advertencias

- Licencia del repositorio no declarada en la informacion disponible; hay que verificar las condiciones antes de uso comercial.
- Los datos de la OMS bajo CC BY-ND 3.0 IGO permiten redistribuir codigos, URI y titulos, pero no los textos de definicion; el flag `--with-definitions` es solo para indexacion interna.
- La linearizacion MMS cambia aproximadamente cada cuatro meses, por lo que cualquier indice o modelo entrenado sobre una version concreta (por ejemplo 2025-01) queda desactualizado con rapidez.
- No existe corpus publico con anotaciones nativas de cluster ni sistema publicado de decodificacion restringida por legalidad; las cifras de exact match en ICD-11 son muy bajas (0 a 4,8 % en MAX-EVAL-11), de modo que debe informarse la puntuacion jerarquica.
- Los corpus clinicos en finlandes, turco y espanol no estan publicamente disponibles, y los corpus hospitalarios chinos se distribuyen bajo peticion.
- CodiEsp y NTCIR MedNLP son analogos de ICD-10, no de ICD-11, y no son directamente transferibles.
- Requiere credenciales de la API de la OMS y, para MIMIC, credenciales de PhysioNet con plazos de aprobacion largos.
- No hay datos sobre sesgos, alucinacion o rendimiento multilingue porque el repositorio no incluye un modelo evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/salestra/icd11-text2code-starter
- Cliente de referencia de la OMS: https://github.com/ICD-API/Python-samples
- Registro en la API de ICD-11: https://icd.who.int/icdapi
- Benchmark en seis idiomas (Zenodo): https://doi.org/10.5281/zenodo.20522937
- Piloto West China (Sci Rep 2026): https://doi.org/10.1038/s41598-026-56119-y
- MIMIC-SR-ICD11 (arXiv 2511.05485): https://arxiv.org/abs/2511.05485
- Repositorio de MIMIC-SR-ICD11: https://github.com/woqingdoua/MIMIC-SR-ICD11
- MAX-EVAL-11: https://huggingface.co/datasets/mas-namtla/max-eval-11
- Vocabulario ICD-11: https://huggingface.co/datasets/manjunathshiva/ICD11-Clinical-Terminology
- Sinonimos ICD-11: https://huggingface.co/datasets/seanfarrell/ICD-11_synonyms
- Embeedings SBERT MMS 2025-01 (Dryad): https://doi.org/10.5061/dryad.tdz08kqc1
