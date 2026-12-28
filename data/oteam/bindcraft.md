# oteam/bindcraft

## Resumen

BindCraft (repositorio `oteam/bindcraft`) es un flujo de trabajo compuesto para el diseno de proteinas de novo ("binder design") que orquesta modelos ya publicados en lugar de entrenar una red nueva. Lo mantiene el equipo OFoldX (OTeam-AI4S) como implementacion no oficial del metodo descrito por Pacesa, Nickel y Schellhaas en el preprint de bioRxiv de 2024. El pipeline combina cinco modelos AlphaFold 2 multimer v3, dos modelos AlphaFold 2 pTM y ProteinMPNN soluble para optimizar secuencias de binders contra una proteina diana, redisenar las posiciones fuera de la interfaz y validar cada candidato con los propios modelos de estructura.

La relevancia es practica: expone en la libreria `ofoldx` un flujo reproducible de diseno de binders (optimizacion de secuencia via AlphaFold 2, rediseno con ProteinMPNN, filtrado por tabla de criterios y ranking por `Average_i_pTM`) que se puede invocar directamente desde el Hub. El repositorio ocupa 2,6 GB y contiene pesos `.npz` y `.pt`, no un modelo transformer generativo de texto; por tanto, no aplican las metricas habituales de LLM (contexto, cuantizacion, benchmarks de MMLU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline compuesto: AlphaFold 2 multimer v3 (5 modelos), AlphaFold 2 pTM (2 modelos) y ProteinMPNN soluble (1 modelo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el limite lo marca la longitud de las cadenas proteicas de entrada) |
| Tipos de cuantizacion | no disponible (pesos entregados en `.npz` y `.pt`, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (dominio biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.npz` (AlphaFold 2: `params_model_{1..5}_multimer_v3.npz`, `params_model_{1,2}_ptm.npz`) y `.pt` (ProteinMPNN: `solublempnn_v_48_020.pt`); el repo declara `safetensors` en los tags |

## Arquitectura y entrenamiento

No hay una arquitectura unica: BindCraft es un `CompositePipeline` que encadena modelos preentrenados. En concreto, compone cinco modelos AlphaFold 2 multimer v3 (`params_model_1..5_multimer_v3.npz`) para el plegado de complejos, dos modelos AlphaFold 2 con pTM habilitado y plantillas (`params_model_{1,2}_ptm.npz`) y un modelo ProteinMPNN soluble (`solublempnn_v_48_020.pt`). El proceso optimiza la secuencia del binder directamente contra la prediccion de AlphaFold 2, redisenando las posiciones no pertenecientes a la interfaz con ProteinMPNN, valida cada candidato con todos los modelos AlphaFold 2 ejecutados, aplica la tabla de filtros de BindCraft y ordena los disenos aceptados por `Average_i_pTM`.

BindCraft no entrena ninguna red nueva ni tiene dataset propio: reutiliza pesos publicados de AlphaFold 2 y ProteinMPNN, cuyos detalles de entrenamiento se remiten a las model cards de esos dos modelos dentro del proyecto OFoldX. Una innovacion y a la vez una limitacion explicita es que el flujo no invoca PyRosetta ni FastRelax: las metricas de interfaz exclusivas de PyRosetta y `Relaxed_Clashes` se registran como `None` en `statistics` y se omiten de `candidate.scores` en lugar de aproximarse.

## Capacidades

- Diseno de binders de novo contra una proteina diana mediante optimizacion de secuencia guiada por AlphaFold 2.
- Rediseno de secuencia de posiciones no interfaciales con ProteinMPNN soluble.
- Prediccion y validacion de complejos proteina-proteina con cinco modelos AlphaFold 2 multimer v3.
- Prediccion con plantillas y puntuacion pTM mediante dos modelos AlphaFold 2 pTM.
- Evaluacion programatica de la tabla de filtros de BindCraft con la funcion `check_filters`.
- Generacion de candidatos con control de semilla (`seed`) y numero de trayectorias (`num_trajectories`), lo que permite reproducibilidad experimental.
- Colocacion estandarizada del binder respecto a la diana mediante `from_binder`, que construye una entrada con los tramos de la diana seguidos de un binder generado de longitud fija.
- Ranking automatico de disenos aceptados por `Average_i_pTM`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni modo "thinking" (etiquetas think). No es un modelo de lenguaje.

## Casos de uso

- Descubrimiento de binders contra una diana terapeutica concreta: el pipeline parte de un fichero `.cif` de la diana, define la region interfacial con `from_binder` y devuelve secuencias candidatas validadas por AlphaFold 2 con su puntuacion `Average_i_pTM`, lo que permite priorizar candidatos antes de sintetizarlos en laboratorio.
- Triaje previo a experimentos de laboratorio: al filtrar con la tabla de BindCraft y ordenar por `Average_i_pTM`, se reduce el numero de constructos a sintetizar, ahorrando coste en ensayos de union.
- Exploracion de interfaces alternativas: cambiar la region especificada en `placement` permite disenar binders frente a epitopos distintos de la misma diana reutilizando el mismo flujo.
- Control de reproducibilidad en estudios comparativos: fijando `seed` y `num_trajectories` se pueden repetir campanas de diseno identicas y comparar configuraciones de filtros.
- Integracion en pipelines bioinformaticos propios: al estar publicada como libreria `ofoldx` instalable con `pip`, el flujo puede llamarse desde scripts de orquestacion que gestionen lotes de dianas y registren los campos de `statistics` de cada candidato.
- Evaluacion independiente de filtros: `check_filters` permite auditar disenos ya generados o propios frente a los criterios de BindCraft sin volver a ejecutar la generacion completa.
- Analisis metodologico y docente: el pipeline sirve para estudiar como se combinan plegado predictivo (AlphaFold 2) y diseno de secuencia (ProteinMPNN) en un flujo de diseno de proteinas, al ser una implementacion abierta y legible del metodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta tablas de tasa de exito experimental, afinidad ni comparativas numericas frente al repositorio oficial; solo describe el mecanismo de filtrado y el criterio de ranking (`Average_i_pTM`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio de pesos ocupa 2,6 GB, pero la ejecucion encadena cinco modelos multimer, dos pTM y ProteinMPNN, por lo que el consumo real de memoria no se puede deducir solo del tamano del repo.
- GPU recomendadas: no disponible en la model card. El flujo esta escrito para el ecosistema `ofoldx` y depende de los modelos AlphaFold 2, que historicamente se ejecutan en GPUs de centro de datos.
- Cabe en GPU de consumo: no disponible; no se especifica.
- Opciones de despliegue: exclusivamente via la libreria `ofoldx` (`pip install ofoldx`) y el cargador `ofoldx.pipeline("design", model="oteam/bindcraft")`. No se indican integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / implementacion | Tipo | Componentes | Licencia | Disponibilidad |
|---|---|---|---|---|
| oteam/bindcraft (OFoldX) | Implementacion no oficial del flujo BindCraft | 5 AlphaFold 2 multimer v3 + 2 AlphaFold 2 pTM + 1 ProteinMPNN soluble | AGPL-3.0 | Hugging Face + repo OFoldX |
| martinpacesa/BindCraft | Implementacion oficial del metodo | Flujo BindCraft original (incluye refinado con PyRosetta/FastRelax segun el README citado) | no disponible en la informacion proporcionada | GitHub oficial |

No se han encontrado en la informacion disponible otros modelos comparables de diseno de binders. Como referencia de los componentes subyacentes, tanto AlphaFold 2 como ProteinMPNN tienen model cards propias dentro de OFoldX, pero sus especificaciones no se detallan en este documento.

## Limitaciones y advertencias

- Es una implementacion NO oficial: el equipo que publico BindCraft no ha escrito esta model card ni necesariamente respalda esta implementacion; el repositorio oficial es `martinpacesa/BindCraft`.
- Ausencia de refinado: no se ejecuta PyRosetta ni FastRelax, de modo que las metricas de interfaz dependientes de PyRosetta y `Relaxed_Clashes` no se calculan (aparecen como `None` y se excluyen de `candidate.scores`).
- Dependencia exclusiva de la libreria `ofoldx`: sin ella no hay forma documentada de cargar el pipeline.
- Licencia AGPL-3.0: impone obligaciones de copyleft, incluida la publicacion del codigo fuente en servicios en red; conviene revisar su compatibilidad con uso comercial o propietario antes de integrarlo en produccion.
- No hay datos publicados de rendimiento experimental ni de tasa de exito; el ranking por `Average_i_pTM` es una heuristica interna, no una validacion de laboratorio.
- El flujo se basa en predicciones de AlphaFold 2: los candidatos pueden ser artefactos de la propia prediccion y requieren validacion experimental.
- No se especifican sesgos, idiomas ni limitaciones de contexto porque no es un modelo linguistico; las limitaciones relevantes son de dominio biologico (calidad de la estructura de la diana, definicion de la interfaz, tamano de las cadenas).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni reportes independientes de fallos.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/bindcraft
- Codigo del pipeline: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/bindcraft
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Incidencias y contacto: https://github.com/OTeam-AI4S/OFoldX/issues
- Libreria `ofoldx`: https://ofoldx.valtech.ai/
- Paper de BindCraft (bioRxiv): https://doi.org/10.1101/2024.09.30.615802
- Repositorio oficial de BindCraft: https://github.com/martinpacesa/BindCraft
- Model card de AlphaFold 2 en OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/alphafold2/README.md
- Model card de ProteinMPNN en OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/proteinmpnn/README.md
- Licencia AGPL-3.0 del proyecto: https://github.com/OTeam-AI4S/OFoldX/blob/main/license.md
