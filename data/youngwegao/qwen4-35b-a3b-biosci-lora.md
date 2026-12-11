# YoungweGao/Qwen4-35B-A3B-BioSci-LoRA

## Resumen

Qwen4-35B-A3B-BioSci-LoRA es un adaptador LoRA de post-entrenamiento en dos fases sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos. Lo desarrolla el usuario YoungweGao y esta orientado a tareas de investigacion biomedica, bioinformatica, genomica comparativa, filogenomica, biologia evolutiva, escritura academica y razonamiento STEM de nivel graduado. El adaptador se publica bajo licencia Apache 2.0 y solo contiene los pesos LoRA (0,2 GB), por lo que requiere el modelo base para su uso.

La relevancia del modelo reside en su enfoque de post-entrenamiento en dos etapas: una primera fase de SFT estructurada en nueve pilares de investigacion y una segunda fase de RLVR mediante una variante denominada "Surgical Dr. GRPO". El autor reporta una mejora absoluta de 8,33 puntos porcentuales (22,7 % relativa) sobre el modelo base en un conjunto de validacion oculto de 60 preguntas de nivel graduado, ademas de una tasa de cierre de razonamiento (etiquetas think) del 85,0 % frente al 58,3 % del base.

El modelo esta pensado para desplegarse en una unica GPU de consumo, en concreto una RTX 3080 de 10 GB de VRAM, segun indica el autor, mediante la aplicacion Strata Desktop con contexto de 128K, vision y decodificacion especulativa MTP. Esta orientado a un publico de investigacion y solo declara soporte para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen4_moe), 40 capas x 256 expertos enrutados + tabla PLE de n-gramas |
| Parametros totales | 35B (modelo base); el adaptador LoRA ocupa 0,2 GB |
| Parametros activos | ~3B (MoE) |
| Longitud de contexto | 128K (segun el autor, via Strata Desktop) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas, 256 expertos enrutados por capa y una tabla PLE (probabilistic lookup embedding) de n-gramas, con 35B parametros totales y unos 3B activos por token. Sobre esta base, el autor entrena un adaptador LoRA en dos etapas. La primera es una fase de SFT estructurada en nueve "pilares" de investigacion: bioinformatica de celula unica y bulk (Seurat v5, DESeq2, clusterProfiler, Scanpy, scverse, PyDESeq2), genomica comparativa y presion selectiva (HyPhy con aBSREL, MEME, BUSTED-PH, RELAX, GARD; PAML codeml y MCMCTree; pixy, Dsuite, OrthoFinder, CAFE5, TOGA, GENESPACE), taxonomia y filogenomica (IQ-TREE con gCF/sCF/AU, GTDB-Tk, DADA2, ggtree, codigos ICN/ICZN/APG IV), protocolos de laboratorio molecular, critica tipo "Reviewer #2" anti-sicofancia, generacion de hipotesis con experimentos de falsacion minima, visualizacion cientifica de calidad editorial, escritura academica calibrada por niveles de evidencia y razonamiento STEM verifiable.

La segunda etapa aplica RLVR con una variante de GRPO que el autor denomina "Surgical Dr. GRPO", disenada especificamente para recuperar la perdida de rendimiento en STEM general (una "taxa de alineamiento" de -15,0 % en SuperGPQA) que introdujo la fase de SFT. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni los hiperparametros del RLVR.

## Capacidades

- Razonamiento biologico y biomedico de nivel graduado con cadenas de razonamiento explicitas (etiquetas think) y cierre verificable de las mismas.
- Bioinformatica aplicada: generacion de codigo R y Python para analisis de celula unica y bulk (Seurat, DESeq2, Scanpy, PyDESeq2).
- Genomica comparativa y analisis de seleccion: uso de HyPhy, PAML, pixy, Dsuite, OrthoFinder, CAFE5, TOGA y GENESPACE.
- Filogenomica y taxonomia: IQ-TREE, GTDB-Tk, DADA2, ggtree y nomenclatura ICN/ICZN/APG IV.
- Protocolos de laboratorio molecular y resolucion de problemas (HMW DNA, RNA-seq, CUT&Tag, Hi-C, CRISPR-Cas9, RT-qPCR MIQE, WB, Co-IP, EMSA).
- Critica de articulos cientificos con estilo "Reviewer #2": deteccion de pseudorreplicacion, confusión por lotes y sobreafirmaciones.
- Generacion de hipotesis interdominio y diseno de experimentos de falsacion minima.
- Visualizacion cientifica de calidad editorial (tamanos Nature 89 mm/183 mm, paletas NPG/Okabe-Ito, SuperPlots, vectores editables).
- Escritura academica calibrada por niveles de evidencia y redaccion de cartas de replica y propuestas NSFC.
- Razonamiento STEM general (fisica, quimica, matematicas) con anclaje verifiable.
- Capacidades multimodales (vision) heredadas del modelo base, segun el autor, mediante el entorno de despliegue.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente en la informacion disponible.

## Casos de uso

- Analisis de datos de celula unica en produccion: el adaptador puede generar scripts de Seurat v5 o Scanpy para pipelines de scRNA-seq, incluyendo pseudobulk y modelos de expresion diferencial, gracias a su entrenamiento especifico en estas herramientas.
- Revision critica de manuscritos: un equipo editorial o un investigador puede usar el modelo como revisor adversarial que detecta pseudorreplicacion, confusión por lotes y afirmaciones excesivas antes del envio a revista.
- Genomica comparativa y deteccion de seleccion: generacion de flujos de trabajo con HyPhy y PAML para calcular dN/dS, modelos de sitio y rama-sitio, y pruebas de saturacion, adecuado por su conocimiento de estas suites.
- Filogenomica y taxonomia: construccion de arboles con IQ-TREE usando gCF/sCF y pruebas AU/SH, e interpretacion de resultados de GTDB-Tk y DADA2 para estudios de diversidad microbiana.
- Diseno de experimentos de laboratorio: redaccion y depuracion de protocolos de HMW DNA, CUT&Tag, Hi-C o CRISPR-Cas9, con sugerencias de solucion de problemas, gracias al entrenamiento en protocolos wet-lab.
- Visualizacion cientifica para publicacion: generacion de figuras con tamanos y paletas conformes a las guias de Nature, con vectores editables y fuentes incrustadas, util para autores que preparan envios.
- Escritura de propuestas y cartas de replica: redaccion de grants NSFC orientados a hipotesis y respuestas a revisores con calibracion de evidencia, adecuado por su entrenamiento en escritura academica.
- Asistencia STEM de nivel graduado: resolucion de problemas de fisica, quimica y matematicas con razonamiento explicito, util en entornos educativos o de investigacion.

## Benchmarks y rendimiento

El autor reporta resultados en un conjunto de validacion oculto de 60 preguntas (20 por bloque), con decodificacion greedy, sin solapamiento de 13-gramas con los datos de entrenamiento y evaluacion con etiquetas think reales.

| Bloque (holdout oculto, CoT real) | Base (Qwen4-35B-A3B) | SFT etapa 1 | Dr. GRPO etapa 2 (esta version) | Delta etapa 2 vs base |
|---|---:|---:|---:|---:|
| bio_evo_tax (evolucion/filogenomica/taxonomia) | 35,0 % (7/20) | 50,0 % (10/20) | 45,0 % (9/20) | +10,0 % |
| bio_research (LAB-Bench wet-lab) | 35,0 % (7/20) | 40,0 % (8/20) | 50,0 % (10/20) | +15,0 % |
| stem_gpqa (SuperGPQA fisica/quimica/mates) | 40,0 % (8/20) | 25,0 % (5/20) | 40,0 % (8/20) | 0,0 % (+15,0 % recuperado vs SFT) |
| Exactitud global (60 ocultas) | 36,67 % (22/60) | 38,33 % (23/60) | 45,00 % (27/60) | +8,33 % (+22,7 % rel.) |
| Tasa de cierre de etiquetas think | 58,3 % | 85,0 % | 85,0 % | +26,7 % |

Ademas, el autor reporta un benchmark diagnostico con CoT forzado a cero (339 items ocultos) en el que el SFT de etapa 1 mostraba una perdida global de -2,06 % frente al base, con -6,67 % en stem_gpqa y -3,33 % en bio_evo_tax. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica que el adaptador completo se puede desplegar en una RTX 3080 de 10 GB mediante Strata Desktop, lo que implica cuantizacion agresiva del modelo base de 35B (no se especifica el esquema exacto).
- GPU recomendadas: RTX 3080 (10 GB) como minimo segun el autor; para precision completa o cuantizaciones menores se necesitarian GPUs de mayor memoria (A100, H100), aunque no se detallan requisitos por cuantizacion.
- Cabe en GPU de consumo: si, en RTX 3080 de 10 GB segun el autor, con contexto de 128K y vision mediante Strata Desktop.
- Opciones de despliegue: Strata Desktop (mencionado por el autor); vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-BioSci-LoRA (este) | 35B totales / ~3B activos (LoRA) | 128K | Apache 2.0 | Especializado en bio/STEM via LoRA y RLVR |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible en la informacion | Apache 2.0 | Modelo generalista sin post-entrenamiento especifico |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se proporcionan datos de otros adaptadores o modelos comparables en la informacion |

## Limitaciones y advertencias

- Solo se declaran idiomas ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- El adaptador requiere el modelo base Qwen/Qwen4-35B-A3B, que debe descargarse por separado; el repositorio solo contiene los pesos LoRA.
- Los benchmarks reportados se basan en 60 items ocultos, una muestra pequena que limita la significacion estadistica de las diferencias observadas.
- El autor reconoce una "taxa de alineamiento" en STEM general introducida por el SFT de etapa 1, recuperada solo parcialmente en la etapa 2 (paridad, no mejora, en stem_gpqa).
- Riesgo de alucinacion en citas bibliograficas, resultados numericos y referencias a herramientas, no cuantificado en la informacion disponible.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus dependencias deben verificarse por separado.
- El despliegue en 10 GB de VRAM implica cuantizacion del modelo base cuyas caracteristicas exactas no se detallan, lo que puede afectar a la calidad.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su integracion en pipelines automatizados complejos.
- El modelo esta creado y actualizado en diciembre de 2026, con solo 93 descargas y 0 likes, por lo que su validacion por la comunidad es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/YoungweGao/Qwen4-35B-A3B-BioSci-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Figura de benchmarks: assets/fig1_benchmark_comparison.png (referenciada en la model card)
- Papers, blogs, repositorios o demos adicionales: no disponible en la informacion proporcionada.
