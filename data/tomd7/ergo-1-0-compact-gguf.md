# Tomd7/Ergo-1.0-Compact-GGUF

## Resumen

Ergo-1.0-Compact es una versión podada y cuantizada de forma no uniforme del modelo Amazon-FMR/Ergo, un transformer de tipo Mixture of Experts (MoE) de gran escala con 731.260.545.336 parámetros totales y 64 capas, del cual 63 son capas MoE con 256 expertos enrutados por capa. La release la publica el usuario Tomd7 en Hugging Face como un conjunto de 10 shards en formato GGUF nativo de llama.cpp, con un tamaño total de 207,49 GB (193,24 GiB), lo que supone una compresión de 10,68 veces respecto al original en BF16 de 2,2 TB.

El problema que resuelve es la imposibilidad práctica de desplegar un modelo de 2,2 TB en hardware de un solo nodo: mediante poda secuencial REAP con ponderación por rareza de tokens y asignación de entropía de enrutamiento SPARE, más una receta de cuantización mixta (Q8_0 en pesos densos y de atención, Q4_K en expertos compartidos, IQ2_XXS y Q2_K en expertos enrutados), se reduce el peso a un tamaño que cabe en configuraciones de 96 GB de VRAM más 176 GB de RAM, o en sistemas con 256 GB de memoria unificada.

Es relevante ahora porque demuestra que es posible retener aproximadamente el 90,2 % de las capacidades del modelo original en benchmarks públicos estándar con una compresión superior a 10 veces, y porque publica tanto el código reproducible de compresión como una evaluación emparejada 1:1 de 416 tareas contra el BF16 original, algo poco habitual en releases de cuantización agresiva. La licencia es la Amazon Ergo Open-Weights License, que impone restricciones de uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), 64 capas, 63 capas MoE con 256 expertos enrutados por capa |
| Parámetros totales | 731.260.545.336 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta: Q8_0 (embeddings, lm_head, atención, capa 0 densa), Q4_K (expertos compartidos), IQ2_XXS (expertos enrutados up en las 63 capas MoE y down en L5-L60), Q2_K (down en L1-L4 y L61-L63); routers en BF16/F32 sin cuantizar |
| Idiomas soportados | no disponible (la model card incluye pruebas en italiano, lo que sugiere soporte multilingüe parcial) |
| Licencia | amazon-ergo-open-weights-license |
| Formato de pesos | GGUF (10 shards, llama.cpp nativo, 1.149 tensores) |

## Arquitectura y entrenamiento

El modelo base Amazon-FMR/Ergo es un transformer MoE de 64 capas, de las cuales 63 son capas MoE con 256 expertos enrutados cada una, más expertos compartidos y capas densas. La release Compact no reentrena el modelo: aplica una poda no uniforme de expertos enrutados (10.552 expertos retenidos, media de 167,5 de 256 por capa MoE) mediante poda secuencial REAP con ponderación por rareza de tokens y asignación de entropía de enrutamiento SPARE. Las capas de borde (L1-L4 y L61-L63) conservan mayor precisión en los pesos down (Q2_K) que las capas intermedias (IQ2_XXS).

La receta de cuantización es mixta y selectiva: los pesos densos y de atención se mantienen en Q8_0, los expertos compartidos en Q4_K, y los routers, normas y escalas residuales quedan sin cuantizar en BF16 o F32 para preservar la estabilidad del enrutamiento. El tokenizador es el SentencePiece oficial de Amazon-FMR/Ergo-bf16 y los pesos incluyen compuertas residuales pre-fusionadas. El código de poda, calibración, ensamblado por streaming en GPU y conversión a GGUF está publicado en el repositorio ergo-compact-lab. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, con modo de razonamiento explícito mediante etiquetas think.
- Generación de código en Python y C, con soporte de ejecución verificada en benchmarks (HumanEval pass@1).
- Razonamiento matemático y resolución de problemas numéricos (GSM8K con coincidencia numérica exacta).
- Conocimiento general y académico en 14 materias evaluadas vía MMLU-Pro.
- Salida de JSON estricto, útil para integración con APIs y pipelines estructurados.
- Capacidad de recuperación de información en contexto largo (pruebas NIAH a 1.650 y 3.212 tokens).
- Cierre correcto del bloque de razonamiento (think closure) en el 100 % de las pruebas internas.
- Soporte multilingüe parcial: la suite interna incluye pruebas en italiano, con rendimiento limitado (1/5 en esta release frente a 2/5 del BF16).
- No se dispone de información sobre tool calling, function calling, agentes, visión o audio en la documentación proporcionada.

## Casos de uso

- Despliegue en un solo nodo de gama alta: el modelo cabe en 96 GB de VRAM más 176 GB de RAM (por ejemplo, una RTX PRO 6000 Blackwell de 96 GB), lo que permite servir un MoE de 731.000 millones de parámetros sin clúster multi-nodo.
- Sistemas con memoria unificada de 256 GB: adecuado para estaciones de trabajo Apple Silicon de gama alta o servidores con memoria unificada, donde el GGUF de 207 GB se carga íntegramente.
- Generación de código asistida en producción: con una retención del 90,5 % en HumanEval respecto al BF16, puede integrarse en pipelines de revisión y autocompletado donde no se requiera la precisión máxima del modelo completo.
- Razonamiento matemático y tutoría automatizada: la release obtiene 15/15 en la suite interna de matemáticas, superando al BF16 en esa categoría, lo que la hace apta para resolución de problemas paso a paso con modo de razonamiento.
- Extracción de datos estructurados: la puntuación perfecta en JSON estricto (10/10) permite usarlo para generar respuestas parseables en integraciones de API y ETL.
- Procesamiento de documentos largos: las pruebas NIAH a 1.650 y 3.212 tokens confirman recuperación de información en contexto, útil para resumen y QA sobre documentos.
- Experimentación e investigación en compresión de modelos: el código reproducible en ergo-compact-lab permite replicar la receta y estudiar el impacto de la poda REAP y la cuantización mixta en MoE de gran escala.
- Evaluación comparativa de cuantizaciones: sirve como referencia para comparar estrategias de cuantización agresiva contra baselines BF16 en tareas emparejadas.

## Benchmarks y rendimiento

Evaluación emparejada 1:1 de 364 tareas de benchmarks públicos estándar contra Amazon-FMR/Ergo BF16 (2,2 TB), a temperature=0.0:

| Benchmark | Tareas (N) | Ergo 1.0 BF16 | Ergo-1.0-Compact | Delta (pp) | Retención |
|---|---:|---:|---:|---:|---:|
| HumanEval (pass@1) | 164 | 95,7 % | 86,6 % | -9,1 | 90,5 % |
| GSM8K (coincidencia exacta) | 100 | 95,0 % | 87,0 % | -8,0 | 91,6 % |
| MMLU-Pro (14 materias) | 100 | 76,0 % | 67,0 % | -9,0 | 88,2 % |
| Total estándar | 364 | 90,1 % | 81,3 % | -8,8 | 90,2 % |

Suite interna de QA de nivel 2 (52 tareas, think mode por defecto, max-tokens 2048):

| Categoría | BF16 | Compact H-v2 |
|---|---:|---:|
| Matemáticas | 14/15 (93,3 %) | 15/15 (100,0 %) |
| Código (Python + C) | 19/20 (95,0 %) | 18/20 (90,0 %) |
| Cierre de think | 15/15 (100,0 %) | 15/15 (100,0 %) |
| JSON estricto | 10/10 (100,0 %) | 10/10 (100,0 %) |
| NIAH (1.650 y 3.212 tokens) | 2/2 (100,0 %) | 2/2 (100,0 %) |
| Italiano | 2/5 (40,0 %) | 1/5 (20,0 %) |
| Total automatizado | 47/52 (90,4 %) | 46/52 (88,5 %) |

El análisis de errores del autor indica que de las 17 pérdidas en HumanEval, 5 se debieron al límite de 3.072 tokens de generación antes de emitir el bloque de código final, 3 fueron erratas de puntuación de un solo carácter por IQ2_XXS, y las 9 restantes reflejan degradación real del razonamiento por la compresión de 10,68 veces.

## Requisitos de hardware

- VRAM estimada para inferencia: 96 GB de VRAM más al menos 176 GB de RAM en configuración de nodo único; el autor indica que el objetivo es 96 GB de VRAM + 176 GB de RAM o sistemas con 256 GB de memoria unificada.
- GPU recomendadas: 1× RTX PRO 6000 Blackwell de 96 GB como referencia explícita del autor. No se especifican otras GPU en la información disponible.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB, RTX 3090 de 24 GB) por el tamaño de 207,49 GB; requeriría offloading masivo a RAM o swap.
- Opciones de despliegue: llama.cpp nativo (formato GGUF de 10 shards); no se confirman otros motores como vLLM, TGI u Ollama en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Ergo-1.0-Compact (esta release) | 731,3 B | 207,49 GB | GGUF (10 shards) | Amazon Ergo Open-Weights | 90,2 % retención vs BF16 en benchmarks públicos |
| Amazon-FMR/Ergo (BF16) | 731,3 B | 2.215,67 GB | BF16 | Amazon Ergo Open-Weights | Modelo base de referencia, mayor precisión |
| antirez/ergo-gguf | no disponible | 368,14 GB | GGUF | no disponible | Cuantización GGUF alternativa, 1,77× mayor que esta release |
| Candidate G (variante previa) | no disponible | 207,52 GB | GGUF | no disponible | Variante anterior del mismo autor, 44/52 en suite interna frente a 46/52 de H-v2 |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La compresión de 10,68 veces provoca una caída media de 8,8 puntos porcentuales en benchmarks públicos estándar (81,3 % frente a 90,1 % del BF16); no es un reemplazo equivalente al modelo completo.
- Degradación documentada en HumanEval: 9 de las 17 pérdidas se atribuyen a degradación real del razonamiento y casos límite por la cuantización IQ2_XXS.
- Erratas de puntuación de un solo carácter en código generado por la cuantización IQ2_XXS, que pueden romper la ejecución en casos aislados.
- El límite de generación de 3.072 tokens puede truncar el razonamiento antes de emitir la respuesta final en tareas complejas.
- Rendimiento multilingüe limitado: 1/5 en pruebas de italiano frente a 2/5 del BF16, lo que sugiere degradación en idiomas distintos del inglés.
- Licencia Amazon Ergo Open-Weights License con Acceptable Use Policy: es necesario revisar las restricciones de uso comercial y redistribución antes de desplegar en producción.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la documentación proporcionada.
- No se dispone de información sobre sesgos conocidos, longitud de contexto máxima ni parámetros activos del MoE.
- El tamaño de 207,49 GB limita el despliegue a hardware de gama alta; no es viable en GPU de consumo sin offloading extremo.

## Enlaces

- [Hugging Face: Tomd7/Ergo-1.0-Compact-GGUF](https://huggingface.co/Tomd7/Ergo-1.0-Compact-GGUF)
- [Modelo base: Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo)
- [Repositorio de código de compresión: ergo-compact-lab](https://github.com/tedin7/ergo-compact-lab)
