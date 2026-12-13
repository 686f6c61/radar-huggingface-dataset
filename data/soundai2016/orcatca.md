# soundai2016/orcatca

## Resumen

OrcaTCA es un conjunto de artefactos de investigacion publicado por el usuario soundai2016 en Hugging Face, orientado a la deteccion acustica de orcas (killer whales) y al analisis de transferencia entre dominios subacuaticos. No se trata de un modelo de lenguaje generativo, sino de un paquete de pesos de PyTorch especificos del proyecto, resultados de analisis y manifiestos de verificacion, derivados del archivo DCLDE (una coleccion de referencia de acustica marina). El repositorio ocupa 1,2 GB e incluye 18 checkpoints `best.pt`, 107 ficheros de resultados y 705 ficheros de ejecuciones de entrenamiento.

El interes del artefacto es metodologico: documenta un estudio de transferencia con metricas de pAUC macro, tasas de falsos positivos a nivel de ventanas de cinco segundos y analisis de brecha de transferencia entre sitios. Los resultados publicados muestran variantes con MixStyle (natural_coarse, natural, natural_subtype y natural_threeclass) con valores de macro_pAUC entre 0,779 y 0,810, siendo la variante `natural_subtype_mixstyle` la de mayor rendimiento registrado.

La ficha se limita a lo que el autor declara en la model card y en los ficheros de resultados citados. No hay informacion sobre arquitectura de red, numero de parametros, contexto de audio ni proceso de entrenamiento mas alla de las referencias a ejecuciones y checkpoints. Cualquier uso en produccion exigiria inspeccionar los checkpoints y los scripts del repositorio, que no se describen en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoints de PyTorch especificos del proyecto) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se describe un modelo MoE) |
| Longitud de contexto | no disponible (las metricas se calculan sobre ventanas de 5 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card declara `language: en` para la documentacion, no para el modelo) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best.pt`), 18 checkpoints; metadatos en `model_index.csv` y `release_manifest.json` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura de red de los checkpoints. Lo que si se documenta es la organizacion del entrenamiento: 705 ficheros en `runs/` con ejecuciones y checkpoints, 80 ficheros en `state/` (excluyendo directorios `cache/`) y 18 checkpoints `best.pt` localizados en `semantic230_20261029T160625Z_9e1b11a8`. El autor advierte explicitamente que un unico checkpoint no representa la media del estudio a traves de ejecuciones y semillas, lo que implica un diseno experimental con multiples folds y seeds.

El entrenamiento se enmarca en el archivo DCLDE y emplea variantes de MixStyle para aumentar la robustez frente al cambio de dominio: `natural_coarse_mixstyle`, `natural_mixstyle`, `natural_subtype_mixstyle` y `natural_threeclass_mixstyle`. El analisis de transferencia se realiza a una tasa de falsos positivos de origen del 1 % y se valida contra hashes SHA256 registrados. Las metricas se calculan sobre ventanas anotadas de cinco segundos; el autor aclara que la tasa de falsos positivos no equivale al numero de alarmas por hora.

## Capacidades

- Deteccion acustica de orcas en grabaciones subacuaticas, evaluada sobre ventanas anotadas de cinco segundos.
- Analisis de transferencia entre dominios (sitios de grabacion) con metricas de pAUC macro y brecha de transferencia.
- Clasificacion con variantes de etiquetado: binaria, coarse, subtype y threeclass, segun las variantes MixStyle evaluadas.
- Soporte de evaluacion con tasa de falsos positivos de origen fijada al 1 %.
- Verificacion de integridad de artefactos mediante SHA256 (`model_index.csv`, `release_manifest.json`).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.
- No se documentan capacidades multilingues ni modo de razonamiento con etiquetas think.

## Casos de uso

- Monitorizacion acustica pasiva de cetaceos: los checkpoints pueden emplearse para puntuar ventanas de cinco segundos de audio subacuatico y priorizar revision humana en estudios de presencia de orcas, dado que el proyecto se entrena sobre el archivo DCLDE.
- Investigacion en adaptacion de dominio: las cuatro variantes MixStyle permiten comparar estrategias de aumento de datos frente a cambios de sitio de grabacion, usando las metricas de pAUC macro ya publicadas como linea base.
- Reproducibilidad de estudios bioacusticos: el manifiesto de checksums y el indice de pesos permiten reconstruir exactamente las condiciones de evaluacion de un articulo o informe tecnico.
- Evaluacion de tasas de falsos positivos: al fijar la FPR de origen al 1 %, el modelo sirve para analisis de sensibilidad en sistemas de alerta temprana, con la cautela de que la FPR no se traduce directamente en alarmas por hora.
- Formacion y docencia en bioacustica computacional: el repositorio incluye figuras, metricas y analisis en `result/`, lo que facilita material de estudio sobre transferencia entre dominios.
- Auditoria de pipelines de machine learning: los ficheros de ejecuciones y estados permiten revisar decisiones de entrenamiento, seleccion de checkpoints y trazabilidad de semillas y folds.
- Integracion en flujos de anotacion asistida: los checkpoints pueden generar puntuaciones previas para que anotadores humanos revisen segmentos candidatos, reduciendo el volumen de escucha manual en archivos largos.

## Benchmarks y rendimiento

Resultados de macro_pAUC por metodo, segun `result/analysis/transfer_review/main_results.csv`:

| Metodo | macro_pAUC |
|---|---|
| natural_coarse_mixstyle | 0,7919675938206293 |
| natural_mixstyle | 0,779366374915182 |
| natural_subtype_mixstyle | 0,8098009556475368 |
| natural_threeclass_mixstyle | 0,7995478111199827 |

Resumen de brecha de transferencia (`transfer_gap_summary.csv`), con 62 unidades objetivo y 152 ventanas negativas objetivo:

| Metrica | Valores registrados |
|---|---|
| target_recall | 0,7082; 0,6824; 0,7449; 0,7372; 0,8732 |
| max_abs_target_block_gap_change | 0,0961; 0,0817; 0,1245; 0,1031; 0,1679 |
| target_block_removals_valid | 19 en las cinco filas |
| target_block_removals_not_estimable | 0 en las cinco filas |

Diferencia de pAUC emparejada (`pauc_gain.csv`):

| Seleccion de sitios | fine_minus_binary_pauc | pauc_difference_times_100 |
|---|---|---|
| all_sites | 0,030434580732354832 | 3,0434580732354832 |
| at_least_20 | 0,004699497448187984 | 0,46994974481879837 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de modelos de lenguaje en la informacion disponible, por no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende de la arquitectura de los checkpoints, que no se describe.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamano del repositorio (1,2 GB) incluye pesos, resultados y ejecuciones, no solo un checkpoint.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; los pesos son checkpoints de PyTorch que requieren cargarse con el codigo del proyecto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion acustica de orcas ni referencias a sistemas alternativos con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a instrucciones; cualquier expectativa de uso conversacional es incorrecta.
- La model card no describe arquitectura, parametros ni proceso de entrenamiento, lo que dificulta evaluar su idoneidad fuera del contexto del estudio original.
- Un unico checkpoint no representa la media del estudio a traves de ejecuciones y semillas; el autor lo advierte de forma explicita.
- La tasa de falsos positivos se define sobre ventanas anotadas de cinco segundos y no equivale al numero de alarmas por hora; no debe usarse para estimar cargas operativas de alerta sin recalibracion.
- Las grabaciones de origen no estan incluidas en el repositorio, por lo que no es posible reproducir la evaluacion completa solo con los artefactos publicados.
- El modelo se entrena sobre el archivo DCLDE; su comportamiento fuera de esa distribucion acustica (otras especies, otras zonas, otros equipos de grabacion) no esta documentado.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones idiomaticas en el sentido habitual de modelos generativos; el riesgo principal es la extrapolacion a dominios acusticos no representados.
- La licencia MIT permite uso comercial, pero la ausencia de documentacion tecnica y de garantias de rendimiento traslada al usuario toda la responsabilidad de validacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion o validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soundai2016/orcatca
- Archivo DCLDE referenciado: https://doi.org/10.25921/15ey-mh50
- Indice de pesos: https://huggingface.co/soundai2016/orcatca/blob/main/model_index.csv
- Manifiesto de release: https://huggingface.co/soundai2016/orcatca/blob/main/release_manifest.json
- Resultados principales: https://huggingface.co/soundai2016/orcatca/blob/main/result/analysis/transfer_review/main_results.csv
- Resumen de brecha de transferencia: https://huggingface.co/soundai2016/orcatca/blob/main/result/analysis/transfer_review/transfer_gap_summary.csv
- Diferencia de pAUC emparejada: https://huggingface.co/soundai2016/orcatca/blob/main/result/figure_data/derived/pauc_gain.csv
