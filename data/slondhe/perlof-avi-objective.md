# slondhe/PERLoF-AVI-objective

## Resumen

PERLoF-AVI-objective es un modelo de investigacion desarrollado por el grupo Gagneur (autores: Eva Holtkamp, Shubhankar Londhe, Anna Starovoit, Merit Zoë Back, Thibault Bechtler, Brian Clarke, Oliver Stegle y Julien Gagneur) para prediccion del efecto de variantes geneticas (variant effect prediction) en genomica. No es un modelo de lenguaje: es un modelo de puntuacion de variantes codificantes que asigna a cada variante un log-odds de ser rara en gnomAD v4.1.

Su proposito es experimental y de ablacion: replica la arquitectura, las anotaciones y los signos de puntuacion de PERLoF, pero se entrena con el objetivo de AlphaGenome Variant Impact (AVI) en lugar del objetivo original de PERLoF (variantes raras frente a comunes de gnomAD). El objetivo es aislar si el rendimiento en benchmarks de PERLoF se debe a su objetivo de entrenamiento o a sus entradas y arquitectura. Es, por tanto, una comparacion controlada donde solo cambia la funcion de perdida y la estrategia de entrenamiento.

El modelo se distribuye como un ensemble de seis checkpoints (member0.ckpt a member5.ckpt) mas un manifest.yaml, con un tamano de repositorio de 0,0 GB en el momento de la consulta y sin descargas ni likes registrados. La libreria asociada es `perlof`, disponible en el repositorio de GitHub del proyecto. El autor advierte explicitamente de que no es un score recomendado para puntuar variantes: para ese uso debe emplearse PERLoF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de puntuacion de variantes; la model card no detalla la arquitectura interna, solo indica que replica la de PERLoF) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo genomico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | Checkpoints `.ckpt` (seis miembros del ensemble) mas `manifest.yaml` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo; indica que PERLoF-AVI-objective comparte arquitectura, anotaciones y signos de puntuacion con PERLoF, y que la unica diferencia entre ambos es el objetivo de entrenamiento. La salida es un log-odds de que la variante sea rara, calculado como la media de los logits de los seis miembros del ensemble. No hay genes ni folds, por lo que no existe enrutamiento: todos los miembros puntuan todas las variantes, incluidas las de entrenamiento.

El entrenamiento sigue el objetivo y la estrategia de AVI (medRxiv 10.64898/2026.09.16.26363192, seccion Methods): etiquetas derivadas de gnomAD v4.1 genomes con `fafmax_faf95_max`, donde 1 (rara) corresponde a valores menores que 0,001 o a variantes con demasiados pocos portadores para calcular FAF, y 0 (comun) a valores en [0,001, 0,999); solo variantes PASS con AC > 0. Se usan unicamente variantes codificantes, una fila por variante (la de consecuencia mas severa entre sus filas codificantes). Los splits son por cromosoma: entrenamiento en 1, 4, 7, 8, 10, 13 y 15; validacion en 2, 5, 11, 14, 17, 20, 22 y X. Se generan 10 conjuntos de entrenamiento remuestreados (unos 213 000 variantes cada uno), balanceados dentro de los 96 contextos de trinucleotidos, con 5 semillas cada uno. La perdida es entropia cruzada binaria sobre el logit, con el mismo peso para todas las variantes. El checkpoint se selecciona por AUPRC de validacion, con parada temprana tras 150 epocas sin mejora. El ensemble final son las seis mejores ejecuciones por AUPRC de validacion, una por remuestreo.

La diferencia respecto a AVI es que AVI selecciona checkpoints por AUPRC en benchmark, mientras que aqui la AUPRC de validacion se calcula sobre las etiquetas del propio objetivo (los cromosomas de validacion), de modo que ningun benchmark se usa para el entrenamiento.

## Capacidades

- Puntuacion de variantes codificantes: asigna a cada variante un score de log-odds de ser rara segun gnomAD v4.1.
- Ensemble de seis miembros: el score final es la media de los logits de los seis checkpoints.
- Procesamiento por lotes: la herramienta `perlof-predict` acepta un fichero Parquet de anotaciones y devuelve un Parquet con las columnas `id`, `region` y `score`.
- Filtrado de variantes no codificantes mediante la opcion `--coding-only`.
- Integracion programatica en Python mediante `load_bundle` y `score` del modulo `perlof.objective_release`.
- Entrada basada en anotaciones: requiere una fila por (variante, gen) con las columnas de anotacion definidas en `manifest.yaml`, calculadas por el pipeline de anotacion del repositorio (GRCh38).
- No soporta generacion de texto, codigo, vision, audio, tool calling ni razonamiento multi-paso: es un modelo numerico de genomica.

## Casos de uso

- Ablacion cientifica del objetivo de entrenamiento: comparar PERLoF-AVI-objective con PERLoF manteniendo constantes arquitectura, anotaciones y signos de puntuacion permite atribuir diferencias de rendimiento al objetivo de entrenamiento y no a las entradas o al diseno del modelo.
- Reproduccion de experimentos de investigacion: el repositorio de GitHub incluye `scripts/alternate_training_objective/`, lo que permite reproducir el entrenamiento y el ensemble para validar los resultados del paper.
- Analisis de sensibilidad al etiquetado de variantes: al usar etiquetas de gnomAD v4.1 con umbrales FAF concretos (0,001 y 0,999), sirve para estudiar como cambia la puntuacion al variar la definicion de variante rara frente a comun.
- Evaluacion de pipelines de anotacion: al consumir las columnas de anotacion del pipeline del repositorio, el modelo puede emplearse para comprobar la coherencia de las anotaciones generadas en GRCh38.
- Estudio de generalizacion por cromosoma: los splits por cromosoma (entrenamiento en 1, 4, 7, 8, 10, 13 y 15; validacion en el resto) permiten analizar el comportamiento del modelo en cromosomas no vistos, incluido el cromosoma X.
- Docencia y formacion en genomica computacional: como ejemplo de ensemble con seleccion de checkpoints por AUPRC de validacion y de diseno de una comparacion controlada de objetivos de entrenamiento.
- No debe usarse para priorizacion clinica de variantes ni como score recomendado de variantes; para ese fin el autor remite a PERLoF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el checkpoint se selecciona por AUPRC de validacion y que el ensemble son las seis mejores ejecuciones por esa metrica, pero no incluye cifras de AUPRC ni de otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repositorio figura como 0,0 GB y no se detallan parametros ni precision de los checkpoints).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la unica via documentada es la herramienta `perlof-predict` o la API de Python del paquete `perlof` instalado desde el repositorio de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Objetivo de entrenamiento | Arquitectura y anotaciones | Licencia | Uso recomendado |
|---|---|---|---|---|
| PERLoF-AVI-objective | Objetivo de AVI (variantes raras frente a comunes de gnomAD v4.1, etiquetas `fafmax_faf95_max`) | Identicas a PERLoF; solo cambia el objetivo | MIT | Investigacion y comparacion controlada |
| PERLoF | Objetivo propio de PERLoF (variantes raras frente a comunes de gnomAD) | Arquitectura y anotaciones de PERLoF | No disponible en la informacion proporcionada | Puntuacion de variantes recomendada por el autor |
| AVI (AlphaGenome Variant Impact) | Objetivo de AVI; selecciona checkpoints por AUPRC en benchmark | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible |

No se dispone de datos comparativos de parametros, contexto ni rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo variantes codificantes: los scores de filas no codificantes no significan nada; se recomienda usar `--coding-only` para descartarlas.
- No hay particion reservada: las variantes de entrenamiento y validacion son puntuadas por modelos que las han visto, por lo que los scores no son una medida limpia de generalizacion.
- Uso exclusivamente de investigacion: no esta validado para decisiones clinicas.
- No es un score recomendado de variantes: el autor indica explicitamente que para puntuar variantes debe usarse PERLoF.
- Dependencia de anotaciones de terceros: las columnas de anotacion que el modelo lee como entrada provienen de herramientas de terceros, cada una con su propia licencia; el repositorio no las incluye.
- Licencia MIT sobre los pesos, con copyright de Eva Holtkamp, Shubhankar Londhe, Anna Starovoit, Merit Zoë Back, Thibault Bechtler, Brian Clarke, Oliver Stegle y Julien Gagneur (2026).
- La model card contiene marcadores TODO pendientes (cita del paper y comprobacion de la lista de autores), por lo que la referencia bibliografica del modelo no esta cerrada.
- Sin descargas ni likes registrados en el momento de la consulta; el ecosistema de la libreria `perlof` es reducido y requiere instalar el paquete desde GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/slondhe/PERLoF-AVI-objective
- Modelo PERLoF: https://huggingface.co/slondhe/PERLoF
- Codigo y descripcion completa del entrenamiento: https://github.com/gagneurlab/perlof (carpeta `scripts/alternate_training_objective/`)
- Paper de AVI (metodos): https://doi.org/10.64898/2026.09.16.26363192 (medRxiv 10.64898/2026.09.16.26363192)
- Paper de PERLoF: no disponible (la model card tiene un TODO con la cita/DOI y la figura Fig. 2d)
