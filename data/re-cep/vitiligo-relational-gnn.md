# re-cep/vitiligo-relational-gnn

## Resumen

`re-cep/vitiligo-relational-gnn` es un sistema de dos etapas para generación de hipótesis in silico en vitíligo, desarrollado por The Vitiligo Initiative (autor de Hugging Face: `re-cep`). Combina una red de atención sobre grafos relacionales heterogéneos (`RGAT-4H`) con un decodificador de enlaces asimétrico `ComplEx` en el espacio complejo ℂ⁶⁴, y un reranker cross-encoder de segunda etapa (`DenseCurativeReranker`, arquitectura wide-and-deep).

El modelo opera sobre un grafo de conocimiento biomédico con 18.309 entidades y 95.236 relaciones, y representa cada entidad con un vector multimodal de 1.936 dimensiones: 768 dimensiones de texto contextual (BioRED BiomedBERT ajustado), 1.024 de huellas químicas Morgan/ECFP4 (r = 2), 128 de familias funcionales de proteínas y 16 de perfiles transcriptómicos cruzados de cohortes GEO y asociaciones GWAS. La tarea declarada es `feature-extraction` y el caso de uso principal es la predicción de enlaces (link prediction) para priorizar combinaciones fármaco-diana en tres ejes biológicos: desarme de células T residentes de memoria CD8⁺ (TRM), movilización de células madre de melanocitos (McSC) y supresión de la barrera de no respuesta mediada por `PDE4B`.

Es relevante porque aborda un problema clínico concreto (la recaída tras suspender tratamiento, documentada en un 34,2 % de 76 pacientes con repigmentación ≥ 80 %, y un 26,3 % en el primer año) mediante un grafo auditable: todas las columnas de características se reconstruyen bit a bit desde las fuentes crudas. El repositorio ocupa 0,5 GB y se publica bajo licencia Apache 2.0, con la salvedad explícita de que sus salidas son hipótesis computacionales y no regímenes clínicos validados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GNN relacional heterogéneo: RGAT de 4 cabezas (`RGAT-4H`) con decodificador de enlaces `ComplEx` asimétrico (Hermitian) en ℂ⁶⁴; segunda etapa: cross-encoder wide-and-deep (`DenseCurativeReranker`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; opera sobre grafo con 18.309 entidades y 95.236 relaciones, y representaciones de nodo de 1.936 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (checkpoint PyTorch `relational_gnn.pt` según la model card; no se indica formato de serialización adicional) |

## Arquitectura y entrenamiento

La primera etapa es una red de atención sobre grafos relacionales con 4 cabezas (`RGAT-4H`) que propaga mensajes a lo largo de aristas tipadas de un grafo heterogéneo, seguida de un decodificador de enlaces `ComplEx` que modela relaciones asimétricas mediante producto de Hermite en el espacio complejo ℂ⁶⁴ (64 dimensiones complejas por entidad). La representación de cada nodo es la concatenación de cuatro modalidades: 768 dimensiones de texto procedentes de un BiomedBERT ajustado sobre BioRED (`vitiligo-initiative/vitiligo-relation-extractor`), 1.024 bits de huellas Morgan/ECFP4 con radio 2 extraídas con RDKit de SMILES canónicos de PubChem y ChEMBL, 128 dimensiones multi-hot de dominios proteicos de HGNC/UniProt y 16 dimensiones transcriptómicas.

Las 16 dimensiones transcriptómicas provienen de ocho fuentes, cada una con dos o más dimensiones: `GSE311770` (105 biopsias de piel, log₂FC lesional y perilesional frente a sana, expresión basal y varianza entre pacientes, 4-D); `GSE186928` (5 pacientes emparejados, 2-D); `GSE256271` (respondedores frente a no respondedores, con `PDE4B` +9,09 log₂FC en no respondedores, 2-D); `GSE272551` (respuestas a crisaborole y pan-PDE4 a 72 h, 2-D); `GSE150954` (precursores de melanocitos y queratinocitos del bulbo folicular con NB-UVB frente a piel vitilígica sin tratar, 2-D); `GSE344141` (piel de ratón con fluoxetina, genes mapeados a símbolos humanos, 1-D); `GSE298871` unicelular (puntuaciones de efector T y de depleción de melanocitos, 2-D); y GWAS Catalog (asociación más fuerte entre 157 genes, −log₁₀ p con tope en 10, 1-D). La model card documenta que hasta el 22 de noviembre de 2026 las dimensiones de `GSE150954`, `GSE344141` y GWAS estaban a cero por errores de análisis, y que rellenarlas apenas mueve la predicción de enlaces: el MRR filtrado de test cambia −0,0015, +0,0035 y +0,0006 con semillas 42, 7 y 2026, dentro de una dispersión entre semillas de 0,011, mientras que Hits@10 filtrado sube 0,4 puntos en cada semilla. `GSE171161`, mencionada anteriormente, no se lee.

El entrenamiento se realiza exclusivamente sobre el grafo que publica `vitiligo-initiative/vitiligo-knowledge-graph` (17.139 + 1.170 entidades y 92.816 + 1.727 relaciones procedentes del release, más 693 relaciones CC BY-SA 4.0 de WHO ICTRP). Hasta el 23 de noviembre de 2026 el modelo también veía dos relaciones fármaco-diana presentes solo en DrugBank (`monobenzone–TYR` y `ruxolitinib–JAK1`), excluidas del release por las condiciones de redistribución de DrugBank; el constructor del conjunto de datos ya las elimina. La model card no indica el número de tokens ni si hubo RLHF o DPO, que no resultan aplicables a este tipo de modelo. Como validación añadida se publica un backtest temporal con corte congelado y fuga cero (cortes ≤ 2020 y ≤ 2022, y variante leave-upadacitinib-out).

## Capacidades

- Predicción de enlaces (link prediction) en un grafo biomédico heterogéneo de relaciones fármaco-diana, gen-enfermedad y asociaciones transcriptómicas.
- Extracción de características multimodales por entidad: embeddings textuales de 768 dimensiones, huellas químicas Morgan/ECFP4 de 1.024 bits, dominios proteicos de 128 dimensiones y perfiles transcriptómicos de 16 dimensiones.
- Codificación de relaciones asimétricas con el decodificador `ComplEx` en ℂ⁶⁴, adecuada para direccionalidad fármaco→diana.
- Reranking de candidatos mediante cross-encoder wide-and-deep (`DenseCurativeReranker`) como segunda etapa.
- Generación de hipótesis in silico en tres ejes biológicos del vitíligo: desarme de CD8⁺ TRM, movilización de McSC y supresión de la barrera `PDE4B` en no respondedores.
- Reconstrucción verificable de características mediante `vitiligo gnn check-features` y construcción de conjuntos nuevos con `vitiligo gnn build-dataset`.
- Integración con PyTorch Geometric (etiqueta `pytorch-geometric`) y uso como extractor de características (`pipeline_tag: feature-extraction`).
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponible (no son capacidades de este modelo).
- Capacidades multilingües: limitadas a inglés (`language: en`).

## Casos de uso

- Priorización de combinaciones fármaco-diana para vitíligo: el modelo puntúa aristas candidatas en el grafo y permite ordenar pares nuevos por probabilidad de relación, útil para generar listas cortas antes de validación experimental húmeda.
- Selección de candidatos frente a la recaída por células T residentes de memoria: las dimensiones transcriptómicas de `GSE298871` codifican una puntuación de efector T y depleción de melanocitos, de modo que el modelo puede buscar combinaciones que actúen sobre CD8⁺ TRM.
- Búsqueda de agentes para pacientes no respondedores a inhibidores de JAK: las 2 dimensiones de `GSE256271` recogen la sobreexpresión de `PDE4B` (+9,09 log₂FC), y el decodificador puede proponer asociaciones que ataquen esa barrera.
- Integración de conocimiento químico y transcriptómico en una sola consulta: al concatenar huellas ECFP4 con perfiles de expresión, cualquier cribado de reposicionamiento de fármacos puede filtrar por similitud estructural y coherencia transcripcional simultáneamente.
- Reposicionamiento en piel con datos de UVB y foliculares: las dimensiones de `GSE150954` y `GSE344141` permiten puntuar dianas implicadas en precursores de melanocitos del bulbo folicular y en respuesta a fluoxetina en ratón como proxy.
- Auditoría y validación temporal de hipótesis: el backtest con corte congelado (≤ 2020, ≤ 2022, leave-upadacitinib-out) sirve para verificar que las predicciones no dependen de conocimiento posterior al corte, un requisito habitual en publicaciones de descubrimiento de fármacos.
- Generación de características para modelos downstream: el pipeline `feature-extraction` expone los vectores de 1.936 dimensiones por entidad, reutilizables como entrada de clasificadores o de análisis de enriquecimiento.
- Análisis exploratorio interactivo en la suite de descubrimiento: el Space `vitiligo-initiative/vitiligo-discovery-suite` permite consultar hipótesis sin montar la infraestructura completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es una GNN de predicción de enlaces y no un modelo de lenguaje.

Métricas específicas del dominio reportadas en la model card (ablation de las dimensiones transcriptómicas, tres semillas):

| Metrica | Semilla 42 | Semilla 7 | Semilla 2026 | Observacion |
|---|---|---|---|---|
| Variacion de MRR filtrado (test) | −0,0015 | +0,0035 | +0,0006 | Dentro de la dispersion entre semillas (0,011) |
| Variacion de Hits@10 filtrado (test) | +0,4 puntos | +0,4 puntos | +0,4 puntos | Al rellenar las dimensiones de `GSE150954`, `GSE344141` y GWAS |

Valores absolutos de MRR y Hits@10, y resultados comparativos con otros modelos, no disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,5 GB y el checkpoint se serializa como `relational_gnn.pt`, pero no se publican requisitos de memoria.
- GPU recomendadas: no disponible. Al tratarse de una GNN con 18.309 nodos y vectores de 1.936 dimensiones, la huella de memoria es pequeña frente a modelos de lenguaje, pero la model card no especifica GPU objetivos (A100, H100, RTX 4090 u otras).
- En consumer GPU: no disponible de forma explícita; el tamaño del repositorio (0,5 GB) sugiere que la inferencia cabe en GPU de consumo, pero no hay confirmación en la documentación.
- Opciones de despliegue: el código fuente está en `github.com/recepsirin/vitiligo-initiative` y se apoya en PyTorch Geometric; no se listan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a una GNN). Existe una suite interactiva en Hugging Face Spaces (`vitiligo-initiative/vitiligo-discovery-suite`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `re-cep/vitiligo-relational-gnn` | no disponible | no disponible (grafo de 18.309 entidades y 95.236 relaciones) | Predicción de enlaces en grafo biomédico de vitíligo | Apache 2.0 | Hugging Face, repo 0,5 GB, 0 descargas y 0 likes |
| `vitiligo-initiative/vitiligo-relation-extractor` | no disponible | no disponible | Extractor de relaciones biomédicas (encoder BiomedBERT) | no disponible | Hugging Face (componente del mismo proyecto) |
| `vitiligo-initiative/vitiligo-knowledge-graph` | no disponible | no disponible | Conjunto de datos de grafo de conocimiento | no disponible | Hugging Face Datasets |

No se han identificado modelos externos directamente comparables (misma tarea, mismo dominio o mismo tamaño) en la información disponible.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la model card advierte que las salidas son hipótesis computacionales y no regímenes clínicos validados ni resultados experimentales de interacción farmacológica.
- Sesgo de dominio: el grafo está centrado en vitíligo y en tres ejes biológicos concretos; fuera de ese ámbito las predicciones no son fiables.
- Idioma: solo se declara inglés como idioma; las entradas textuales deben pasar por el BiomedBERT ajustado en inglés.
- Riesgo de alucinación: en una GNN de predicción de enlaces se manifiesta como aristas puntuadas alta probabilidad sin respaldo experimental; conviene filtrar por umbral y validar húmedamente.
- Dependencia de datos: cualquier relación eliminada del grafo (por ejemplo, las dos relaciones dependientes de DrugBank: `monobenzone–TYR` y `ruxolitinib–JAK1`) deja de ser aprendida, de modo que el modelo no puede razonar sobre ellas.
- Trazabilidad de características: la model card documenta errores previos de análisis que dejaron a cero las dimensiones de `GSE150954`, `GSE344141` y GWAS hasta el 22 de noviembre de 2026; conviene verificar la versión de características con `vitiligo gnn check-features` antes de replicar resultados.
- Transparencia: no se publican el número de parámetros, los requisitos de hardware ni valores absolutos de métricas de enlaces (MRR, Hits@10), lo que dificulta una evaluación independiente del rendimiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el aviso de "solo investigación" y la exclusión de datos DrugBank del grafo son condiciones a tener en cuenta en producción y en redistribución.
- Datos de origen limitados en tamaño: varias cohortes transcriptómicas tienen muy pocas muestras (por ejemplo, `GSE186928` con 5 pacientes emparejados), lo que limita la generalización de las dimensiones asociadas.
- Madurez del artefacto: 0 descargas y 0 likes en Hugging Face en la fecha de actualización (25 de diciembre de 2026); no hay evidencia pública de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/re-cep/vitiligo-relational-gnn
- Código fuente: https://github.com/recepsirin/vitiligo-initiative
- Suite de descubrimiento interactiva: https://huggingface.co/spaces/vitiligo-initiative/vitiligo-discovery-suite
- Grafo de conocimiento (dataset): https://huggingface.co/datasets/vitiligo-initiative/vitiligo-knowledge-graph
- Checkpoint del extractor de relaciones: https://huggingface.co/vitiligo-initiative/vitiligo-relation-extractor
- DOI de archivo (Zenodo v1.7.0): https://doi.org/10.5281/zenodo.25637393
- DOI conceptual: https://doi.org/10.5281/zenodo.25288392
- Backtest temporal (documento): https://github.com/recepsirin/vitiligo-initiative/blob/master/docs/gnn-temporal-backtest.md
- Backtest temporal (JSON): https://github.com/recepsirin/vitiligo-initiative/blob/master/docs/gnn-temporal-backtest.json
