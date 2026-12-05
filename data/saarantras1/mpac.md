# saarantras1/MPAC

## Resumen

MPAC (Malinois with Parallel Aggregated Cross-validation) es un conjunto de modelos de aprendizaje automatico disenados para predecir la actividad reguladora cis de secuencias humanas de 200 pb en tres lineas celulares (K562, HepG2 y SK-N-SH), asi como el sesgo alelico causado por variantes no codificantes. Lo desarrolla el grupo de investigacion Reilly Lab de la Universidad de Yale, y se publica como articulo en bioRxiv (2025) con deposito de pesos en Zenodo. El repositorio de Hugging Face es un espejo que convierte los 110 checkpoints publicados a formato safetensors sin reentrenamiento ni modificacion.

El modelo resuelve un problema central en genomica funcional: interpretar el efecto de variantes en regiones no codificantes del genoma, que constituyen la mayoria de las asociaciones GWAS pero carecen de interpretacion mecanistica. MPAC predice directamente la actividad de ensayos reporteros MPRA (Massively Parallel Reporter Assay) a partir de secuencia de ADN, lo que permite priorizar variantes en estudios de asociacion, cribados de saturacion mutacional y analisis de mecanismos de expresion genica.

La relevancia actual radica en que los modelos de lenguaje genomicos estan emergiendo como herramientas de prediccion de efectos de variantes a escala, y MPAC aporta una infraestructura de validacion cruzada por cromosoma (holdout por cromosoma) que evita fuga de datos, ademas de una interfaz de ensemble que selecciona automaticamente los modelos que no vieron el cromosoma de consulta. El repositorio ocupa 1,8 GB y esta bajo licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de redes neuronales basadas en Malinois (Boda2); no se detalla la arquitectura interna en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Secuencias de entrada de 200 pb (ventana de insercion); ventana de constructo de 600 pb mencionada en la model card |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de secuencia genomica, no de lenguaje natural) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (110 checkpoints convertidos desde el deposito de Zenodo) |

## Arquitectura y entrenamiento

MPAC es un ensemble de 110 checkpoints derivados de la arquitectura Malinois, originalmente publicada en Gosai et al. 2024 (Nature). La model card no detalla el numero de capas, dimensiones ocultas ni tipo de atencion del backbone; lo que si especifica es el esquema de validacion cruzada por cromosoma: cada checkpoint se entrena dejando fuera un cromosoma concreto, y la clase `MPACEnsemble` selecciona los diez modelos que no vieron el cromosoma de la consulta. Esta estrategia de holdout por cromosoma es la innovacion metodologica central y evita fuga de informacion entre entrenamiento y evaluacion.

El modelo opera sobre ventanas de 200 pb insertadas en un vector de constructo de 600 pb, y predice la actividad reportera en tres lineas celulares. Para variantes, cada variante se tesela en dieciocho ventanas de 200 pb con paso de 10 pb y se promedia, reproduciendo el esquema de las predicciones publicadas. La reduccion de hebras se realiza promediando predicciones de hebra directa y reversa, donde la hebra reversa es el reverso complementario del inserto de 200 pb colocado de nuevo en el vector en orientacion directa (no el reverso complementario del constructo completo de 600 pb), un detalle critico para reproducir los resultados del articulo. No se especifica en la model card el volumen de datos de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO (no aplica en este dominio).

## Capacidades

- Prediccion de actividad reguladora cis de secuencias de ADN de 200 pb en K562, HepG2 y SK-N-SH (salida de tres valores por secuencia).
- Prediccion de sesgo alelico (allelic skew) para variantes no codificantes, calculado como diferencia entre alelo alternativo y alelo de referencia.
- Prediccion de variantes puntuales (SNVs) mediante herramientas de linea de comandos (`vcf_predict.py`).
- Prediccion de indels pequenos (recomendado <= 10 pb) mediante `vcf_predict_indel.py`.
- Prediccion de haplotipos con multiples variantes mediante `vcf_predict_haplotype.py`.
- Teselado configurable de ventanas (numero de ventanas, tamano de paso, reduccion de hebra y de ventana: media, maximo, minimo, etc.).
- Soporte de ensemble con seleccion automatica de checkpoints por cromosoma de consulta (autosomas unicamente).
- Integracion con pipelines de analisis genomico mediante salida en formato TSV tipo VCF con predicciones en la columna INFO.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es un modelo de regresion genomica.

## Casos de uso

- Priorizacion de variantes en estudios GWAS: dado un conjunto de variantes no codificantes asociadas a un rasgo, MPAC predice el sesgo alelico en las tres lineas celulares y permite ordenar variantes por magnitud de efecto regulatorio predicho, reduciendo el espacio de validacion experimental.
- Cribado de saturacion mutacional en enhancers (dELS): el modelo permite predecir el efecto de todas las sustituciones posibles en un elemento enhancer, identificando posiciones criticas y motivos funcionales sin necesidad de sintetizar la libreria completa.
- Interpretacion de variantes en ClinVar y COSMIC: el repositorio asociado `john-c-butts/MPAC` incluye analisis de variantes clinicas; el modelo ayuda a distinguir variantes no codificantes probablemente patogenicas de benignas mediante la magnitud del sesgo alelico predicho.
- Analisis de mecanismos de expresion en GTEx: el repositorio `john-c-butts/MPAC` documenta analisis de mecanismos GTEx, donde las predicciones de MPAC se usan para conectar variantes reguladoras con cambios de expresion genica en tejidos.
- Analisis de variantes en gnomAD: el repositorio `Reilly-Lab-Yale/MPAC_gnomAD_and_satmut` emplea MPAC para comparar la distribucion de efectos predichos en variantes raras frente a comunes, informando sobre presion selectiva.
- Prediccion de haplotipos con multiples variantes en desequilibrio de ligamiento: `vcf_predict_haplotype.py` permite evaluar el efecto combinado de variantes co-ocurrentes, relevante para farmacogenomica y estudios de haplotipos.
- Benchmarking de modelos genomicos: el repositorio `john-c-butts/MPAC` incluye evaluaciones comparativas, util para investigadores que necesiten una linea base de prediccion de actividad MPRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia el articulo (doi:10.1101/2025.04.16.648420) y los repositorios de analisis, pero no incluye tablas de metricas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,8 GB e incluye 110 checkpoints; la carga de un ensemble de diez modelos en GPU requiere memoria proporcional al tamano de cada checkpoint, pero no se especifica en la model card.
- GPU recomendadas: no disponible. La API de ejemplo usa `device="cuda"`, lo que implica soporte de GPU CUDA, pero no se indican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada; dado el tamano del repositorio (1,8 GB para 110 checkpoints), es plausible que un ensemble de diez modelos quepa en GPUs de consumo con VRAM moderada, pero no hay dato oficial.
- Opciones de despliegue: la libreria `mpac` con la clase `MPACEnsemble` (`from_pretrained` y `predict`), y las herramientas de linea de comandos del repositorio `Reilly-Lab-Yale/coda_mpac`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este dominio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MPAC | no disponible | 200 pb (ventanas) | Prediccion de actividad MPRA y sesgo alelico en K562, HepG2, SK-N-SH | CC-BY-4.0 | Hugging Face, Zenodo, GitHub |
| Malinois (Boda2) | no disponible | no disponible | Prediccion de actividad regulatoria (modelo base original) | no disponible | GitHub sjgosai/boda2, Nature 2024 |
| Otros modelos de efecto de variantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo identifica Malinois (Gosai et al. 2024) como modelo predecesor; no se proporcionan comparativas con alternativas como Enformer, Sei o ChromBPNet en la informacion disponible.

## Limitaciones y advertencias

- Cobertura cromosomica restringida: MPAC solo cubre autosomas; `from_pretrained` lanza excepcion en chrX, chrY y cualquier cromosoma sin fold de holdout.
- Uso incorrecto silencioso: omitir `from_pretrained`/`predict` o saltarse el contexto del vector MPRA y el promedio de hebras devuelve numeros plausibles pero incorrectos en lugar de un error; es un riesgo critico en produccion.
- Detalle de hebra reversa: la hebra reversa debe ser el reverso complementario del inserto de 200 pb en orientacion directa, no del constructo completo de 600 pb; un error aqui invalida las predicciones.
- Indels: se recomienda limitar a <= 10 pb; no se documenta el comportamiento fuera de ese rango.
- Dominio limitado: el modelo predice actividad en tres lineas celulares concretas (K562, HepG2, SK-N-SH); no se garantiza transferibilidad a otros tipos celulares o tejidos.
- Idiomas: no aplica; es un modelo de secuencia genomica, no de lenguaje natural.
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre datos de MPRA, puede heredar sesgos del diseno experimental y de la composicion del genoma de referencia.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero las predicciones son estimaciones estadisticas y no deben interpretarse como validacion experimental.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; no se especifican restricciones adicionales, pero conviene verificar los terminos del deposito de Zenodo y del articulo.
- Versionado: el repositorio se actualizo en noviembre de 2026; no se documenta un esquema de versionado semantico de los checkpoints.

## Enlaces

- Hugging Face: https://huggingface.co/saarantras1/MPAC
- Dataset de predicciones: https://huggingface.co/datasets/saarantras1/mpac-predictions
- Articulo (bioRxiv): https://doi.org/10.1101/2025.04.16.648420
- Deposito Zenodo (pesos, predicciones, datasets): https://doi.org/10.5281/zenodo.15178434
- Codigo original Malinois (Boda2): https://github.com/sjgosai/boda2
- Articulo Malinois (Nature 2024): https://www.nature.com/articles/s41586-024-08070-z
- Codigo principal MPAC y herramientas CLI: https://github.com/Reilly-Lab-Yale/coda_mpac
- Analisis de benchmark, ClinVar, COSMIC, dELS, GTEx: https://github.com/john-c-butts/MPAC
- Analisis gnomAD y saturacion mutacional de promotores: https://github.com/Reilly-Lab-Yale/MPAC_gnomAD_and_satmut
- Tareas de prediccion adicionales: https://github.com/Reilly-Lab-Yale/predictions_plusplus
