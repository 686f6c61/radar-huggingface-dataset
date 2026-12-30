# oteam/alphafold2-ptm-model-2

## Resumen

AlphaFold 2 es un modelo de prediccion de estructura de proteinas desarrollado originalmente por DeepMind que, a partir de una secuencia de aminoacidos, un alineamiento multiple de secuencias (MSA) y plantillas estructurales opcionales, predice coordenadas atomicas, marcos de backbone, angulos de cadenas laterales y estimaciones de confianza. La ficha analizada, `oteam/alphafold2-ptm-model-2`, es una implementacion no oficial publicada por el equipo OFoldX dentro de la libreria `ofoldx`, correspondiente a la variante `model_1_ptm` (monomero con prediccion de pTM y PAE).

El modelo combina un tronco Evoformer de 48 bloques que actualiza conjuntamente las representaciones de MSA y de pares de residuos con un modulo estructural de atencion invariante a puntos, y realiza cuatro pasadas de tronco (la inicial mas tres reciclados). Cuenta con 93.323.467 parametros totales, un tamano de repositorio de 0,4 GB en formato safetensors y licencia AGPL-3.0.

Su relevancia actual es acotada pero clara: permite reproducir la prediccion de estructuras monomericas con confianza pTM/PAE desde un stack de codigo abierto en Python, sin depender del repositorio oficial de DeepMind, lo que facilita su integracion en pipelines propios de biologia estructural y diseno de proteinas. El modelo tiene 28 descargas y 0 likes en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de prediccion de estructura: tronco Evoformer (actualizacion conjunta de MSA y pares) con modulo estructural de atencion invariante a puntos |
| Parametros totales | 93.323.467 (93,323 M segun la tabla del autor) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el limite practico depende del tamano de MSA y de la longitud de la cadena) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la tarea es de biologia estructural, no linguistica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Datos adicionales de la variante `model_1_ptm` segun la tabla del autor: 48 bloques Evoformer, 4 bloques Extra-MSA, 8 bloques estructurales, MSA Size 256, Pair Size 128, Single Size 384, 4 pasadas de tronco (incluida la inicial), 1.654 GFLOPs y 0,823 GMACs para una unica pasada forward sobre la entrada sintetica pequena de ejemplo.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura descrita en el articulo *Highly accurate protein structure prediction with AlphaFold* (Jumper et al., 2021). El tronco Evoformer procesa en paralelo la representacion de MSA y la de pares de residuos, intercambiando informacion entre ambas en cada uno de los 48 bloques; a continuacion, el modulo estructural aplica atencion invariante a puntos para producir marcos de backbone, angulos de cadenas laterales y coordenadas atomicas, junto con las salidas de confianza pLDDT, pTM y PAE. La variante pTM anade las cabeceras de prediccion de pTM y PAE respecto a la variante monomerica basica.

Los detalles de entrenamiento no se especifican en la informacion disponible del repositorio (composicion del dataset, numero de tokens o residuos, uso de RLHF/DPO, que en este tipo de modelo no aplica). El autor menciona una funcion de perdida especifica para entrenamiento con MSA enmascarado (`AlphaFold2MaskedMsaLoss`), y remite a la seccion "Training Details" de la model card, cuyo contenido no se incluye en los datos proporcionados. Los FLOPs y MACs reportados se midieron con `count_parameters`, `calculate_flops` y `calculate_macs` de `multimolecule.utils` sobre la entrada sintetica de ejemplo de la API.

## Capacidades

- Prediccion de estructura tridimensional de proteinas monomericas a partir de secuencia, MSA y plantillas estructurales opcionales.
- Prediccion de marcos de backbone, angulos de cadenas laterales y coordenadas atomicas.
- Estimacion de confianza por residuo (pLDDT), mas pTM y PAE en esta variante.
- Procesamiento de MSA con un tamano de representacion de 256 y representacion de pares de 128.
- Reciclado del tronco en 4 pasadas (la inicial mas tres adicionales) para refinar la prediccion.
- No dispone de capacidades de generacion de texto, vision, audio, tool calling ni agentes: es un modelo especializado de biologia estructural.

## Casos de uso

- Prediccion de estructuras monomericas en pipelines de biologia estructural: el modelo genera coordenadas atomicas y mapas de confianza pLDDT/pTM/PAE utiles para priorizar candidatos antes de validacion experimental.
- Anotacion de proteinas en estudios de genoma o metagenoma: a partir de secuencias obtenidas de bases de datos, se generan estructuras para inferir funcion probable mediante comparacion estructural.
- Diseno de proteinas y cribado de mutaciones: el modelo permite evaluar el impacto estructural de variantes puntuales comparando predicciones con las cadenas de referencia.
- Generacion de hipotesis para biologia de proteinas: el mapa PAE y la puntuacion pTM ayudan a estimar la fiabilidad de dominios y regiones flexibles antes de sintesis o cristalografia.
- Integracion en herramientas de codigo abierto: al estar implementado en la libreria `ofoldx` con API Python (configuraciones, procesador y pipeline), permite incrustar la prediccion en servicios internos de analisis sin depender del codigo oficial de DeepMind.
- Evaluacion de metodos ("initial guess"): la familia OFoldX incluye un pipeline de initial guess, de modo que este checkpoint puede usarse como referencia frente a metodos de prediccion mas recientes en experimentos academicos.
- Reproducibilidad de resultados publicados: la variante `model_1_ptm` coincide con la configuracion del articulo de AlphaFold 2, lo que permite reproducir experimentos de referencia en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta cifras estructurales (numero de parametros, FLOPs de una pasada forward: 1.654 GFLOPs y 0,823 GMACs sobre la entrada sintetica de ejemplo de la API), pero no resultados de evaluacion como CASP, GDT_TS, lDDT o RMSD.

## Requisitos de hardware

- Parametros totales: 93,3 millones, con un repositorio de 0,4 GB en safetensors. Los pesos caben sobradamente en memoria de GPU consumer en precision completa (fp32) o mixta.
- Con 0,4 GB de pesos, el cuello de botella real no es la memoria de pesos sino las representaciones intermedias del tronco Evoformer y el coste computacional de 4 pasadas de tronco; el consumo de VRAM crece con la longitud de la cadena y el tamano del MSA.
- GPU recomendadas: el autor no especifica requisitos. Por el tamano y la naturaleza del modelo, GPUs de datacenter (A100, H100) o consumer de gama alta (RTX 4090) son suficientes para inferencia; el checkpoint cabe en cualquier GPU consumer de 8 GB o mas, con margen para activaciones en cadenas cortas.
- Opciones de despliegue: la integracion natural es la libreria `ofoldx` (modulos `AlphaFold2Config`, `AlphaFold2Model`, `AlphaFold2Processor`, `AlphaFold2Pipeline`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; los 1.654 GFLOPs por pasada forward y las 4 pasadas de tronco dan una orientacion del coste computacional, pero no hay mediciones publicadas de tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / MSA | Confianza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/alphafold2-ptm-model-2 (esta) | 93,3 M | MSA 256, pares 128 | pLDDT, pTM, PAE | AGPL-3.0 | Hugging Face (28 descargas) |
| oteam/alphafold2 (monomero) | 93,315 M | MSA 256, pares 128 | pLDDT | AGPL-3.0 | Hugging Face |
| oteam/alphafold2-multimer | 93,310 M | MSA 256, pares 128, multiprocesado de cadenas | No especificado en la informacion disponible | AGPL-3.0 | Hugging Face |
| AlphaFold 2 oficial (DeepMind) | No disponible en la informacion | No disponible en la informacion | pLDDT (y variantes con pTM/PAE) | Terminos de uso del codigo original (distintos de AGPL-3.0) | Repositorio google-deepmind/alphafold |

No se dispone de comparativas con otros predictores (ESMFold, RoseTTAFold, AlphaFold 3) en la informacion proporcionada, por lo que no se presentan datos comparativos de rendimiento.

## Limitaciones y advertencias

- Advertencia del autor: es una implementacion no oficial; el equipo de DeepMind que publico AlphaFold 2 no escribio esta model card ni respalda este checkpoint.
- Licencia AGPL-3.0: implica obligaciones de copyleft sobre el codigo derivado y, en servicios en red, la obligacion de ofrecer el codigo fuente; conviene revisar la compatibilidad legal antes de uso comercial o en servicios cerrados.
- Rendimiento no avalanado: no hay resultados de benchmarks publicados en la informacion disponible, por lo que la calidad de la prediccion en terminos de GDT_TS o lDDT no esta verificada.
- Sesgos conocidos: no disponibles en la informacion proporcionada; los sesgos tipicos de predictores de estructura derivan de la composicion de PDB, pero no se documentan especificamente para este checkpoint.
- Limitaciones de contexto o idioma: no aplica el concepto de idioma; la prediccion depende de la calidad del MSA y de las plantillas suministradas, y el tamano del MSA (256) y de la representacion de pares (128) imponen un techo de informacion procesable.
- Riesgo de alucinacion en el sentido de estructuras plausibles pero incorrectas: los mapas de confianza (pLDDT, pTM, PAE) deben usarse como filtro, pero no sustituyen la validacion experimental.
- Caveat de produccion: la confianza y la exactitud pueden degradarse en proteinas sin homologos en las bases de datos (MSAs pobres) o en regiones intrinsecamente desordenadas; no se reporta cobertura de estas situaciones.
- La informacion no incluye detalles de entrenamiento ni de datos de calibracion, lo que dificulta auditar el comportamiento del modelo fuera de la distribucion de PDB.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/alphafold2-ptm-model-2
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Repositorio oficial AlphaFold 2: https://github.com/google-deepmind/alphafold
- Paper AlphaFold 2: https://doi.org/10.1038/s41586-021-03819-2
- Paper AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Paper initial guess: https://doi.org/10.1038/s41467-023-38328-5
- Variante monomero basic: https://huggingface.co/oteam/alphafold2
- Variante multimer: https://huggingface.co/oteam/alphafold2-multimer
