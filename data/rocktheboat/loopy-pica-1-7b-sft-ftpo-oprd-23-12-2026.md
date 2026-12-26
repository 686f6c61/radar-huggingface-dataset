# RockTheBoat/loopy-pica-1.7B-SFT-FTPO-OPRD-23-12-2026

## Resumen

loopy pica 1.7B SFT FTPO OPRD 23-12-2026 es un ajuste fino (fine-tune) de tipo razonamiento exclusivo del modelo base LFM3-1.7B-Base de LiquidAI, publicado por el usuario RockTheBoat en Hugging Face. El modelo cuenta con aproximadamente 1,73 miles de millones de parametros (1.728.801.536 segun los metadatos del Hub), lo que lo situa en la categoria de modelos pequenos, aptos para ejecucion en GPU de consumo. Su nombre hace referencia a la fecha de publicacion (23 de diciembre de 2026) y a las etapas de entrenamiento aplicadas: SFT, FTPO y OPRD.

El modelo resuelve principalmente tareas de instruccion y razonamiento en un formato "reasoning-only", entrenado sobre aproximadamente 3,43 mil millones de tokens, con 2,5 mil millones de tokens unicos de SFT, 3 epocas de 0,292 millones de tokens de FTPO y 1 epoca de OPRD-Vanilla con LFM3-1.7B como modelo profesor sobre unos 70 millones de tokens. Es relevante porque demuestra que es posible aplicar tecnicas de refinamiento de razonamiento sobre un baseline pequeno de la familia LFM3 con resultados competitivos en tareas de seguimiento de instrucciones (IFEval, IFBench) y conocimiento (ARC, GPQA).

La informacion disponible es limitada en varios apartados: no se especifican la licencia, los idiomas oficialmente soportados, el pipeline ni la longitud de contexto maxima del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (familia LiquidAI LFM3, con custom_code en safetensors) |
| Parametros totales | 1.728.801.536 (~1,73B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se indican GGUF ni otras variantes) |
| Idiomas soportados | no disponibles formalmente; la model card indica "mainly English, significant chunk is probably Chinese" |
| Licencia | no disponible |
| Formato de pesos | safetensors (con custom_code) |
| Tamano del repositorio | 3,5 GB |
| Datos de entrenamiento | ~3,43B tokens; 2,5B tokens unicos de SFT; 3 epocas x 0,292M tokens FTPO; 1 epoca OPRD-Vanilla sobre ~70M tokens |

## Arquitectura y entrenamiento

El modelo parte del checkpoint LFM3-1.7B-Base de LiquidAI, un transformer de la familia LFM3 (Liquid Foundation Model 3). Sobre el se ha aplicado un entrenamiento en tres fases declaradas en la model card: un SFT sobre 2,5 mil millones de tokens unicos (hasta un total de aproximadamente 3,43 mil millones de tokens consumidos), seguido de 3 epocas de FTPO con 0,292 millones de tokens y finalmente 1 epoca de OPRD-Vanilla utilizando LFM3-1.7B como modelo profesor sobre aproximadamente 70 millones de tokens. El autor senala que OPRD proporciona una senal de entrenamiento muy densa.

El ajuste es "reasoning-only": el modelo ha sido entrenado para generar cadenas de razonamiento antes de responder, con presupuestos amplios de generacion (hasta 40.000 tokens y un presupuesto de 38.975 tokens en GPQA segun los ajustes de evaluacion). No se detalla la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO mas alla de las fases FTPO/OPRD mencionadas. El codigo de entrenamiento es abierto en https://github.com/adamo1139/po_ptokach.

## Capacidades

- Generacion de texto con modo de razonamiento (thinking) previo a la respuesta.
- Seguimiento estricto de instrucciones, medido con IFEval e IFBench (puntuaciones por encima del 90% en IFEval strict).
- Razonamiento sobre conocimiento cientifico y de sentido comun (ARC-C, ARC-E, GPQA, PIQA, WinoGrande).
- Razonamiento matematico basico y de dominio (MathQA, PubMedQA, MedMCQA).
- Salida estructurada en JSON y YAML (IFStruct: 64,40% JSON, 38,40% YAML).
- Instrucciones multiturno (Multi-IF: 74,29% global, 84,04% en ingles).
- Capacidad multilingue parcial no declarada formalmente (MultiBLiMP PL: 89,58%).
- No se documenta soporte explicito de tool calling, agentes, vision ni audio.

## Casos de uso

- Evaluacion de tecnicas de razonamiento en modelos pequenos: util como banco de pruebas reproducible (con codigo de entrenamiento abierto) para comparar SFT + FTPO + OPRD frente a SFT puro sobre un baseline LFM3-1.7B.
- Generacion de respuestas con razonamiento explicito en entornos de investigacion: el modelo emite cadenas de razonamiento antes de responder, adecuado para estudio de trazas de pensamiento con presupuestos de hasta 40.000 tokens.
- Clasificacion y resolucion de problemas de sentido comun: con 71,67% en ARC-C strict y 89,68% en ARC-C accuracy, puede emplearse en pipelines de QA cientifica para preguntas de nivel escolar.
- Salida estructurada en JSON: con 64,40% en IFStruct JSON, puede integrarse en extractores de datos cuando la salida esperada es JSON simple, aceptando la tasa de error documentada en YAML (38,40%).
- Investigacion sobre alineacion instruccional: las metricas IFEval (92,93% instruction strict) permiten usarlo como referencia para estudiar el efecto del OPRD con modelo profesor en modelos de ~1,7B.
- Ejecucion local en GPU de consumo para prototipos: al ocupar 3,5 GB en safetensors y ~1,73B parametros, es viable en tarjetas de 8-16 GB para prototipado individual.
- Evaluacion de sesgo linguistico y de conocimiento: util como modelo pequeno de referencia en estudios de sesgo y conocimiento factual en ingles.

## Benchmarks y rendimiento

Resultados con razonamiento (extraidos de la model card del autor):

| Benchmark | Score |
|---|---:|
| IFEval Prompt Strict | 90,20% |
| IFEval Instruction Strict | 92,93% |
| IFEval Prompt Loose | 91,31% |
| IFEval Instruction Loose | 93,88% |
| ARC-C Strict Accuracy | 71,67% |
| ARC-C Accuracy | 89,68% |
| ARC-E Strict Accuracy | 83,54% |
| ARC-E Accuracy | 95,16% |
| GPQA | 51,01% |
| IFBench Prompt Strict | 55,00% |
| IFBench Instruction Strict | 58,14% |
| IFBench Prompt Loose | 59,00% |
| IFBench Instruction Loose | 62,21% |
| IFStruct | 51,40% |
| IFStruct JSON | 64,40% |
| IFStruct YAML | 38,40% |
| Multi-IF Overall | 74,29% |
| Multi-IF Turn 1 | 84,67% |
| Multi-IF Turn 2 | 75,12% |
| Multi-IF Turn 3 | 63,10% |
| Multi-IF English Overall | 84,04% |
| Multi-IF English Turn 1 | 91,28% |
| Multi-IF English Turn 2 | 84,46% |
| Multi-IF English Turn 3 | 76,38% |

Resultados sin razonamiento (evaluacion por log-likelihood directa con Fabryka.ai CodeSOTA):

| Benchmark | Score |
|---|---:|
| MultiBLiMP PL | 89,58% |
| BLiMP EN | 80,59% |
| ARC-Easy | 78,62% |
| WSC273 | 72,89% |
| PIQA | 71,93% |
| WinoGrande | 62,35% |
| PubMedQA | 60,00% |
| HellaSwag | 57,89% |
| ARC-Challenge | 50,00% |
| LAMBADA | 48,88% |
| Social IQa | 42,17% |
| MathQA | 41,61% |
| MedMCQA | 41,76% |
| EWoK | 67,84% |

Ajustes de muestreo del modo thinking usados en las evaluaciones publicadas: temperatura 0,7, top-p 0,95, top-k 40, penalizacion de repeticion 1,05, generacion maxima 40.000 tokens, concurrencia 198, una muestra por pregunta, presupuesto de 38.975 tokens en GPQA y sin limite en IFEval dentro del maximo de generacion. No se han publicado resultados de benchmarks del modelo base ni de alternativas comparables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en punto flotante de 16 bits: aproximadamente 3,5 GB para pesos, mas overhead de contexto y KV cache. No se publica longitud de contexto, por lo que el KV cache no puede estimarse con precision.
- Cuantizacion a 8 bits: aproximadamente 1,7-2 GB de pesos (estimacion, no publicada por el autor).
- Cuantizacion a 4 bits: aproximadamente 0,9-1,2 GB de pesos (estimacion, no publicada por el autor).
- GPU recomendadas: cualquier GPU con 8-16 GB de VRAM es suficiente para inferencia en precision nativa; H100/A100 no son necesarias, si bien pueden usarse para procesar lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB.
- Opciones de despliegue: el repo usa safetensors con custom_code; se requiere cargarlo con las herramientas compatibles con LFM3. Para llama.cpp/Ollama no se publica GGUF, aunque podria generarse a partir de los pesos safetensors (no verificado). No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loopy pica 1.7B SFT FTPO OPRD | ~1,73B | no disponible | si (reasoning-only) | no disponible | Hugging Face |
| LFM3-1.7B (base y modelo profesor) | ~1,7B | no disponible | depende del checkpoint | no disponible | Hugging Face (LiquidAI) |
| LFM3-1.7B-Base | ~1,7B | no disponible | no (base) | no disponible | Hugging Face (LiquidAI) |

No se dispone de datos de benchmarks publicados de LFM3-1.7B en esta informacion, por lo que no es posible comparar rendimiento numerico entre los mismos. No se identifican otras alternativas comparables con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el modelo permite uso comercial, modificacion ni redistribucion.
- Idiomas: la model card indica que el idioma principal es el ingles, con "una parte significativa probablemente en chino"; no hay garantia de rendimiento en castellano.
- Longitud de contexto no declarada: no se conoce la ventana maxima real; la configuracion de evaluacion permite hasta 40.000 tokens generados en modo thinking, lo que puede consumir mucha memoria y tiempo.
- Modelo "reasoning-only": el ajuste esta orientado a generar razonamiento antes de responder; las evaluaciones sin razonamiento son inferiores (por ejemplo, ARC-Challenge cae a 50,00% y MathQA a 41,61%).
- IFStruct YAML: 38,40% indica un rendimiento bajo en salida estructurada YAML, a tener en cuenta en produccion.
- Riesgo de alucinacion: al ser un modelo de 1,7B, la generacion de contenido factual puede contener errores, especialmente en dominios especializados (MedMCQA 41,76%).
- Multi-IF cae con los turnos (84,67% -> 63,10% en turno 3), lo que sugiere degradacion en conversaciones multiturno.
- Requiere custom_code: la carga del modelo no es estandar y puede presentar problemas con herramientas de inferencia que no soporten modelos personalizados.
- No se documenta soporte de tool calling ni function calling; su uso en pipelines de agentes no esta verificado.
- Las puntuaciones publicadas proceden del propio autor, solo una muestra por pregunta y con ajustes de muestreo especificos; conviene reproducirlas antes de valorar.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/loopy-pica-1.7B-SFT-FTPO-OPRD-23-12-2026
- Codigo de entrenamiento: https://github.com/adamo1139/po_ptokach
- Modelo profesor (LFM3-1.7B): https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset de SFT: https://huggingface.co/datasets/RockTheBoat/po_ptokach_2b
- Dataset adicional: https://huggingface.co/datasets/RockTheBoat/po_ptokach_500m
