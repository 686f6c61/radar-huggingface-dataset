# oteam/rfantibody

## Resumen

RFantibody es una familia de modelos preentrenados para el diseño de novo de anticuerpos y nanoanticuerpos basado en estructura. El flujo combina tres componentes: un generador de esqueleto (backbone) condicionado a anticuerpo basado en RFdiffusion, un disenador de secuencias CDR con ProteinMPNN y un predictor de estructura del complejo anticuerpo-objetivo basado en RF2. El paquete publicado en este repositorio agrupa los tres modelos bajo un unico pipeline.

La publicacion corresponde a `oteam/rfantibody`, una implementacion no oficial de RFantibody creada por el equipo OFoldX a partir del articulo "Atomically accurate de novo design of antibodies with RFdiffusion" (Bennett et al., Nature, 2025). El repositorio oficial es RosettaCommons/RFantibody. El modelo esta empaquetado para la libreria `ofoldx` y expone una API de alto nivel (`ofoldx.pipeline("design", model="oteam/rfantibody")`) que ejecuta el ciclo generar-disenar-refold sobre un complejo anticuerpo-objetivo en formato PDB.

El conjunto de pesos suma aproximadamente 134,5 millones de parametros (135.552.092 segun los metadatos del Hub) y ocupa 0,5 GB en el repositorio. Esta orientado a investigacion en biologia estructural y diseno computacional de proteinas, no a tareas de lenguaje natural: no procesa texto ni tiene capacidades conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres redes: RFdiffusion (denoiser RoseTTAFold), RF2 (predictor de estructura) y ProteinMPNN (inverse folding) |
| Parametros totales | 134,465 M (135.552.092 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada en formato PDB) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo biologico, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Detalle por componente:

| Componente | Arquitectura |
|---|---|
| Antibody RFdiffusion | Denoiser RoseTTAFold con 4 bloques extra, 32 bloques principales y 4 de refinamiento; 50 pasos de difusion |
| Antibody RF2 | 4 bloques extra, 36 principales y 4 de refinamiento; 10 recycles; cabeza binder con pair-attention |
| ProteinMPNN | 128 canales ocultos, 3 bloques de encoder y 3 de decoder, 48 vecinos, ruido 0,2 |

FLOPs y MACs: 0,232 G y 0,115 G respectivamente, estimados en un forward unico con la arquitectura por defecto sobre una entrada sintetica pequena (medidos con `multimolecule.utils`).

## Arquitectura y entrenamiento

RFantibody acopla tres modelos entrenados de forma independiente. Antibody RFdiffusion es un denoiser tipo RoseTTAFold que genera el esqueleto del anticuerpo o nanoanticuerpo acoplado al objetivo a partir de un andamiaje de framework, la estructura del objetivo, directrices de longitud de los bucles CDR y hotspots opcionales del objetivo. ProteinMPNN disena las secuencias de los bucles CDR manteniendo fijos los residuos del framework y del objetivo. Antibody RF2 predice la estructura del complejo anticuerpo-objetivo y devuelve pLDDT por residuo, PAE por pares, PAE de interfaz y probabilidad de binder para filtrado in silico.

Los datos de entrenamiento de Antibody RFdiffusion y RF2 incluyen estructuras de anticuerpos de SAbDab (anteriores al 13 de enero de 2023), complejos TCR-pMHC de VDJdb e interfaces heterodimericas mediadas por bucles del PDB (anteriores al 2 de agosto de 2021). En la etapa 2 de RF2 se anadieron un 35% de ejemplos propios de miniproteinas binder de novo y de yeast display. ProteinMPNN parte del modelo preentrenado de inverse folding entrenado sobre esqueletos proteicos del PDB. Antibody RFdiffusion se ajusto con las perdidas `LFrame`, `L2D` y `LMLM`, con crop de 768 durante 70 epocas. Antibody RF2 se ajusto en dos etapas con perdidas de distograma, FAPE, pLDDT, geometria de enlaces, van der Waals, MLM, PAE y pBind.

## Capacidades

- Generacion de esqueletos de anticuerpos HLT y nanoanticuerpos acoplados a un objetivo, condicionada por framework, estructura del objetivo, longitudes de CDR y hotspots.
- Diseno de secuencias CDR mediante ProteinMPNN con residuos de framework y objetivo fijados.
- Prediccion de estructura del complejo anticuerpo-objetivo con metricas de confianza: pLDDT por residuo, PAE por pares, PAE de interfaz y probabilidad de binder.
- Filtrado in silico de candidatos dentro del pipeline (`result.best` expone `mean_plddt` y `mean_pae`).
- Generacion de multiples candidatos y secuencias por ejecucion (`num_candidates`, `num_sequences`) con control de semilla (`seed`).
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio: es un modelo especifico de biologia estructural.
- No procesa lenguaje natural ni dispone de capacidades multilingues.

## Casos de uso

- Descubrimiento de binders terapeuticos contra un antigeno concreto: el pipeline genera esqueletos de anticuerpos acoplados a la estructura del objetivo y disena las secuencias CDR, produciendo candidatos filtrables por pLDDT y PAE de interfaz.
- Diseno de nanoanticipos (VHH) para aplicaciones de diagnostico o imagen: la generacion de nanoanticuerpos condicionada a framework y objetivo permite explorar formatos ligeros con menor coste de produccion.
- Optimizacion de anticuerpos existentes: partiendo de un framework conocido y de la estructura del complejo, se puede redisenar unicamente los bucles CDR fijando el resto del anticuerpo y del objetivo.
- Filtrado estructural previo a experimentos de laboratorio: RF2 aporta pLDDT, PAE de interfaz y probabilidad de binder para descartar candidatos antes de sintetizar y validar con yeast display.
- Generacion de librerias combinatorias de candidatos: el parametro `num_candidates` junto con `num_sequences` permite obtener lotes de disenos para cribado experimental.
- Validacion de hipotesis estructurales en biologia computacional: ejecutar multiples recycles (`num_recycles=10`) y semillas para evaluar la robustez estructural de un complejo anticuerpo-objetivo.
- Integracion en flujos de diseno de proteinas con `ofoldx`: la API `design_antibody` permite automatizar el ciclo generar-disenar-refold dentro de pipelines de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes (no aplican a un modelo de biologia estructural). Solo se reportan FLOPs (0,232 G) y MACs (0,115 G) como medidas de coste computacional en un forward unico sobre una entrada sintetica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El conjunto de pesos ocupa aproximadamente 0,5 GB en disco; la memoria necesaria en ejecucion depende de la longitud del complejo y del numero de recycles y candidatos.
- GPU recomendadas: no disponible. El model card no especifica GPU ni requisitos de memoria.
- Encaje en GPU de consumo: no disponible; no hay datos sobre si el pipeline completo cabe en RTX 4090 o similar.
- Opciones de despliegue: el modelo se carga mediante la libreria `ofoldx` (`pip install ofoldx`); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/rfantibody | ~134,5 M (tres componentes) | No aplica (entrada PDB) | No disponible | AGPL-3.0 | Hugging Face (oteam) |
| RosettaCommons/RFantibody (oficial) | No disponible | No disponible | No disponible | No disponible | GitHub de RosettaCommons |
| RFdiffusion (general de proteinas) | No disponible | No disponible | No disponible | No disponible | Repositorio de Baker lab |

Los modelos de la misma categoria mas directamente comparables (RFdiffusion y el pipeline oficial RFantibody) no tienen datos de parametros, contexto ni rendimiento en la informacion proporcionada; los valores quedan como no disponibles.

## Limitaciones y advertencias

- Implementacion no oficial: el model card declara explicitamente que RFantibody fue creado por un equipo distinto del autor original (OFoldX) y que la model card no fue escrita por el equipo que publico RFantibody. Para uso de referencia debe consultarse el repositorio oficial RosettaCommons/RFantibody.
- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso comercial y la integracion en productos o servicios en red puede obligar a liberar el codigo derivado. Debe revisarse antes de cualquier despliegue de produccion.
- Metricas de confianza no equivalentes a validacion experimental: pLDDT, PAE de interfaz y probabilidad de binder son filtros in silico; no sustituyen la caracterizacion experimental del anticuerpo.
- Riesgo de falsos positivos: el model card no reporta tasas de exito ni tasas de falsos positivos del pipeline, por lo que el numero de candidatos necesarios para obtener un binder funcional no se puede estimar con los datos disponibles.
- Dependencia de datos de entrenamiento acotados: SAbDab antes de enero de 2023, VDJdb y PDB antes de agosto de 2021; no hay informacion sobre el rendimiento frente a estructuras o antigenos no representados en ese corte.
- Sin soporte de lenguajes ni tareas generales: el modelo no es un LLM y no puede usarse para generacion de texto, codigo, tool calling ni agentes.
- Requisitos de hardware y latencia no documentados: no hay datos publicados para dimensionar infraestructura de inferencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; se trata de una publicacion muy reciente (creada el 28 de diciembre de 2026), sin comunidad de usuarios que la haya validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/rfantibody
- Articulo: Atomically accurate de novo design of antibodies with RFdiffusion — https://doi.org/10.1038/s41586-025-09721-5
- Repositorio oficial: https://github.com/RosettaCommons/RFantibody
- Codigo de la implementacion OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/rfantibody
- Libreria ofoldx: https://ofoldx.valtech.ai/
