# snowyautumn/carbonite-x

## Resumen

Carbonite-X es un modelo de lenguaje multimodal DNA+texto de aproximadamente 2,25 mil millones de parametros totales que combina un backbone LiquidAI LFM3-1.7B-Base con una torre de ADN Carbon-500M (HuggingFaceBio/Carbon-500M) fusionada en un unico archivo de pesos. Lo desarrolla el usuario de Hugging Face snowyautumn y se publico el 24 de diciembre de 2026 bajo los tags de genomics, biology, dna y multimodal, con pipeline de text-generation y feature-extraction.

El modelo resuelve la integracion nativa de secuencias de ADN en un LLM conversacional: el tokenizador BPE base se amplia con 343 tokens de ADN (256 4-mers, tails y marcadores `<dna>`/`</dna>`) y las caracteristicas de la torre Carbon-500M se calculan dentro del propio forward pass, proyectadas mediante un gating y inyectadas como soft tokens al final de cada span de ADN y al final del prompt. Esto permite alimentar entradas de chat que contengan secuencias genomicas sin cambiar el tokenizado del texto plano.

Es relevante ahora porque propone una alternativa abierta (Apache-2.0 en las partes propias, con umbral comercial heredado de LFM) a modelos DNA+texto cerrados o de mayor escala como Carbon-X, con resultados medidos y reproducidos en benchmarks publicos de genomica (GenomeQA, BioReason, NextBase) y de seguimiento de instrucciones (IFEval).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (backbone LFM3-1.7B-Base) + torre de ADN Carbon-500M fusionada en el mismo modulo y archivo de pesos |
| Parametros totales | 2.249.801.473 (metadatos del Hub; ~2,25B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (los benchmarks usan prefijos de hasta 4096 bp) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, con bfloat16 en el ejemplo de uso) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 en las aportaciones propias; backbone bajo LFM Open License v1.0 (umbral comercial de 10M USD de ingresos anuales); torre DNA bajo Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`); tamano del repo 4,5 GB |

## Arquitectura y entrenamiento

Carbonite-X parte de LiquidAI LFM3-1.7B-Base como backbone y le anade una torre de ADN Carbon-500M (procedente de HuggingFaceBio/Carbon-500M). El tokenizador se extiende con 343 tokens de ADN: 256 4-mers, tails y los marcadores `<dna>` y `</dna>`. Durante el forward pass, las caracteristicas de la torre se calculan a partir de los spans delimitados por los marcadores `<dna>`, se agregan (pooled final-layer states), se proyectan con un gating y se inyectan como soft tokens al final del span y al final del prompt, sin modificar el tokenizado del texto plano.

El entrenamiento consta de tres fases: extension del tokenizador de ADN con inicializacion composicional de embeddings, preentrenamiento continuado y SFT DNA/texto (efecto de variantes, clasificacion estilo GenomeQA, continuacion de genomas, operaciones de copia exacta y replay general). La fusion de las caracteristicas de la torre como soft tokens se entrena de extremo a extremo con LoRA r64 sobre el backbone, manteniendo congelada la torre Carbon-500M. Los datos de fine-tuning se descontaminaron frente a los conjuntos de benchmark publicos.

## Capacidades

- Generacion de texto conversacional con soporte de chat template (`apply_chat_template`).
- Comprension de secuencias de ADN introducidas en el prompt mediante marcadores `<dna>`/`</dna>` y tokens de 4-mers.
- Clasificacion genomica estilo GenomeQA: enhancer, splice, histone, TFBS, motif y eucariota.
- Prediccion del efecto de variantes (SNV y no-SNV) en formato de dos secuencias tipo tarjeta BioReason.
- Continuacion de genoma base a base (tarea NextBase).
- Operaciones de copia exacta sobre secuencias.
- Seguimiento de instrucciones generico, evaluado con IFEval (nivel de prompt, laxo y estricto).
- Extraccion de caracteristicas (`feature-extraction` en los tags) y soporte multimodal DNA+texto.
- Requiere `trust_remote_code=True` y codigo personalizado (`custom_code`).

## Casos de uso

- Anotacion de elementos regulatorios: el modelo puede clasificar regiones de ADN en categorias como enhancer, TFBS o splice a partir de un prompt con la secuencia entre marcadores `<dna>`, usando el protocolo de GenomeQA (subtask enhancer 39.4 o motif 44.0 de rendimiento medido).
- Priorizacion de variantes geneticas: en pipelines de analisis de SNP y variantes no-SNV se puede interrogar al modelo con pares de secuencias (referencia y alternativa) para obtener una clasificacion sensible/especifica, encajando en herramientas tipo BioReason (59.73 bal-acc en Coding y sensibilidad 0.493 / especificidad 0.702).
- Generacion de secuencias de ADN complementarias o continuaciones de 1 kb: util en tareas de diseno de sondas o continuacion de fragmentos genomicos, donde NextBase en prefijos de 1000 bp alcanza 31,44% por base (equiparado a Carbon-X en el mismo protocolo local).
- Asistente conversacional para bioinformaticos: con chat template y contexto de texto libre, se puede mantener conversaciones multi-turno explicando secuencias o resultados de analisis, con IFEval laxo de 39,19% (54,56% de precision por instruccion).
- Investigacion de fusion multimodal DNA+texto: el diseno de soft tokens via projections y gating sirve como base para experimentos academicos de integracion de torres genomicas en LLMs, al estar disponible el codigo y la arquitectura de entrenamiento (LoRA r64 con torre congelada).
- Evaluacion comparativa reproducible: dado que los datos de decontaminacion y las configuraciones de benchmark se publican, sirve para replicar y auditar metodologias de evaluacion genomica en entornos con presupuesto limitado (modelo de ~2,25B, repo de 4,5 GB).

## Benchmarks y rendimiento

| Benchmark | Carbonite-X | Carbon-X (referencia publicada) |
|---|---|---|
| GenomeQA macro (2.600 items) | 34,77 | 63,6 |
| BioReason Coding (n=1.233, prompt de tarjeta) | 59,73 bal-acc (sens. 0,493 / espec. 0,702) | 74,9 |
| BioReason Non-SNV (n=873, prompt de tarjeta) | 44,74 bal-acc (sens. 0,392 / espec. 0,503) | 85,1 |
| NextBase aprox-600 (prefijo 4096 bp, muestreo) | 28,09% por base | — |
| NextBase protocolo local emparejado (200 seqs, prefijo 1000 bp, greedy) | 31,44% por base | 31,37% (medido) |
| IFEval loose, nivel de prompt (541) | 39,19% (instruction-acc 54,56%) | 79,3 |
| IFEval strict, nivel de prompt | 34,57% (instruction-acc 50,48%) | — |

Desglose GenomeQA por subtareas (v2): enhancer 39,4; splice 23,4; histone 28,2; TFBS 26,4; motif 44,0; eucariota 47,2. Media aritmetica de GenomeQA, BioReason-Coding, BioReason-Non-SNV y NextBase-aprox para Carbonite-X: 41,83, frente a la media publicada de Carbon-X de 65,75. En el protocolo local de NextBase emparejado las puntuaciones son practicamente identicas (31,44% vs 31,37%). Las cifras de Carbon-X en GenomeQA, BioReason y el resto se basan en publicacion ajena, con items oficiales gated y no directamente comparables en NextBase aprox-600 ni en FrontierVEP (no evaluado).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, con 2,25B de parametros, en bfloat16 se suele requerir del orden de 4-5 GB de pesos mas overhead de KV cache; los datos exactos de contexto y sobrecarga no se publican.
- GPU recomendadas: no disponible explicitamente; el ejemplo usa `.cuda()` con `torch.bfloat16` sin indicar modelo de GPU.
- Cabe en GPU de consumo: no se confirma en la informacion, aunque por tamano de pesos y bfloat16 seria plausible en gamas altas (p. ej. RTX 4090) si la torre y el contexto encajan; sin dato oficial.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`, `AutoTokenizer`) con `trust_remote_code=True`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al usar `custom_code` los backends estandar podrian requerir adaptaciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento clave | Disponibilidad |
|---|---|---|---|---|---|
| Carbonite-X | ~2,25B (1,7B backbone + 500M torre) | no disponible | Apache-2.0 propio + LFM Open License v1.0 (umbral 10M USD) | Media 41,83 en 4 benchmarks; IFEval laxo 39,19%; BioReason Coding 59,73 | Hub: snowyautumn/carbonite-x |
| Carbon-X | no disponible | no disponible | no disponible | GenomeQA 63,6; BioReason Coding 74,9; BioReason Non-SNV 85,1; IFEval 79,3 | Referenciado, no se indica enlace |
| LFM3-1.7B-Base | 1,7B | no disponible | LFM Open License v1.0 | Backbone base sin capacidades de ADN | LiquidAI (upstream) |
| Carbon-500M | 500M | no disponible | Apache-2.0 | Torre de ADN, sin chat text-generation | HuggingFaceBio (upstream) |

Carbon-X es el comparador directo publicado en la model card; las cifras de Carbon-X provienen de su publicacion y no se han replicado salvo el protocolo local de NextBase.

## Limitaciones y advertencias

- El efecto de variantes no-SNV en formato de dos secuencias (tipo tarjeta) es el eje mas debil: 44,74 de balanced accuracy (sensibilidad 0,392 / especificidad 0,503); con prompts de una sola secuencia (estilo finedna) se comporta mejor.
- El seguimiento de instrucciones (IFEval 39,19% laxo, 34,57% estricto) esta por debajo de modelos comparables y refleja la escala 1,7B y la mezcla de entrenamiento sesgada hacia ADN.
- La continuacion de prefijos largos (NextBase a 4096 bp, 28,09%) es peor que a 1000 bp (31,44% en protocolo local), por lo que secuencias de entrada muy largas degradan el resultado.
- Riesgo de alucinacion y sesgos: no se documentan de forma especifica; el modelo es de codigo personalizado (`custom_code`) y requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor.
- Licencia: las aportaciones propias son Apache-2.0, pero el backbone LFM3-1.7B-Base impone LFM Open License v1.0, que no permite uso comercial a entidades con ingresos anuales de 10M USD o superiores (salvo organizaciones sin animo de lucro calificadas con fines no comerciales/de investigacion). Para una explotacion comercial del modelo combinado hay que contar con ese umbral.
- Idiomas soportados y longitud de contexto no publicados: la idoneidad multilingue queda sin garantia.
- FrontierVEP y parte de los conjuntos oficiales estan gated y no evaluados; los resultados reportados son de una unica ejecucion con decodificacion muestreada en tareas generativas.
- Repo nuevo (creado el 24-12-2026) con 61 descargas y 0 likes: escasa comunidad de validacion todavia.

## Enlaces

- Hugging Face: https://huggingface.co/snowyautumn/carbonite-x
- Backbone: LiquidAI LFM3-1.7B-Base (referenciado en la model card)
- Torre DNA: HuggingFaceBio/Carbon-500M (referenciado en la model card)
- LICENCIA LFM v1.0: `LICENSE-LFM-v1.0.txt` dentro del repositorio
- LICENCIA Apache 2.0: `LICENSE-APACHE-2.0.txt` dentro del repositorio
- No se proporcionan otros enlaces (papers, blogs, demos o repositorios adicionales) en la informacion disponible.
