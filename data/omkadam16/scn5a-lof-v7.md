# OmKadam16/scn5a-lof-v7

## Resumen

`scn5a-lof-v7` (identificado como `scn_gof_v7` en la model card) es un modelo de prediccion del efecto de variantes (variant-effect prediction) sobre el canal de sodio cardiaco SCN5A (Nav1.5, UniProt Q14524), desarrollado por OmKadam16. No es un modelo generativo en el sentido habitual: el artefacto publicado es una tabla precomputada de puntuaciones para las 38.304 variantes missense de SCN5A, acompanada de un motor en Rust que permite consultar cualquier variante en unos 15 ms.

El modelo combina nueve ingredientes (incluyendo ESM-2 650M/3B, cinco modelos ESM-1v, AlphaMissense, gnomAD v4.1 y estructura AlphaFold) mediante un stacker entrenado sobre 272 mediciones de corriente de la literatura (Kroncke 2020, O'Neill 2026). Produce tres salidas: `lof_score` (puntuacion de ranking, no probabilidad), `fraction_normal_current` (estimacion funcional comprimida y preservadora de rango) y un flag `in_training` para distinguir variantes vistas en entrenamiento.

Su relevancia radica en la velocidad de consulta frente a ejecutar los modelos de lenguaje de proteinas directamente (33 s por variante en CPU para ESM-2 650M), en la apertura de pesos y codigo (CC BY 4.0) y en la exposicion via servidor MCP para agentes. El rendimiento en el conjunto de test bloqueado (88 variantes) es de AUROC 0,862, estadisticamente empatado con AlphaMissense (0,844) y por debajo del umbral pre-registrado de 0,90.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stacker (ensemble) sobre features de ESM-2 650M/3B, cinco modelos ESM-1v, AlphaMissense, gnomAD v4.1, AlphaFold y mediciones de literatura |
| Parametros totales | No disponible (el artefacto es una tabla de scores; los modelos base incluyen ESM-2 650M y 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (prediccion por variante puntual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de biologia computacional) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Tabla CSV (`scn5a_scores.csv`, `scn5a_scores_annotated.csv`) y `bundle.json` con cabezas ESM plegadas, stacker y referencias de percentil |

## Arquitectura y entrenamiento

El modelo no es una red neuronal unica entrenada de extremo a extremo, sino un stacker que combina nueve ingredientes: representaciones de ESM-2 en dos tamanos (650M y 3B), cinco modelos ESM-1v, puntuaciones de patogenicidad de AlphaMissense, frecuencias alelicas de gnomAD v4.1, informacion estructural de AlphaFold (AF-Q14524) y mediciones de corriente de la literatura. El stacker se ajusto sobre 272 mediciones de corriente pico (Kroncke 2020 y O'Neill 2026), y el mapa isotonico que produce `fraction_normal_current` se calibro sobre esas mismas mediciones.

La evaluacion se realizo sobre 88 variantes en un conjunto de test bloqueado (33 con perdida de funcion, 55 sin ella), con bloques de 20 residuos nunca vistos en entrenamiento. El conjunto de test se reutilizo entre versiones v6 y v7, lo que la propia model card senala como caveat. La etiqueta "likely loss of function / likely tolerated" fue eliminada en esta version porque solo detectaba 7 de las 33 variantes LoF del test (sensibilidad del 21%); en su lugar se reportan categorias de evidencia descriptivas basadas en `fraction_normal_current`.

La innovacion tecnica destacable es la implementacion en Rust puro del motor de inferencia (ESM-2 650M y ESM-1v) y de la consulta de tabla, con una discrepancia maxima respecto a los scores almacenados de 0,0011 (cabeza ESM-2 650M) y 0,019 (ESM-1v LLR), dentro del ruido de media precision de la ejecucion en GPU.

## Capacidades

- Prediccion de efecto de variantes missense para SCN5A: puntuacion `lof_score` (ranking, no probabilidad) y percentil asociado.
- Estimacion funcional cuantitativa (`fraction_normal_current`) como proxy comprimido de corriente pico relativa a wild type.
- Consulta de cualquier variante en aproximadamente 15 ms mediante lookup en Rust.
- Categorizacion de evidencia en tres niveles: senal fuerte de corriente reducida (<= 0,5), incierto / borderline (0,5-0,8) y sin senal fuerte (> 0,8).
- Servidor MCP con herramientas `score_scn5a_variants`, `scn5a_model_info` y `live_esm_components` (opcional, recalcula solo los dos ingredientes ESM en Rust).
- Procesamiento por lotes con manejo de errores por variante (una variante invalida no interrumpe el lote).
- Soporte de numeracion MANE (`--mane`) y parsers de variantes en formato `R1193Q` y `p.Arg1193Gln`.
- Explorador interactivo con vista 3D de estructura en Hugging Face Spaces.

## Casos de uso

- **Priorizacion de variantes en investigacion genomica**: dado un listado de variantes missense de SCN5A obtenido de un panel o exoma, consultar la tabla para ordenar candidatos por `lof_score` y percentil antes de disenar experimentos funcionales, aprovechando los 15 ms por variante frente a los 33 s de ejecutar ESM-2 650M en CPU.
- **Integracion en pipelines de anotacion**: incorporar el motor Rust o la lectura directa del CSV en un pipeline bioinformatico para anadir columnas `lof_score`, `fraction_normal_current` y categoria de evidencia a las variantes de SCN5A, con el flag `in_training` para filtrar variantes vistas en entrenamiento.
- **Agentes conversacionales con acceso a herramientas (MCP)**: exponer el servidor MCP a un agente compatible (Claude u otros) para que un investigador pueda preguntar por variantes concretas y recibir score, percentil, categoria y caveats sin salir del flujo de conversacion.
- **Analisis de variantes en cohortes de canalopatias**: combinar las puntuaciones con frecuencia alelica de gnomAD v4.1 ya integrada en el modelo para separar variantes raras con senal fuerte de corriente reducida de variantes comunes o con senal debil, siempre como evidencia de investigacion.
- **Revision de literatura asistida**: usar `fraction_normal_current` como estimacion cuantitativa preliminar para comparar variantes reportadas en estudios de corriente pico, teniendo en cuenta que en el rango 0,65-0,77 la prediccion sobreestima la corriente medida (que fue de aproximadamente 0,50).
- **Exploracion estructural interactiva**: emplear el Hugging Face Space con vista 3D para visualizar variantes sobre la estructura AF-Q14524 y contextualizar su localizacion en el canal antes de priorizar estudios funcionales.
- **Prototipado de modelos de efecto de variantes**: reutilizar el codigo de `genomic-model-zoo` (`python -m zoo.jobs.release_v7`) como plantilla para construir tablas precomputadas similares en otros genes con mediciones funcionales disponibles.

## Benchmarks y rendimiento

Evaluacion sobre 88 variantes en test bloqueado (33 LoF, 55 no LoF; bloques de 20 residuos nunca vistos en entrenamiento):

| Modelo | AUROC | IC 95% |
|---|---|---|
| Este modelo (`scn5a-lof-v7`) | 0,862 (0,8617 recalculado) | 0,778-0,934 |
| AlphaMissense | 0,844 | 0,751-0,919 |
| ESM-2 650M head | 0,770 | 0,664-0,864 |

Rendimiento por categoria de evidencia (descriptivo, n = 88):

| Categoria | `fraction_normal_current` | Comportamiento en test |
|---|---|---|
| Senal fuerte de corriente reducida | <= 0,5 | 7 de 7 fueron LoF; detecto solo 7 de 33 LoF (alta especificidad, baja sensibilidad) |
| Incierto / borderline | 0,5-0,8 | 18 de 28 fueron LoF |
| Sin senal fuerte | > 0,8 | 8 de 53 fueron LoF; no es evidencia de funcion normal |

Correlacion de rango de `fraction_normal_current` con corriente medida: 0,52. El modelo no alcanzo el umbral pre-registrado de AUROC 0,90. La comparacion con AlphaMissense es un empate estadistico segun el propio autor.

## Requisitos de hardware

- **Inferencia por lookup**: practicamente sin requisitos de GPU; la consulta sobre la tabla CSV o mediante el motor Rust tarda aproximadamente 15 ms por variante en CPU.
- **Ejecucion directa de los modelos base** (no requerida para el uso normal): ESM-2 650M en CPU tarda aproximadamente 33 s por variante y ESM-1v aproximadamente 5 s por variante, segun la model card.
- **Herramienta `live_esm_components` del servidor MCP**: recalcula los dos ingredientes ESM en Rust puro; requiere las carpetas exportadas (`scripts/export_esm_safetensors.py`) y es lenta en CPU.
- **GPU recomendadas**: no disponible en la informacion proporcionada; el uso normal no necesita GPU.
- **Despliegue**: motor Rust (`cd engine && cargo build --release`), lectura directa del CSV, servidor MCP en Python (`mcp_server/scn5a_server.py`) y Hugging Face Space interactivo.
- **Latencia y throughput**: aproximadamente 15 ms por consulta de variante en el motor Rust; no se han publicado cifras de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura | AUROC en el test del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `scn5a-lof-v7` | Tabla precomputada + stacker | 38.304 variantes missense de SCN5A | 0,862 | CC BY 4.0 | Hugging Face, codigo en GitHub, Space, servidor MCP |
| AlphaMissense | Tabla precomputada de patogenicidad | Genoma humano (missense) | 0,844 en este test | CC BY 4.0 | Google DeepMind |
| ESM-2 650M head | Modelo de lenguaje de proteinas con cabeza | Cualquier proteina | 0,770 en este test | MIT (ESM-2) | Meta AI |

La ventaja diferencial de `scn5a-lof-v7` frente a AlphaMissense es que anade una estimacion funcional cuantitativa (`fraction_normal_current`) y acceso via agente (MCP), ademas de codigo abierto para reproduccion. Frente a ejecutar ESM-2 o ESM-1v directamente, la ganancia es de velocidad (15 ms frente a 33 s y 5 s por variante en CPU) y de agregacion de nueve ingredientes en una sola puntuacion. No se dispone de otros modelos especificos de SCN5A en la informacion proporcionada para comparar.

## Limitaciones y advertencias

- **No es una interpretacion clinica**: la model card indica explicitamente que las predicciones son solo para investigacion, no para diagnostico, y no constituyen evidencia de que una variante sea patogenica o benigna.
- **`lof_score` no es una probabilidad**: es una puntuacion de ranking; solo `lof_percentile` tiene interpretacion de rango.
- **`fraction_normal_current` no esta calibrada clinicamente**: en el rango 0,65-0,77 sobreestima la corriente (medida real de aproximadamente 0,50) y su correlacion de rango con corriente medida es 0,52.
- **Baja sensibilidad**: la categoria de senal fuerte detecto solo 7 de 33 variantes LoF del test (21%); la etiqueta binaria anterior fue eliminada por este motivo.
- **"Sin senal fuerte" no implica funcion normal**: 8 de 53 variantes de esa categoria resultaron LoF en el test.
- **Solo modela perdida de funcion**: la ganancia de funcion no esta modelada; LoF se define como corriente pico <= 50% de wild type.
- **Variantes en entrenamiento**: 385 variantes tienen `in_training = true` y sus scores son in-sample y optimistas; deben filtrarse en evaluaciones.
- **Test reutilizado**: el conjunto de test bloqueado se uso en v6 y v7, por lo que las cifras son descriptivas y no un clasificador validado.
- **Umbral no alcanzado**: el AUROC de 0,862 queda por debajo del umbral pre-registrado de 0,90.
- **Cobertura limitada**: solo SCN5A y solo variantes missense (38.304); no cubre indels, splicing ni otros genes.
- **Licencia CC BY 4.0**: permite uso comercial con atribucion; la tabla es una obra derivada que requiere atribuir AlphaFold, AlphaMissense, gnomAD, Kroncke 2020, O'Neill 2026, ESM-2 y ESM-1v segun la model card.
- **Dependencia de datos de terceros**: la calidad de las puntuaciones hereda las limitaciones de AlphaMissense, gnomAD v4.1 y las mediciones de literatura que componen el ensemble.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmKadam16/scn5a-lof-v7
- Explorador interactivo con vista 3D: https://huggingface.co/spaces/OmKadam16/scn5a-lof-scores
- Codigo y reproduccion: https://github.com/OmKadam16/genomic-model-zoo
- Figura de velocidad: https://raw.githubusercontent.com/OmKadam16/genomic-model-zoo/main/kaggle_pkg/figures/speed.png
- Figura de precision: https://raw.githubusercontent.com/OmKadam16/genomic-model-zoo/main/kaggle_pkg/figures/accuracy.png
- Referencias citadas en la model card: Jumper et al. 2021 (AlphaFold), Varadi et al. 2022 (AlphaFold DB), Cheng et al. 2023 (AlphaMissense), Karczewski et al. / Chen et al. (gnomAD v4.1), Kroncke et al. 2020, O'Neill et al. 2026, ESM-2 y ESM-1v (Meta AI).
