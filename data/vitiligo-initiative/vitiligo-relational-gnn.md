# vitiligo-initiative/vitiligo-relational-gnn

## Resumen

`vitiligo-initiative/vitiligo-relational-gnn` es un sistema de dos etapas desarrollado por The Vitiligo Initiative para la generacion de hipotesis in silico sobre el vitiligo. La primera etapa es una red de atencion sobre grafos heterogenea y multi-relacional (`RGAT-4H` con decodificador asimetrico `ComplEx` en C^64) que opera sobre un grafo de conocimiento de 18.309 entidades y 95.236 relaciones; la segunda es un reranker cross-encoder wide-and-deep (`DenseCurativeReranker`). El objetivo es predecir enlaces (pares farmaco-diana, gen-enfermedad, relaciones transcriptomicas) en tres ejes biologicos: desarme de celulas T CD8+ TRM residentes de memoria, movilizacion de celulas madre de melanocitos (McSC) y supresion de la barrera de no respondedores mediada por `PDE4B`.

El modelo combina representaciones de nodo multimodales de 1.936 dimensiones: embeddings textuales de 768 dimensiones de un BiomedBERT afinado (`vitiligo-initiative/vitiligo-relation-extractor`), huellas quimicas Morgan/ECFP4 de 1.024 bits, familias funcionales de proteinas de 128 dimensiones y un perfil transcriptomico cruzado de 16 dimensiones construido a partir de ocho cohortes GEO y del catalogo GWAS. No es un modelo generativo de lenguaje: su pipeline declarado en Hugging Face es `feature-extraction` y su salida son puntuaciones de enlace y rankings de hipotesis.

Es relevante porque publica un backtest temporal con corte congelado sin fuga de datos (`<= 2020`, `<= 2022` y leave-upadacitinib-out), junto con el grafo de entrenamiento exacto como dataset abierto y un DOI de archivo en Zenodo. La licencia Apache 2.0 y la disponibilidad del codigo y del grafo permiten reproducir el pipeline completo, algo poco habitual en modelos biomedicos de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de atencion sobre grafos relacional multi-cabeza (RGAT-4H) con decodificador de enlaces `ComplEx` hermitiano asimetrico en C^64, mas reranker cross-encoder wide-and-deep (`DenseCurativeReranker`) en etapa 2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo sobre grafo, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | `.pt` (PyTorch); tamano del repositorio 0,5 GB |

## Arquitectura y entrenamiento

La etapa 1 construye representaciones de nodo de 1.936 dimensiones para 18.309 entidades combinando cuatro modalidades. Los embeddings de texto de 768 dimensiones provienen de un BioRED BiomedBERT afinado. Las huellas estructurales quimicas de 1.024 bits son vectores Morgan/ECFP4 (radio r = 2) extraidos de SMILES canonicos de PubChem y ChEMBL mediante RDKit. Las familias funcionales de proteinas ocupan 128 dimensiones como vectores multi-hot de dominios de HGNC/UniProt. Por ultimo, 16 dimensiones recogen perfiles transcriptomicos de cohortes: `GSE311770` (105 biopsias de piel, log2FC lesional y perilesional frente a sano, expresion basal y varianza entre pacientes), `GSE186928` (5 pacientes emparejados), `GSE256271` (respondedores frente a no respondedores, con `PDE4B` +9,09 log2FC en no respondedores), `GSE272551` (respuestas a crisaborole y pan-PDE4 a 72 h), `GSE150954` (precursores de melanocitos y queratinocitos del bulbo folicular con NB-UVB), `GSE344141` (piel de raton con fluoxetina, genes mapeados por simbolo), `GSE298871` (puntuaciones de celulas T efectoras y de deplecion de melanocitos en celulas unicas) y la asociacion GWAS mas fuerte por gen, con -log10 p topado en 10. Las 1.936 columnas son reconstruibles bit a bit mediante `vitiligo gnn check-features`.

Sobre ese grafo se aplica atencion relacional de cuatro cabezas con un decodificador `ComplEx` que modela relaciones asimetricas mediante productos hermitianos en espacio complejo de 64 dimensiones. El grafo de entrenamiento publicado contiene 18.309 entidades y 95.236 relaciones, e incorpora 1.727 relaciones de WHO ICTRP y 693 con licencia CC BY-SA 4.0. Hasta el 23 de noviembre de 2026 el modelo veia dos relaciones farmaco-diana excluidas por las condiciones de DrugBank (`monobenzone-TYR` y `ruxolitinib-JAK1`); el constructor del dataset las elimina ahora, de modo que todo lo que el modelo aprende esta publicado. El efecto de rellenar las dimensiones transcriptomicas que antes estaban a cero se midio en entrenamientos con y sin ellas sobre las mismas particiones (semillas 42, 7 y 2026): el MRR filtrado en test cambio en -0,0015, +0,0035 y +0,0006, dentro de una dispersion entre semillas de 0,011, y Hits@10 filtrado subio 0,4 puntos en cada caso.

## Capacidades

- Prediccion de enlaces en grafo heterogeneo multi-relacional: pares farmaco-diana, asociaciones gen-enfermedad y relaciones extraidas de literatura y repositorios clinicos.
- Reranking de hipotesis mediante cross-encoder wide-and-deep (`DenseCurativeReranker`) como etapa 2 sobre los candidatos de la etapa 1.
- Extraccion de caracteristicas multimodales: integracion de embeddings textuales biomedicos, huellas quimicas Morgan/ECFP4, dominios proteicos y perfiles transcriptomicos en un unico vector de 1.936 dimensiones.
- Razonamiento sobre relaciones asimetricas gracias al decodificador `ComplEx` hermitiano, adecuado para dirigir interacciones que no son simetricas.
- Capacidad de busqueda de hipotesis orientada a tres ejes biologicos concretos: desarme de CD8+ TRM, movilizacion de McSC y supresion de la barrera `PDE4B`.
- No dispone de generacion de texto, tool calling, soporte de agentes, vision ni audio.
- Multilingue: no; unicamente ingles en la documentacion y etiquetas del repositorio.
- Backtest temporal reproducible con cortes congelados (`<= 2020`, `<= 2022`) y validacion leave-upadacitinib-out para evaluar capacidad de generalizacion a farmacos no vistos.

## Casos de uso

- Priorizacion de farmacos para vitiligo: puntuar todos los pares existentes farmaco-diana del grafo y ordenar los candidatos por probabilidad de enlace en los tres ejes biologicos, para seleccionar compuestos a validar experimentalmente.
- Reposicionamiento de farmacos PDE4: evaluar los pares farmaco-PDE4B y farmaco-dianas relacionadas para detectar compuestos alternativos orientados a la carga transcripcional de `PDE4B` que describe `GSE256271`.
- Generacion de hipotesis sobre celulas T residentes de memoria: usar el modelo para puntuar posibles interacciones entre dianas de superficie (marcadores TRM) y farmacos ya mapeados en el grafo, con el objetivo de identificar combinaciones que desarmen CD8+ TRM sin recomenzar respuesta sistemica.
- Reranking sobre extraccion de literatura: alimentar el cross-encoder de etapa 2 con las relaciones extraidas por `vitiligo-relation-extractor` y quedarse con las de mayor puntuacion, reduciendo el ruido de extraccion automatica.
- Integracion transcriptomica en una consulta concreta: enriquecer consultas de descubrimiento con el perfil de expresion de un gen en las ocho cohortes y comprobar que genes con alta asociacion GWAS obtienen una probabilidad de relacion farmaco-diana mayor que genes sin ella.
- Evaluacion de sesgo en ensayos publicados: usar el backtest temporal `<= 2020` para auditar si las hipotesis generadas a partir de datos disponibles hoy eran alcanzables antes de esa fecha y no desde el propio desempeno retrospectivo.
- Exploracion interactiva en el suite publico: consultar hipotesis y rankings en el Space `vitiligo-initiative/vitiligo-discovery-suite` antes de lanzar analisis locales con `vitiligo gnn build-dataset`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor publica unicamente una medicion de ablacion sobre dimensiones transcriptomicas (cambios de MRR filtrado de -0,0015, +0,0035 y +0,0006 segun semilla, dispersion entre semillas 0,011, y aumento de 0,4 puntos en Hits@10 filtrado), pero los valores absolutos de MRR, Hits@10 y demás metricas de los backtests temporales estan en `docs/gnn-temporal-backtest.json`, fichero cuyo contenido no se incluye en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,5 GB, pero el card no detalla el reparto entre pesos del GNN, del reranker, de BiomedBERT y de artefactos auxiliares.
- GPU recomendadas: no disponible. Al tratarse de un GNN sobre un grafo de 18.309 entidades y 95.236 relaciones, la inferencia no precisa GPUs de datacenter de gama alta, pero no se han publicado cifras concretas.
- Encaje en GPU de consumo: no disponible. La operacion de inferencia sobre ese tamano de grafo es compatible con GPU de consumo recientes, pero no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: el repositorio incluye codigo propio en Python (`github.com/recepsirin/vitiligo-initiative`) con comandos `vitiligo gnn check-features` y `vitiligo gnn build-dataset`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, coherente con que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.
- Dependencias relevantes: PyTorch, PyTorch Geometric, RDKit, un checkpoint de BiomedBERT, acceso a MyGene.info en la primera ejecucion (cacheado despues) y los ficheros GEO de las series citadas.

## Comparativa con modelos similares

No se ha publicado informacion sobre modelos comparables en la informacion proporcionada. Existen aproximaciones generales de prediccion de enlaces farmaco-diana (por ejemplo, arquitecturas basadas en Knowledge Graph Embedding o en GNN sobre grafos biomedicos), pero no hay datos comparativos en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vitiligo-relational-gnn` | no disponible | no aplica (grafo) | solo ablacion interna | apache-2.0 | Hugging Face y GitHub |
| Alternativas de la categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente en investigacion: el propio autor declara que las salidas son hipotesis computacionales, no regimenes clinicos validados ni resultados experimentales de interacciones entre farmacos.
- Sesgo de dominio: el grafo y los perfiles transcriptomicos estan centrados en el vitiligo y en las cohortes seleccionadas; el modelo no esta disenado para otras enfermedades ni como predictor general de farmaco-diana.
- Sesgo de cobertura: la unidad de analisis es el grafo publicado; genes, farmacos o relaciones ausentes del corpus no generan predicciones fiables.
- Riesgo de sobreajuste temporal: el modelo se entrena sobre relaciones disponibles en el corpus, de modo que las hipotesis retrospectivas resultan mas faciles de reproducir que las prospectivas; el autor intenta mitigarlo con los backtests de corte congelado.
- Limitaciones de idioma: la documentacion y las etiquetas estan solo en ingles, y las fuentes textuales son publicaciones en ese idioma.
- Restricciones de licencia: Apache 2.0 en el modelo, pero el dataset de entrenamiento incorpora material limitado por condiciones de redistribucion (DrugBank; relaciones WHO ICTRP bajo sus propios terminos y relaciones con licencia CC BY-SA 4.0). Quien redistribuya derivados debe respetar esas condiciones, tal como el autor hace eliminando las relaciones solo-DrugBank.
- Caveat de reproducibilidad: las dimensiones transcriptomicas `GSE150954`, `GSE344141` y GWAS estuvieron a cero hasta el 22 de noviembre de 2026, de modo que compare siempre fechas y versiones del repositorio antes de reproducir resultados.
- No dispone de interfaz de chat ni de generacion de texto: no puede emplearse como sistema generativo para explicar sus predicciones sin un modulo adicional.
- No disponibles: licencia de los modelos base BiomedBERT subyacentes no detallada en la informacion, requisitos de hardware concretos ni cifras de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vitiligo-initiative/vitiligo-relational-gnn
- Codigo fuente: https://github.com/recepsirin/vitiligo-initiative
- Suite de descubrimiento interactivo: https://huggingface.co/spaces/vitiligo-initiative/vitiligo-discovery-suite
- Grafo de conocimiento (dataset): https://huggingface.co/datasets/vitiligo-initiative/vitiligo-knowledge-graph
- Checkpoint del extractor de relaciones: https://huggingface.co/vitiligo-initiative/vitiligo-relation-extractor
- DOI de archivo (Zenodo v1.6.1): https://doi.org/10.5281/zenodo.25452855
- DOI conceptual: https://doi.org/10.5281/zenodo.25288392
- Backtest temporal (documento): https://github.com/recepsirin/vitiligo-initiative/blob/master/docs/gnn-temporal-backtest.md
- Backtest temporal (JSON): https://github.com/recepsirin/vitiligo-initiative/blob/master/docs/gnn-temporal-backtest.json
