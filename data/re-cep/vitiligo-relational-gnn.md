# re-cep/vitiligo-relational-gnn

## Resumen

El modelo `re-cep/vitiligo-relational-gnn` es un sistema de dos etapas desarrollado por The Vitiligo Initiative para la generacion de hipotesis in silico en el ambito del vitiligo. La primera etapa es una red de atencion sobre grafos heterogenea y multi-relacional (`RGAT-4H`) con un decodificador de enlaces `ComplEx` hermitico asimetrico en el espacio complejo ℂ⁶⁴, que opera sobre un grafo de conocimiento biomedico de 18.309 entidades y 95.236 relaciones. La segunda etapa es un reranker cross-encoder "wide-and-deep" (`DenseCurativeReranker`) que refina las predicciones de enlaces generadas por el GNN.

El modelo aborda tres ejes biologicos concretos del vitiligo: el desarme de las celulas T de memoria residente CD8⁺ TRM, la movilizacion de celulas madre de melanocitos (McSC) y la supresion de la barrera de no respuesta mediada por `PDE4B`. Cada entidad del grafo se representa con un vector multimodal de 1.936 dimensiones que combina embeddings contextuales de BiomedBERT (768D), huellas quimicas Morgan/ECFP4 (1.024D), familias funcionales proteicas (128D) y perfiles transcriptomicos multi-cohorte (16D).

Es relevante porque integra datos de expresion genica de multiples estudios GEO, asociaciones GWAS, mecanismos ChEMBL y resultados de ensayos clinicos en un unico espacio de representacion, lo que permite predecir relaciones farmaco-diana no observadas. Su licencia Apache 2.0 y la publicacion del grafo de conocimiento subyacente facilitan la reproducibilidad. El modelo esta pensado exclusivamente para investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RGAT-4H (Relational Graph Attention Network, 4 cabezas) + decodificador ComplEx hermitico en ℂ⁶⁴; etapa 2: cross-encoder wide-and-deep (1.172D → 32D → 1D) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre grafo, no sobre secuencias) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch); `relational_gnn.pt`, `dense_reranker.pt` |
| Dimension de nodo | 1.936D (768 texto + 1.024 quimica + 128 proteica + 16 transcriptomica) |
| Dimension de embedding de relacion | 64 (espacio complejo ℂ⁶⁴) |
| Grafo de entrenamiento | 18.309 entidades, 95.236 relaciones |
| Framework | PyTorch Geometric |
| Tamano del repo | 0,5 GB |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

La etapa 1 es una red de atencion sobre grafos relacional con 4 cabezas (`RGAT-4H`) que realiza paso de mensajes ponderado por aristas, escalado segun una jerarquia causal que va desde resultados de ensayos clinicos aleatorizados (`posted_result`) hasta aserciones de literatura, pasando por `chembl_mechanism`, `geo_punch_biopsies`, `wikipathways` y `go`. El decodificador de enlaces es un producto interno hermitico asimetrico en ℂ⁶⁴ con puntuacion `score(h, r, t) = Re(⟨h, r, conj(t)⟩)`. El entrenamiento usa mini-batches con pesos de perdida balanceados por relacion (conteo de relacion elevado a −0,2, con `CHANGES` penalizado adicionalmente) y muestreo negativo auto-adversarial con restricciones de tipo y temperatura 1,0.

Las representaciones de nodo son multimodales: embeddings de un BiomedBERT afinado (`re-cep/vitiligo-relation-extractor`), huellas Morgan/ECFP4 (r = 2) extraidas de SMILES canonicos via RDKit, dominios proteicos multi-hot de HGNC/UniProt y un perfil transcriptomico de 16 dimensiones construido a partir de ocho fuentes GEO (GSE311770, GSE186928, GSE256271, GSE272551, GSE150954, GSE344141, GSE298871) y GWAS Catalog. La etapa 2 estandariza caracteristicas por fold con z-score y aplica decaimiento L2 de pesos de 0,15, actuando como reranker denso sobre los candidatos del GNN.

## Capacidades

- Prediccion de enlaces (link prediction) sobre grafos de conocimiento biomedicos heterogeneos.
- Extraccion de caracteristicas (feature extraction) de entidades biomedicas multimodales.
- Reranking denso de hipotesis farmaco-diana mediante cross-encoder.
- Integracion de senales transcriptomicas multi-cohorte en la representacion de entidades.
- Codificacion de estructura quimica mediante fingerprints Morgan/ECFP4.
- Razonamiento sobre jerarquia causal de evidencia (ensayos clínicos > mecanismos > literatura).
- Generacion de hipotesis terapeuticas in silico para vitiligo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de LLM.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Descubrimiento de dianas terapeuticas: el modelo puede predecir relaciones farmaco-diana no observadas en el grafo de entrenamiento, priorizando candidatos para los tres ejes biologicos del vitiligo (CD8⁺ TRM, McSC y `PDE4B`).
- Priorizacion de compuestos en drug discovery: dado un conjunto de SMILES, se generan fingerprints ECFP4 y se consultan relaciones predichas con dianas asociadas a vitiligo, reduciendo el espacio de busqueda experimental.
- Reposicionamiento de farmacos: el modelo puede identificar relaciones latentes entre farmacos ya aprobados y dianas del vitiligo, aprovechando los mecanismos ChEMBL y los resultados de ensayos clinicos del grafo.
- Analisis de perfiles transcriptomicos: los 16 dimensiones transcriptomicas permiten al modelo relacionar firmas de expresion genica de biopsias lesionales con posibles intervenciones terapeuticas.
- Generacion de hipotesis para no respondedores: el modelo incorpora la senal de `PDE4B` (+9,09 log₂FC en no respondedores de GSE256271) y puede predecir combinaciones que aborden la barrera de no respuesta.
- Investigacion academica reproducible: el grafo subyacente esta publicado como dataset y las caracteristicas se reconstruyen bit a bit con `vitiligo gnn check-features`, lo que permite replicar experimentos.
- Exploracion interactiva: el Space `re-cep/vitiligo-curative-discovery` permite consultar las predicciones del modelo sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es un LLM sino un sistema de prediccion de enlaces. La model card reporta una evaluacion interna de ablacion sobre las dimensiones transcriptomicas anadidas: entrenando con y sin ellas en los mismos splits (semillas 42, 7 y 2026), el MRR filtrado en test cambio en −0,0015, +0,0035 y +0,0006 respectivamente, dentro de una dispersion entre semillas de 0,011, y el Hits@10 filtrado subio 0,4 puntos en cada semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 0,5 GB, por lo que la inferencia cabe probablemente en GPUs consumer con 8 GB o menos, pero no se especifica.
- GPU recomendadas: no disponible. Al usar PyTorch Geometric, se recomienda una GPU con soporte CUDA; el paso de mensajes sobre 18.309 nodos y 95.236 aristas es manejable en GPUs de gama media.
- Cabe en GPU consumer: probablemente si, dado el tamano del repositorio, aunque no se confirma.
- Opciones de despliegue: PyTorch + PyTorch Geometric; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a GNN).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entidades | Relaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| re-cep/vitiligo-relational-gnn | RGAT + ComplEx | 18.309 | 95.236 | Apache 2.0 | Hugging Face |
| Otros GNN biomedicos (p. ej. PrimeKG-based) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de comparacion con alternativas concretas en la informacion proporcionada. La model card no cita modelos comparables ni resultados frente a otras arquitecturas.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: las salidas son hipotesis computacionales, no regimenes clinicos validados ni resultados experimentales de interaccion farmaco-diana.
- El modelo solo esta disponible en ingles.
- Riesgo de sesgo derivado de las fuentes del grafo: la cobertura de GWAS se limita a 157 asociaciones y 116 entidades, y las cohortes GEO tienen tamanos muestrales variables.
- Dependencia de la calidad de las fuentes: relaciones basadas unicamente en DrugBank fueron eliminadas por restricciones de redistribucion, lo que puede dejar huecos en el grafo.
- Limitacion de contexto: al operar sobre un grafo fijo, no puede generalizar a entidades o relaciones fuera del grafo de entrenamiento sin reconstruir el dataset.
- Riesgo de alucinacion en el sentido de predicciones de enlaces falsos positivos; se requiere validacion experimental.
- La dimension transcriptomica tuvo errores de parseo hasta noviembre de 2026 (GSE150954, GSE344141 y GWAS a cero); aunque corregidos, el impacto en rendimiento es minimo segun la ablacion.
- Licencia Apache 2.0 permite uso comercial, pero el aviso de "research use only" del autor debe respetarse para uso clinico.
- No apto para despliegue como LLM conversacional ni para tareas de generacion de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/re-cep/vitiligo-relational-gnn
- Codigo fuente: https://github.com/recepsirin/vitiligo-initiative
- Suite interactiva: https://huggingface.co/spaces/re-cep/vitiligo-curative-discovery
- Grafo de conocimiento (dataset): https://huggingface.co/datasets/re-cep/vitiligo-knowledge-graph
- Checkpoint del extractor de relaciones: https://huggingface.co/re-cep/vitiligo-relation-extractor
