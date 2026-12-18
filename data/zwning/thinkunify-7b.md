# zwning/ThinkUnify-7B

## Resumen

ThinkUnify-7B es un modelo multimodal unificado de tipo vision-language desarrollado por zwning que integra comprension de imagenes y generacion de imagenes dentro de un unico backbone Mixture-of-Transformers (MoT), lo que permite razonamiento visual intercalado en multiples rondas (texto a imagen a texto). Se construye como un fine-tune de ByteDance-Seed/BAGEL-7B-MoT sobre un conjunto SFT de 123.000 muestras de razonamiento intercalado (zwning/ThinkUnify-Train) y anade tres componentes tecnicos: Q-Proj, ITD y ReAL.

El modelo aborda el cuello de botella de los sistemas unificados que alternan comprension y generacion: el coste de decodificar y recodificar latentes VAE entre rondas. Con Q-Proj se alinean los latentes VAE con el espacio de comprension SigLIP; con ITD se reduce la resolucion de la ODE de 50 pasos a unos 8 pasos mediante autodestilacion online; y con ReAL se refuerza la fidelidad espacial y espectral de los latentes predichos.

Es relevante porque demuestra que un backbone de ~7B parametros puede sostener razonamiento visual iterativo y sintesis de imagen de forma coherente, con mejoras notables frente a su base en benchmarks de comprension (overall 65,5 frente a 59,0), generacion (GenEval 85 frente a 81) y razonamiento intercalado (overall 27,8 frente a 21,6). La licencia es Apache-2.0 y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT), basada en BAGEL-7B-MoT; encoder de comprension SigLIP ViT (NaViT de resolucion variable); generacion con VAE + Flow Matching (Euler ODE) y guiado dual CFG / APG |
| Parametros totales | ~7B segun la model card; los metadatos del Hub reportan 14.607.260.128 parametros en los pesos completos |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card indica precision bf16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone MoT procesa una secuencia empaquetada de tokens de texto, tokens de comprension ViT y tokens de generacion VAE: todos comparten la auto-atencion multi-cabeza, pero se enrutan por expertos feed-forward especificos de cada modalidad. La rama de comprension usa un SigLIP ViT con NaViT de resolucion variable; la rama de generacion emplea un VAE con Flow Matching resuelto mediante ODE de Euler y guiado dual CFG / APG. Sobre esa base, ThinkUnify incorpora Q-Proj (modulo de proyeccion basado en Q-Former que alinea caracteristicas latentes del VAE con el espacio de comprension SigLIP y elimina el cuello de botella de decodificar y recodificar en razonamiento multi-ronda), ITD (Incremental Timestep Distillation, que comprime la resolucion de la ODE de 50 pasos a unos 8 pasos mediante autodestilacion online con velocidades atajo) y ReAL (Reconstruction Alignment Loss, que impone fidelidad de gradiente espacial y magnitud espectral sobre los latentes VAE predichos).

El entrenamiento se realizo con FSDP (FULL_SHARD), partiendo de BAGEL-7B-MoT y afinando sobre un conjunto SFT de 123.000 muestras de razonamiento intercalado (dataset zwning/ThinkUnify-Train). La model card no detalla el numero total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO; la informacion disponible solo menciona el fine-tune supervisado. El modelo se distribuye en bf16 y el repositorio ocupa 175,0 GB.

## Capacidades

- Comprension de imagen y texto (image-text-to-text) con encoder SigLIP ViT de resolucion variable.
- Generacion de imagenes mediante VAE + Flow Matching, con guiado dual CFG / APG.
- Razonamiento visual intercalado en multiples rondas (texto a imagen a texto), con soporte de etiquetas think segun la model card.
- Razonamiento matematico y de diagramas (evaluado en MathVista y ChartQA).
- Comprension de graficos y documentos visuales (ChartQA, AI2D).
- Generacion de texto en ingles.
- Capacidad de sintesis de imagen condicionada por texto (GenEval).
- No se menciona soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se menciona soporte de audio ni de video.

## Casos de uso

- Razonamiento visual iterativo en investigacion: el modelo puede alternar pasos de texto y generacion de imagen intermedia para resolver problemas visuales de varias rondas, gracias a Q-Proj, que evita el coste de decodificar y recodificar latentes VAE entre rondas.
- Generacion de imagenes interactiva: con ITD, la denoising se reduce de 50 a unos 8 pasos, lo que permite ciclos de generacion a velocidad interactiva dentro de un unico backbone de ~7B.
- Asistencia en tareas de matematica visual: los resultados en MathVista (67,1) y ChartQA (81,0) lo hacen adecuado para prototipos de resolucion de problemas con graficos y diagramas.
- Edicion y refinamiento de imagenes en pipelines de investigacion: el modelo puede recibir una imagen, razonar sobre ella y regenerar una version corregida en la misma sesion, aprovechando la alineacion entre las ramas de comprension y generacion.
- Evaluacion comparativa de modelos unificados: su conjunto de benchmarks (MIRA, UniMMMU, RealUnify, GenEval, MathVista) permite usarlo como referencia en estudios de razonamiento visual intercalado.
- Prototipado de asistentes multimodales: al soportar image-text-to-text y generacion en un solo modelo, sirve para experimentar con asistentes que describen, razonan y sintetizan imagenes sin orquestar dos modelos separados.
- Investigacion academica sobre destilacion de ODE: ITD y ReAL son componentes reutilizables para estudiar aceleracion de muestreo y fidelidad de latentes en modelos de difusion/flow matching.

## Benchmarks y rendimiento

Comprension multimodal general:

| Modelo | AI2D | ChartQA | MathVista | MMMU | MMStar | RealWorldQA | VStar | Overall |
|---|---|---|---|---|---|---|---|---|
| BAGEL-7B | 74,6 | 79,1 | 54,8 | 49,9 | 49,1 | 50,1 | 55,5 | 59,0 |
| ThinkUnify-7B | 77,5 | 81,0 | 67,1 | 50,0 | 60,3 | 62,6 | 63,9 | 65,5 |

Generacion texto-a-imagen (GenEval):

| Modelo | Single | Two | Counting | Colors | Position | Color Attr. | Overall |
|---|---|---|---|---|---|---|---|
| BAGEL | 100 | 96 | 76 | 86 | 52 | 68 | 81 |
| ThinkUnify-7B | 99 | 95 | 91 | 88 | 60 | 75 | 85 |

Razonamiento intercalado (MIRA / UniMMMU / RealUnify):

| Modelo | MIRA | UniMMMU Avg | RealUnify Avg | Overall |
|---|---|---|---|---|
| BAGEL-7B | 8,8 | 22,8 | 33,3 | 21,6 |
| ThinkUnify-7B | 13,6 | 35,0 | 34,8 | 27,8 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con ~7B parametros en bf16, la estimacion habitual ronda 14-16 GB solo para pesos, mas memoria para el VAE, el encoder SigLIP y los latentes de generacion; el repositorio completo ocupa 175,0 GB.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria esperar GPU de datacenter (A100, H100) para evaluacion completa y GPU consumer de gama alta para inferencia en bf16 o cuantizada, pero no hay datos confirmados.
- Cabe en consumer GPU: no disponible de forma confirmada.
- Opciones de despliegue: la model card indica transformers y un flujo de evaluacion propio mediante scripts del repositorio GitHub (scripts/thinkunify_eval_srun.sh) con MODEL_PATH, BAGEL_CONFIG_PATH y EVAL_DATA_ROOT. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La model card indica que ITD reduce la ODE de 50 a unos 8 pasos, lo que implica una aceleracion de generacion, pero no se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comprension (overall) | Generacion (GenEval overall) | Razonamiento intercalado (overall) | Licencia |
|---|---|---|---|---|---|---|
| ThinkUnify-7B | ~7B | no disponible | 65,5 | 85 | 27,8 | Apache-2.0 |
| BAGEL-7B-MoT (base) | ~7B | no disponible | 59,0 | 81 | 21,6 | no disponible en la informacion proporcionada |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos en la informacion proporcionada es frente a su modelo base BAGEL-7B-MoT. No se aportan datos de otros modelos unificados de comprension y generacion para comparar.

## Limitaciones y advertencias

- Es un modelo de investigacion; la model card lo declara no apto para usos criticos de seguridad.
- Puede producir texto factualmente incorrecto e imagenes imperfectas, con riesgo de alucinacion.
- Las imagenes generadas pueden reflejar sesgos presentes en los datos de preentrenamiento y de SFT.
- Hereda las limitaciones de BAGEL-7B-MoT, SigLIP y el VAE.
- Idioma soportado unicamente ingles (en); no hay soporte multilingue declarado.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para conversaciones o documentos muy largos.
- Licencia Apache-2.0, pero la model card advierte de que deben respetarse tambien las licencias del modelo base y de los componentes upstream.
- Requiere descargar adicionalmente BAGEL-7B-MoT para obtener llm_config.json, vit_config.json y ae.safetensors, lo que anade complejidad de despliegue.
- No se documentan tipos de cuantizacion ni soporte de tool calling, lo que limita su uso directo en pipelines de agentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zwning/ThinkUnify-7B
- Repositorio de codigo: https://github.com/pami-zwning/ThinkUnify
- Modelo base: https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT
- Repositorio de BAGEL: https://github.com/ByteDance-Seed/Bagel
- Dataset de entrenamiento: https://huggingface.co/datasets/zwning/ThinkUnify-Train
