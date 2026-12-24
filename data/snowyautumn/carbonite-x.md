# snowyautumn/carbonite-x

## Resumen

Carbonite-X es un modelo de lenguaje multimodal de 1.729.504.000 parámetros (aproximadamente 1,7 B) desarrollado por snowyautumn que combina un backbone de texto LiquidAI LFM3-1.7B-Base con una torre de ADN denominada Carbon-500M (HuggingFaceBio/Carbon-500M) fusionada durante el forward pass. El modelo procesa de forma conjunta texto y secuencias de ADN, resolviendo tareas de genómica como la clasificación de efectos de variantes, la anotación funcional o la continuación de genomas. El tokenizador extiende el vocabulario BPE base con 343 tokens de ADN (256 4-mers, colas y marcadores `<dna>`/`</dna>`), de modo que la tokenización de texto plano permanece inalterada.

La relevancia del modelo radica en su mecanismo de fusión: las características de la torre de ADN se calculan dentro del propio forward pass a partir de los tramos marcados con `<dna>`, se agrupan (pooled final-layer states), se proyectan mediante una compuerta y se inyectan como soft tokens al final del tramo y al final del prompt. Esto permite usar el modelo con las mismas entradas de chat y ADN que cualquier otro modelo de chat genómico. Los pesos se distribuyen en formato safetensors con un tamaño de repositorio de 4,5 GB y la arquitectura emplea custom code (código LFM3 incluido en el repositorio).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone LFM3 (LiquidAI LFM3-1.7B-Base) con torre de ADN Carbon-500M fusionada mediante soft tokens; código personalizado LFM3 |
| Parámetros totales | 1.729.504.000 (metadatos del Hub); añade la torre Carbon-500M (no se indica el total combinado) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Compuesta: LFM Open License v1.0 (backbone) + Apache 2.0 (torre de ADN); las aportaciones propias del autor, bajo Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 4,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI LFM3-1.7B-Base y le añade una torre de ADN Carbon-500M. El tokenizador incorpora 343 tokens de ADN (256 4-mers, colas y marcadores `<dna>`/`</dna>`) sobre el vocabulario BPE base, con inicialización composicional de embeddings. Durante el forward pass, las características de la torre se calculan a partir de los tramos marcados con `<dna>` en la entrada: se agregan los estados finales de capa, se aplica una proyección con compuerta y se inyectan como soft tokens al final del tramo y al final del prompt. La torre Carbon-500M permanece congelada y se entrena de extremo a extremo la proyección de fusión junto con la adaptación del backbone mediante LoRA de rango 64.

El proceso de entrenamiento se resume en: extensión del tokenizador con inicialización composicional de embeddings, continuación de preentrenamiento y SFT sobre texto y ADN (efecto de variantes, clasificación estilo GenomeQA, continuación de genoma, operaciones de copia exacta y replay general), todo con la fusión de soft tokens entrenada de extremo a extremo. El conjunto de datos de ajuste fino se descontaminó frente a los conjuntos de evaluación de benchmarks. No se detalla el número total de tokens empleados ni la composición exacta del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general, con respuestas conversacionales multi-turno.
- Procesamiento y razonamiento sobre secuencias de ADN en el mismo prompt que el texto, mediante los marcadores `<dna>` y `</dna>`.
- Clasificación de efectos de variantes genómicas (SNV y no-SNV), con explicación del razonamiento.
- Anotación funcional genómica estilo GenomeQA (enhancers, sitios de splicing, histonas, TFBS, motivos, eucariotas).
- Continuación de secuencias de genoma (predicción de bases siguientes a un prefijo de ADN).
- Operaciones de copia exacta y demás tareas de manipulación de texto y ADN incluidas en el SFT.
- Razonamiento aritmético básico y tareas de instrucción generales heredadas del backbone.
- No se documentan capacidades de tool calling, function calling, uso de agentes, visión ni audio en la información disponible.

## Casos de uso

- Clasificación de variantes genómicas en investigación biomédica: el modelo recibe una secuencia de referencia y una secuencia variante marcadas con `<dna>` y devuelve si la variante es probablemente benigna o patogénica, con razonamiento. Es adecuado porque está entrenado específicamente en este formato y obtiene un balanced accuracy de 59,73 en BioReason Coding y 44,74 en BioReason Non-SNV.
- Anotación de elementos reguladores: a partir de GenomeQA, el modelo puede etiquetar regiones como enhancers, sitios de splicing, sitios de unión de factores de transcripción (TFBS), motivos o secuencias de histonas, útil para priorizar candidatos en pipelines de anotación genómica.
- Continuación y validación de secuencias de genoma: dado un prefijo de 1000 pb, el modelo predice la base siguiente con un 31,44 % de acierto por base en el protocolo local emparejado, lo que permite explorar protocolos de generación y benchmarking de modelos genómicos.
- Asistente conversacional de genómica: el modelo acepta diálogo multi-turno con texto y tramos de ADN, por lo que sirve para explicar resultados experimentales o ayudar a interpretar secuencias a investigadores no especialistas en modelos, siempre que no se exijan instrucciones muy complejas.
- Experimentación y reproducción de benchmarks: el repositorio incluye resultados oficiales reproducibles (GenomeQA, BioReason, NextBase, IFEval) y un wrapper de servicio, lo que permite usarlo como línea base en estudios comparativos de modelos ADN+texto.
- Pruebas de fusión multimodal texto-ADN: por su arquitectura con soft tokens inyectados desde una torre congelada y LoRA r64 en el backbone, es un ejemplo práctico de cómo integrar un codificador de dominio congelado en un LLM pequeño, útil para ingeniería de modelos.
- Análisis de variantes no-SNV en investigación: aunque el formato de dos secuencias de la model card es su eje más débil, con prompts de secuencia única (estilo finedna) el comportamiento mejora, lo que permite casos de estudio de variantes estructurales con el formato adecuado.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre los conjuntos públicos completos en formato oficial (ejecución única, decodificación muestreada en tareas generativas):

| Benchmark | Carbonite-X | Carbon-X (publicado) |
|---|---|---|
| GenomeQA macro (2.600 items) | 34,77 | 63,6 |
| BioReason Coding (n=1.233, prompt de la model card) | 59,73 bal-acc (sens 0,493 / spec 0,702) | 74,9 |
| BioReason Non-SNV (n=873, prompt de la model card) | 44,74 bal-acc (sens 0,392 / spec 0,503) | 85,1 |
| NextBase approx-600 (prefijo 4096 pb, muestreo) | 28,09 % por base | — |
| NextBase protocolo local emparejado (200 secuencias, 1000 pb, greedy) | 31,44 % por base | 31,37 % (medido) |
| IFEval loose prompt-level (541) | 39,19 % (instruction-acc 54,56 %) | 79,3 (publicado) |
| IFEval strict prompt-level | 34,57 % (instruction-acc 50,48 %) | — |

Media aritmética de GenomeQA, BioReason Coding, BioReason Non-SNV y NextBase approx-600 para Carbonite-X: 41,83. Carbon-X publica 65,75 de media en sus cuatro métricas publicadas, pero su componente NextBase usa elementos oficiales restringidos con otro protocolo; en el protocolo local emparejado las puntuaciones están prácticamente empatadas (31,44 % frente a 31,37 %).

GenomeQA por subtarea (v2): enhancer 39,4; splice 23,4; histone 28,2; TFBS 26,4; motif 44,0; eukaryote 47,2. FrontierVEP no se evaluó por estar restringido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 1,73 B de parámetros del backbone más la torre Carbon-500M, en FP16/BF16 se puede estimar un rango de unos 4-5 GB de pesos, sin confirmación oficial.
- GPU recomendadas: no disponible; no se indican A100, H100 ni RTX 4090 concretamente.
- Cabe en GPU de consumo: no se confirma en la información disponible; por el tamaño (repositorio de 4,5 GB), es plausible en GPUs de gran consumo como RTX 4090, pero es una inferencia no confirmada.
- Opciones de despliegue: wrapper incluido en el repositorio (`serving.CarboniteX`) para el modelo completo con fusión de torre; carga solo del backbone con `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)` en `transformers`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GenomeQA | BioReason Coding | BioReason Non-SNV | NextBase (protocolo local) | Licencia |
|---|---|---|---|---|---|---|---|
| Carbonite-X | 1,73 B + torre Carbon-500M | no disponible | 34,77 | 59,73 bal-acc | 44,74 bal-acc | 31,44 % | LFM v1.0 + Apache 2.0 |
| Carbon-X | no disponible | no disponible | 63,6 | 74,9 | 85,1 | 31,37 % | no disponible |

No se ofrecen más modelos comparables en la información disponible.

## Limitaciones y advertencias

- El efecto de variantes no-SNV con el formato de dos secuencias de la model card es el eje más débil (44,74 de balanced accuracy); los prompts de secuencia única (estilo finedna) funcionan mejor.
- El seguimiento de instrucciones (IFEval: 39,19 % loose, 34,57 % strict) es limitado, atribuible a la escala de 1,7 B y a la mezcla de entrenamiento muy cargada de ADN.
- La continuación de prefijos largos (NextBase con 4096 pb, 28,09 %) es peor que con prefijos de 1000 pb (31,44 %).
- Licencia con umbral comercial: el backbone LFM Open License v1.0 no concede uso comercial a entidades con ingresos anuales de 10 millones de dólares o más (salvo organizaciones sin ánimo de lucro cualificadas y para fines no comerciales o de investigación); este umbral se aplica al modelo combinado.
- La torre de ADN Carbon-500M es Apache 2.0, pero el modelo combinado queda sujeto a la licencia más restrictiva del backbone.
- El modelo requiere `trust_remote_code=True` para la carga con transformers, dado que incluye código LFM3 personalizado; el uso del modelo completo con fusión exige el wrapper `serving.CarboniteX`.
- No se han documentado sesgos conocidos, idiomas soportados ni riesgos específicos de alucinación en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de crear la ficha, lo que indica ausencia de validación por la comunidad.
- La evaluación se realizó en una única ejecución con decodificación muestreada en tareas generativas, sin intervalos de confianza reportados.

## Enlaces

- Hugging Face: https://huggingface.co/snowyautumn/carbonite-x
- Repositorio de la torre de ADN: https://huggingface.co/HuggingFaceBio/Carbon-500M
- Backbone: LiquidAI LFM3-1.7B-Base (no se proporciona URL directa en la información disponible)
- Licencia LFM v1.0: `LICENSE-LFM-v1.0.txt` incluido en el repositorio del modelo
- Licencia Apache 2.0: `LICENSE-APACHE-2.0.txt` incluido en el repositorio del modelo
