# YoungweGao/Qwen4-35B-A3B-BioSci-LoRA

## Resumen

Qwen4-35B-A3B-BioSci-LoRA es un adaptador LoRA de post-entrenamiento en dos fases sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Lo desarrolla el usuario YoungweGao y esta orientado a tareas de bioinformatica, genomica, biologia molecular, filogenomica, biologia evolutiva, escritura academica y razonamiento STEM de nivel de posgrado. El adaptador se distribuye bajo licencia Apache 2.0 y esta pensado para desplegarse sobre el modelo base mediante la libreria PEFT.

El modelo resuelve el problema de la falta de especializacion cientifica rigurosa en los LLM de proposito general: incorpora nueve "pilares" de investigacion entrenados en una primera fase de ajuste supervisado (SFT) y preservados mediante una segunda fase de aprendizaje por refuerzo con recompensas verificables (RLVR) usando una variante de GRPO denominada "Surgical Dr. GRPO". Segun la model card, esta combinacion produce una mejora absoluta de 8,33 puntos porcentuales (22,7 % relativa) sobre el modelo base en un conjunto de evaluacion no visto de 60 preguntas de nivel de posgrado en biologia y STEM, con una tasa de cierre de razonamiento (etiquetas think) del 85 % frente al 58,3 % del base.

Es relevante ahora porque demuestra que un adaptador LoRA de apenas 0,2 GB puede especializar un MoE de 35B en dominios cientificos concretos sin degradar el rendimiento general en STEM, y porque el autor afirma que el modelo completo puede ejecutarse en una unica GPU de consumo RTX 3080 (10 GB de VRAM) mediante su herramienta Strata Desktop, con contexto de 128K, vision y decodificacion especulativa MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe): 40 capas, 256 expertos enrutados por capa, mas tabla de n-gramas PLE; adaptador LoRA sobre el modelo base |
| Parametros totales | 35.000 millones (modelo base); adaptador LoRA de 0,2 GB en repositorio |
| Parametros activos | Aproximadamente 3.000 millones por token (MoE) |
| Longitud de contexto | 128K (segun la model card, via Strata Desktop) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en formato no especificado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa, con aproximadamente 3.000 millones de parametros activos sobre 35.000 millones totales, e incorpora una tabla de n-gramas PLE (probablemente "Parallel Layer Experts" o similar, segun la nomenclatura del autor). El adaptador LoRA se entrena en dos fases: una primera fase de SFT estructurada en nueve pilares de investigacion (bioinformatica de celula unica y bulk con Seurat, DESeq2, Scanpy, scverse; genomica comparativa y presion selectiva con HyPhy, PAML, pixy, Dsuite, OrthoFinder, CAFE5, TOGA, GENESPACE; taxonomia y filogenomica con IQ-TREE, GTDB-Tk, DADA2, ggtree; protocolos de laboratorio molecular; critica de revision por pares estilo "Reviewer #2"; generacion de hipotesis y experimentos de falsificacion minima viable; visualizacion cientifica de grado de publicacion; escritura academica y propuestas NSFC; razonamiento STEM verificado con SuperGPQA y LAB-Bench).

La segunda fase aplica RLVR con una variante de GRPO ("Surgical Dr. GRPO") disenada especificamente para eliminar la "tasa de alineacion STEM" (STEM alignment tax) observada tras la fase 1: el SFT mejoraba biologia pero degradaba STEM general en 15 puntos porcentuales con CoT real. La fase 2 recupera completamente ese rendimiento (40,0 % vs 40,0 % en stem_gpqa) manteniendo las ganancias en biologia. No se especifica el volumen de tokens de entrenamiento ni la composicion exacta del dataset mas alla de la descripcion cualitativa de los nueve pilares. Tampoco se detalla si hubo DPO adicional.

## Capacidades

- Generacion de texto y razonamiento cientifico con cadena de pensamiento (etiquetas think) verificable, con una tasa de cierre de razonamiento del 85 %.
- Bioinformatica de celula unica y bulk: generacion de codigo en R (Seurat v5, DESeq2, clusterProfiler) y Python (Scanpy, scverse, PyDESeq2).
- Genomica comparativa y analisis de presion selectiva: HyPhy (aBSREL, MEME, BUSTED-PH, RELAX, GARD), PAML (codeml, MCMCTree), pixy, Dsuite, OrthoFinder, CAFE5, TOGA, GENESPACE.
- Taxonomia, sistematica y filogenomica: IQ-TREE con gCF/sCF/AU, GTDB-Tk, DADA2, ggtree, nomenclatura ICN/ICZN/APG IV.
- Protocolos de laboratorio molecular y resolucion de problemas: HMW DNA, RNA-seq, scRNA/snRNA, CUT&Tag/Omni-ATAC/Hi-C, CRISPR-Cas9 con rescate, RT-qPCR segun MIQE, WB/Co-IP/EMSA/dual-luciferasa.
- Critica de revision por pares y "red-teaming" estilo Reviewer #2: deteccion de pseudorreplicacion, confundido por lotes y afirmaciones excesivas.
- Generacion de hipotesis interdominio y diseno de experimentos de falsificacion minima viable (MVFE).
- Visualizacion cientifica de grado de publicacion: tamanos Nature 89 mm / 183 mm, paletas NPG/Okabe-Ito, SuperPlots, vectores editables con pdf.fonttype=42.
- Escritura academica calibrada por niveles de evidencia, cartas de replica y propuestas NSFC.
- Razonamiento STEM de posgrado verificado (SuperGPQA, LAB-Bench, anclaje matematico).
- Capacidades de vision y decodificacion especulativa MTP segun la model card (heredadas del modelo base y del entorno Strata Desktop).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multipaso: no disponible de forma explicita, aunque la cadena de pensamiento y el RLVR sugieren capacidad de razonamiento estructurado.

## Casos de uso

- Analisis de datos de celula unica en produccion: el modelo genera pipelines completos en R y Python (Seurat, Scanpy, DESeq2, PyDESeq2) para analisis de scRNA-seq y bulk RNA-seq, incluyendo control de calidad, normalizacion, clustering y analisis diferencial, con contexto de 128K que permite procesar scripts y resultados extensos en una sola sesion.
- Genomica comparativa y deteccion de seleccion: el adaptador puede redactar y depurar analisis de presion selectiva con HyPhy y PAML (aBSREL, MEME, BUSTED-PH, RELAX, codeml) y detectar errores metodologicos comunes, lo que lo hace util para grupos de biologia evolutiva que necesitan validar pipelines antes de publicar.
- Filogenomica y taxonomia: generacion de comandos y scripts para IQ-TREE con soporte gCF/sCF y pruebas AU/SH, ademas de asistencia en la aplicacion de nomenclatura ICN/ICZN/APG IV para sistematica de plantas, animales, microbios y hongos.
- Revision por pares automatizada y control de calidad cientifico: el modelo actua como revisor critico capaz de detectar pseudorreplicacion (por ejemplo, n=3 biologico frente a 40.000 celulas), confundido por lotes y afirmaciones excesivas, generando listas de comprobacion estilo Reviewer #2 y codigo de correccion (pseudobulk con limma-voom, AggregateExpression).
- Diseno de experimentos y generacion de hipotesis: a partir de un fenomeno biologico, el modelo propone hipotesis interdominio y experimentos de falsificacion minima viable (MVFE), util para grupos que preparan propuestas de financiacion o planes experimentales.
- Visualizacion cientifica de grado de publicacion: generacion de codigo de figuras con tamanos Nature, paletas accesibles NPG/Okabe-Ito, SuperPlots y vectores editables (pdf.fonttype=42), reduciendo el tiempo de preparacion de figuras para manuscritos.
- Escritura academica y cartas de replica: redaccion calibrada por niveles de evidencia, respuestas a revisores y propuestas NSFC, con soporte bilingue ingles-chino, adecuado para investigadores que publican en revistas internacionales o solicitan financiacion en China.
- Despliegue en hardware de consumo: segun el autor, el modelo puede ejecutarse en una RTX 3080 (10 GB de VRAM) mediante Strata Desktop con contexto de 128K y vision, lo que permite a investigadores individuales usar el adaptador sin infraestructura de centro de datos.

## Benchmarks y rendimiento

| Bucket (holdout no visto, CoT real con etiquetas think) | Base Qwen4-35B-A3B | SFT fase 1 (9 pilares) | Dr. GRPO fase 2 (esta release) | Delta fase 2 vs base |
|---|---:|---:|---:|---:|
| bio_evo_tax (evolucion / filogenomica / taxonomia) | 35,0 % (7/20) | 50,0 % (10/20) | 45,0 % (9/20) | +10,0 % |
| bio_research (LAB-Bench, laboratorio y research) | 35,0 % (7/20) | 40,0 % (8/20) | 50,0 % (10/20) | +15,0 % |
| stem_gpqa (SuperGPQA, fisica/quimica/matematicas duras) | 40,0 % (8/20) | 25,0 % (5/20) | 40,0 % (8/20) | 0,0 % (+15,0 % recuperado vs SFT) |
| Precision global (60 no vistas) | 36,67 % (22/60) | 38,33 % (23/60) | 45,00 % (27/60) | +8,33 % (+22,7 % rel.) |
| Tasa de cierre de etiquetas think | 58,3 % | 85,0 % | 85,0 % | +26,7 % |

| Bucket (339 no vistas, CoT forzado a vacio) | Base | SFT fase 1 | Delta |
|---|---:|---:|---:|
| bio_research (219) | 52,05 % (114/219) | 51,60 % (113/219) | -0,45 % |
| bio_evo_tax (60) | 35,00 % (21/60) | 31,67 % (19/60) | -3,33 % |
| stem_gpqa (60) | 36,67 % (22/60) | 30,00 % (18/60) | -6,67 % |
| Global (339) | 46,31 % (157/339) | 44,25 % (150/339) | -2,06 % |

Condiciones de evaluacion: 60 items estrictamente no vistos (20 por bucket, seed=20261208, 0 solapamiento de 13-gramas con datos de entrenamiento), decodificacion greedy (do_sample=False), batch_size=6, max_prompt_tokens=1536, max_new_tokens=1024, reasoning_effort="low". Los resultados de la tabla de 339 items corresponden a la fase 1 SFT con pensamiento forzado vacio, no a la release final. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor afirma que el modelo completo (base mas adaptador) puede ejecutarse en una RTX 3080 de 10 GB de VRAM mediante Strata Desktop, lo que implica cuantizacion agresiva y posible descarga de capas a CPU; no se especifica la cuantizacion exacta ni la VRAM para precision completa.
- GPU recomendadas: RTX 3080 (10 GB) segun el autor; para precision completa o mayor throughput se requeririan GPUs de centro de datos (A100, H100) aunque no se proporcionan estimaciones concretas.
- Cabe en GPU de consumo: si, en RTX 3080 (10 GB) segun la model card, con contexto de 128K, vision y decodificacion especulativa MTP via Strata Desktop.
- Opciones de despliegue: PEFT (libreria declarada), Strata Desktop (mencionado por el autor); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BioSci-LoRA (este) | 35B totales / ~3B activos (LoRA) | 128K | Apache 2.0 | Bioinformatica, genomica, biologia evolutiva, STEM | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | no disponible | Proposito general | Hugging Face |
| Alternativas especializadas en biologia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria (adaptadores LoRA cientificos sobre MoE de ~35B) en la informacion proporcionada. La comparativa principal disponible es contra el modelo base, cuyos resultados se detallan en la seccion de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al entrenarse solo en ingles y chino, el rendimiento en otros idiomas, incluido el castellano, no esta garantizado.
- Riesgo de alucinacion: como todo LLM, puede generar referencias bibliograficas, resultados de laboratorio o comandos de bioinformatica incorrectos; la model card no incluye evaluaciones de factualidad fuera de los benchmarks citados.
- Limitaciones de contexto o idioma: solo ingles y chino; el contexto de 128K se atribuye al entorno Strata Desktop y no se confirma de forma nativa en el adaptador.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado; el adaptador no puede usarse sin cumplir la licencia del base.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, creado y actualizado el mismo dia (2026-12-08), sin validacion independiente de la comunidad; los benchmarks son internos del autor, con 60 items y sin publicacion de resultados estandar (MMLU, HumanEval, GSM8K); la afirmacion de ejecucion en RTX 3080 con 128K de contexto requiere verificacion practica; no se detalla la composicion del dataset de entrenamiento ni el volumen de tokens, lo que dificulta evaluar la generalizacion.
- El modelo esta especializado en biologia y STEM; su uso en dominios fuera de ese ambito puede degradar el rendimiento respecto al base.

## Enlaces

- Hugging Face: https://huggingface.co/YoungweGao/Qwen4-35B-A3B-BioSci-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Figura de benchmarks citada en la model card: assets/fig1_benchmark_comparison.png (ruta relativa dentro del repositorio)
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
