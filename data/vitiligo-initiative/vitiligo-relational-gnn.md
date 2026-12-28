# vitiligo-initiative/vitiligo-relational-gnn

## Resumen

`vitiligo-initiative/vitiligo-relational-gnn` es un modelo de grafos neuronales heterogeneo y multirrelacional desarrollado por The Vitiligo Initiative para la generacion de hipotesis in silico sobre el vitiligo. Combina una Graph Attention Network relacional de 4 cabezas (`RGAT-4H`) con un decodificador de enlaces asimetrico `ComplEx` en el espacio hermitiano ℂ⁶⁴, y se acompana de un reranker de segunda etapa de tipo cross-encoder denso (`DenseCurativeReranker`). El modelo opera sobre un grafo de conocimiento de 18.309 entidades y 95.236 relaciones, y su tarea principal es la prediccion de enlaces (link prediction) entre entidades biologicas.

El problema que aborda es la generacion de hipotesis terapeuticas en tres ejes biologicos del vitiligo: desarme de las celulas T residentes de memoria CD8⁺ TRM, movilizacion de celulas madre de melanocitos (McSC) y supresion de la barrera de no respondedores mediada por `PDE4B`. Cada entidad del grafo se representa con un vector multimodal de 1.936 dimensiones que integra embeddings de texto contextuales, huellas quimicas, dominios proteicos y perfiles transcriptomicos de cohortes publicas.

El modelo es relevante ahora porque publica un backtest temporal con corte congelado (<= 2020, <= 2022 y leave-upadacitinib-out) que permite evaluar la capacidad predictiva sin fuga de informacion, y porque el dataset de entrenamiento se ha depurado para que ninguna relacion dependa de fuentes cuya licencia prohiba la redistribucion. Es un modelo de investigacion, no un sistema clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heterogeneous multi-relational Graph Attention Network (`RGAT-4H`, 4 cabezas) con decodificador asimetrico `ComplEx` hermitiano en ℂ⁶⁴; reranker de segunda etapa `DenseCurativeReranker` (wide-and-deep cross-encoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de grafos; no tiene ventana de contexto en tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | `relational_gnn.pt` (PyTorch); repo de 0.5 GB |

## Arquitectura y entrenamiento

La primera etapa es una GNN relacional con atencion de 4 cabezas (`RGAT-4H`) sobre un grafo heterogeneo de 18.309 entidades y 95.236 relaciones, acoplada a un decodificador de enlaces `ComplEx` asimetrico que opera en ℂ⁶⁴. Cada nodo se representa con 1.936 dimensiones multimodales: 768 dimensiones de embeddings de texto contextual (encoder BioRED BiomedBERT afinado, publicado como `vitiligo-initiative/vitiligo-relation-extractor`), 1.024 dimensiones de huellas quimicas Morgan/ECFP4 (r = 2) extraidas con RDKit de SMILES canonicos de PubChem y ChEMBL, 128 dimensiones de familias funcionales proteicas (dominios de HGNC/UniProt) y 16 dimensiones de perfil transcriptomico entre cohortes (`vitiligo.gnn.geo_meta`), procedentes de GSE311770, GSE186928, GSE256271, GSE272551, GSE150954, GSE344141 y GSE298871, ademas de la puntuacion GWAS del Catalog. Las 1.936 columnas son reconstruibles bit a bit desde las entradas crudas mediante `vitiligo gnn check-features`.

La segunda etapa es un reranker wide-and-deep de tipo cross-encoder que refina los candidatos generados por la GNN. La model card no detalla el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO; si documenta que las dimensiones transcriptomicas de GSE150954, GSE344141 y GWAS estuvieron a cero hasta el 22 de noviembre de 2026 por un fallo de parseo, y que rellenarlas apenas altera la prediccion de enlaces (variacion de MRR filtrado en test de −0,0015, +0,0035 y +0,0006 con semillas 42, 7 y 2026, dentro de una dispersion entre semillas de 0,011; Hits@10 filtrado subio 0,4 puntos). La model card indica que hasta el 23 de noviembre de 2026 el modelo tambien vio dos relaciones farmaco-diana (`monobenzone–TYR` y `ruxolitinib–JAK1`) que el dataset excluye por restingir solo en DrugBank; el constructor del dataset ya las elimina. La dimension GSE171161, citada anteriormente, no se lee.

## Capacidades

- Prediccion de enlaces en grafos de conocimiento biomedicos: genera hipotesis de relaciones entre entidades (farmaco-diana, gen-enfermedad, transcriptoma-fenotipo) para la investigacion del vitiligo.
- Representacion multimodal de entidades: fusiona texto contextual (BiomedBERT), estructura quimica (Morgan/ECFP4), dominios proteicos y transcripcion de cohortes en un unico vector de 1.936 dimensiones.
- Extraccion de caracteristicas (`feature-extraction` segun el pipeline declarado), util para integrar el modelo en pipelines de descubrimiento de farmacos.
- Reranking de segunda etapa mediante un cross-encoder wide-and-deep que refina las puntuaciones de la GNN.
- Modelado de tres ejes biologicos especificos: desarme de CD8⁺ TRM, movilizacion de McSC y supresion de la barrera `PDE4B`.
- Backtest temporal con corte congelado (<= 2020, <= 2022 y leave-upadacitinib-out) para validar generalizacion sin fuga.
- No dispone de capacidades generativas de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Generacion in silico de hipotesis farmaco-diana: el modelo predice enlaces entre candidatos quimicos (representados con ECFP4) y dianas proteicas (dominios HGNC/UniProt) del grafo, priorizando combinaciones a validar experimentalmente en el contexto del vitiligo.
- Priorizacion de mecanismos de recaida: usando el eje CD8⁺ TRM, el modelo puede puntuar relaciones entre genes y fenotipos de memoria residente para explorar estrategias de desarme que reduzcan la recaida tras suspender el tratamiento.
- Identificacion de barreras de no respuesta a PDE4: con la dimension transcriptomica de `GSE256271` y la senal `PDE4B` (+9,09 log₂FC en no respondedores), el modelo puede generar hipotesis de combinaciones que reviertan esa barrera.
- Analisis de movilizacion de celulas madre de melanocitos: las dimensiones de `GSE150954` (celulas precursoras del bulbo folicular y piel tratada con NB-UVB) permiten interrogar el grafo para hipotesis de repigmentacion.
- Enriquecimiento de grafos de conocimiento biomedicos: el pipeline `feature-extraction` permite generar embeddings de entidades nuevas para integrarlas en el grafo de 18.309 entidades y 95.236 relaciones.
- Reanclaje de candidatos en pipelines de descubrimiento: el reranker wide-and-deep de segunda etapa se puede aplicar sobre listas amplias de candidatos generadas por la GNN para reducir falsos positivos antes de validacion wet-lab.
- Evaluacion retrospectiva de descubrimiento: el backtest temporal con corte congelado permite medir si el modelo habria priorizado farmacos o dianas relevantes antes de su publicacion.

## Benchmarks y rendimiento

La model card no publica una tabla de benchmarks con cifras de MMLU, HumanEval, GSM8K u otros similares. Documenta dos unicos resultados cuantitativos del experimental de ablation sobre dimensiones transcriptomicas, con semillas 42, 7 y 2026:

| Metrica | Variacion al añadir dimensiones GSE150954/GSE344141/GWAS |
|---|---|
| MRR filtrado en test | −0,0015 / +0,0035 / +0,0006 (dispersion entre semillas: 0,011) |
| Hits@10 filtrado | +0,4 puntos en cada semilla |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repo ocupa 0,5 GB, pero la model card no indica el consumo en VRAM ni la cuantizacion).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; con un repo de 0,5 GB es plausible que quepa en GPU consumer, pero no hay dato confirmado en la informacion proporcionada.
- Opciones de despliegue: el modelo usa PyTorch Geometric (`relational_gnn.pt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican al ser una GNN.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada (ni parametros, ni contexto, ni benchmarks de alternativas especificas para prediccion de enlaces en grafos biomedicos del vitiligo).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vitiligo-relational-gnn | no disponible | no aplica | no disponible | apache-2.0 | Hugging Face |
| Alternativas de GNN biomedica | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card declara explicitamente que las salidas son hipotesis computacionales y no regimenes clinicos validados ni resultados experimentales de interaccion farmaco-farmaco.
- Sesgos de datos: el grafo se construye con fuentes publicas (PubChem, ChEMBL, HGNC/UniProt, GEO, GWAS Catalog); la cobertura depende de la composicion de esas cohortes y de los genes presentes (por ejemplo, 116 entidades con puntuacion GWAS).
- Riesgo de alucinacion de relaciones: al ser un modelo de link prediction, puede generar asociaciones plausibles pero no validadas; requiere verificacion experimental.
- Idioma: solo ingles (`en`); las entidades textuales se codifican con BiomedBERT afinado en ingles.
- Restricciones de licencia de datos: se excluyeron dos relaciones (`monobenzone–TYR` y `ruxolitinib–JAK1`) por restingir solo en DrugBank; el modelo debe reentrenarse si se cambia el dataset para mantener la coherencia.
- Caveats de reproducibilidad: la model card documenta fallos de parseo previos en dimensiones transcriptomicas y la no lectura de `GSE171161`; conviene verificar el dataset con `vitiligo gnn check-features` antes de reentrenar.
- Sin datos de VRAM ni de cuantizacion: no hay guia publicada para despliegue en produccion.
- No apto para decisiones clinicas: no debe usarse para prescripcion, diagnostico ni como sustituto de validacion wet-lab.

## Enlaces

- Hugging Face: https://huggingface.co/vitiligo-initiative/vitiligo-relational-gnn
- Codigo fuente: https://github.com/recepsirin/vitiligo-initiative
- Demo interactiva (Space): https://huggingface.co/spaces/vitiligo-initiative/vitiligo-discovery-suite
- Dataset del grafo de conocimiento: https://huggingface.co/datasets/vitiligo-initiative/vitiligo-knowledge-graph
- Checkpoint del extractor de relaciones: https://huggingface.co/vitiligo-initiative/vitiligo-relation-extractor
- DOI (Zenodo v1.7.0): https://doi.org/10.5281/zenodo.25637393
- DOI concepto: https://doi.org/10.5281/zenodo.25288392
- Backtest temporal (documentacion): https://github.com/recepsirin/vitiligo-initiative/blob/master/docs/gnn-temporal-backtest.md
- Backtest temporal (JSON): https://github.com/recepsirin/vitiligo-initiative/blob/master/docs/gnn-temporal-backtest.json
- Resultados de busqueda web sin relacion con el modelo (informacion general sobre el vitiligo): medecindirect.fr, fr.wikipedia.org/wiki/Vitiligo, ameli.fr, indexsante.ca, afvitiligo.com
