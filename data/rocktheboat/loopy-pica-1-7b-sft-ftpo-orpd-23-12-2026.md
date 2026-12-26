# RockTheBoat/loopy-pica-1.7B-SFT-FTPO-ORPD-23-12-2026

## Resumen

loopy pica 1.7B SFT FTPO ORPD 23-12-2026 es un ajuste fino orientado exclusivamente al razonamiento (reasoning-only) del modelo base LFM3-1.7B-Base de LiquidAI, publicado por el usuario RockTheBoat en Hugging Face. Su pipeline combina aproximadamente 2,5B de tokens unicos de SFT, tres epocas de entrenamiento FTPO sobre 0,292M de tokens y una epoca de OPRD-Vanilla cosido con el instruct LFM3-1.7B como profesor sobre unos 70M de tokens.

El modelo cuenta con 1.728.801.536 parametros (1,7B), usa arquitectura lfm3 con codigo personalizado (etiqueta custom_code) y pesos en formato safetensors de 3,5 GB. El autor declara entrenamiento de unos 3,43B de tokens totales, mayoritariamente en ingles aunque con un bloque importante probablemente en chino.

Su interes radica en haber sido afinado para razonar a traves de etiquetas think y con presupuestos de generacion muy amplios (hasta 40.000 tokens), lo que produce resultados altos en IFEval (90-94%) y Multi-IF, ademas de ARC-E (95,16%) y ARC-C (89,68%) en modo razonamiento. Sin embargo, su licencia y el pipeline no estan declarados en el Hub, por lo que su uso en produccion requiere verificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm3 (transformer, codigo personalizado; variante no detallada en la model card) |
| Parametros totales | 1.728.801.536 (~1,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | principalmente ingles, con porcion significativa probablemente en chino (no confirmado) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,5 GB |
| Datasets de entrenamiento | RockTheBoat/po_ptokach_2b, RockTheBoat/po_ptokach_500m |
| Tokens de entrenamiento | ~3,43B |
| Descargas / likes | 106 / 0 |
| Fecha de creacion | 2026-12-23 |

## Arquitectura y entrenamiento

El modelo parte de LFM3-1.7B-Base de LiquidAI, una arquitectura de tipo LFM3 que la model card identifica con la etiqueta `lfm3` y que exige `custom_code` para cargarse. No se aportan detalles sobre el numero de capas, dimension oculta, mecanismos de atencion (MHA/GQA/MQA), posicionales o si emplea tecnicas hibridas tipo SSM o atencion lineal; esa informacion no esta disponible en la model card.

El proceso de ajuste tiene tres fases segun el autor: (1) 2,5B de tokens unicos de SFT, sin especificar composicion; (2) 3 epocas de FTPO sobre 0,292M de tokens; y (3) 1 epoca de OPRD-Vanilla usando LFM3-1.7B como modelo profesor sobre aproximadamente 70M de tokens, con la cual el autor indica que se obtiene una senal de entrenamiento muy densa. No se detalla si hubo RLHF, DPO adicional ni el esquema de mezcla de datos.

## Capacidades

- Generacion de texto con modo razonamiento explicito mediante etiquetas think, con presupuestos de pensamiento configurables (unrestricted en IFEval, 38.975 tokens en GPQA).
- Razonamiento matemático y de sentido comun: con cifras de ARC-E 95,16% (con razonamiento) y 83,54% en estricto; ARC-C 89,68% y 71,67% en estricto; GPQA 51,01%.
- Seguimiento de instrucciones (instruction following) y formato: IFEval estricto 92,93% en instruccion, 90,20% en prompt; IFBench estricto 58,14% en instruccion.
- Salida estructurada: IFStruct JSON 64,40%, YAML 38,40%, total 51,40%.
- Multiturno y multilenguaje en seguimiento de instrucciones: Multi-IF Overall 74,29% (turno 1: 84,67%; turno 2: 75,12%; turno 3: 63,10%); Multi-IF English Overall 84,04%.
- Conocimiento linguistico en evaluacion de log-likelihood directa: MultiBLiMP PL 89,58%, BLiMP EN 80,59%.
- Capacidades de vision, audio y tool calling: no disponibles en la informacion publicada. No se documenta function calling ni soporte de agentes.

## Casos de uso

- Generacion de respuestas con razonamiento largo para preguntas de razonamiento logico y aritmetico en entornos de investigacion: el modelo ha sido validado con presupuestos de hasta ~39.000 tokens en GPQA, lo que lo hace adecuado para pipelines de evaluacion con muestreo largo (40.000 tokens de generacion maxima).
- Sistemas de evaluacion de instrucciones complejas: con IFEval de hasta 93,88% en instruction loose y IFBench estricto de 58,14%, se puede usar como generador de respuestas controladas en benchmarks internos de instruction following.
- Generacion de JSON/YAML estructurado en pipelines de extraccion: sus resultados en IFStruct (64,40% JSON, 38,40% YAML) permiten usarlo como extractor controlado por esquema, aunque el YAML es debil.
- Chatbots multilenguaje para entorno inglesa: Multi-IF English Overall 84,04% y Multi-IF English Turn 1 91,28% lo hacen utilizable en asistencia conversacional multii-turno en ingles.
- Clasificacion y validacion linguistica via log-likelihood: BLiMP EN 80,59% y MultiBLiMP PL 89,58% permiten usarlo como scorrer en filtrado de datos o validacion gramatical sin generar texto.
- Educacion y tutoria en ciencias: ARC-E 95,16% y ARC-C 89,68% en modo razonamiento lo hacen adecuado para explicar problemas de ciencias escolares con justificacion paso a paso.
- Investigacion de post-entrenamiento: el codigo esta abierto en github.com/adamo1139/po_ptokach, por lo que sirve como referencia reproducible de un pipeline SFT + FTPO + OPRD.

## Benchmarks y rendimiento

Evaluacion con razonamiento (segun model card):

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

Evaluacion sin razonamiento (log-likelihood directa con Fabryka.ai CodeSOTA):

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

Ajustes de muestreo declarados para las ejecuciones completadas: temperatura 0,7, top-p 0,95, top-k 40, penalizacion de repeticion 1,05, longitud maxima de generacion 40.000 tokens, concurrencia 198, una muestra por pregunta, presupuesto de pensamiento 38.975 tokens en GPQA y sin restriccion de pensamiento en IFEval.

## Requisitos de hardware

- VRAM estimada: no se ha publicado una medicion concreta. Por tamano (1,7B parametros) y repositorio de 3,5 GB en safetensors, en precision completa/bf16 se situaria en el entorno de 3,5-4 GB de pesos, y en cuantizacion 8-bit o 4-bit en 2-3 GB y 1-1,5 GB respectivamente (estimaciones, no datos del autor).
- GPU recomendadas: para modo razonamiento con generaciones de hasta 40.000 tokens, se recomienda GPU con al menos 16-24 GB de VRAM (RTX 4090, A100, H100) por el coste de KV cache de ventanas largas.
- Consumer GPU: caben en RTX 3090/4090 en cuantizacion bf16 o inferior; en GPUs de 8-12 GB sera necesario cuantizar y reducir el presupuesto de pensamiento.
- Despliegue: no se documentan servidores compatibles. La etiqueta `custom_code` implica cargar con `trust_remote_code=True` en transformers; vLLM, llama.cpp, Ollama, TGI u otros pueden no ser compatibles sin adaptacion, y no habia confirmacion de soporte en la model card.
- Latencia y throughput: no disponibles. La model card solo indica concurrencia 198 en las ejecuciones de evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento/IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loopy pica 1.7B SFT FTPO ORPD 23-12-2026 | 1,7B | no disponible | IFEval Strict 92,93% (instr.) | no disponible | Hugging Face (RockTheBoat) |
| LFM3-1.7B-Base (LiquidAI) | 1,7B | no disponible | no disponible en la ficha | no disponible en la ficha | Hugging Face (LiquidAI) |
| LFM3-1.7B (instruct, profesor OPRD) | 1,7B | no disponible | no disponible en la ficha | no disponible en la ficha | Hugging Face (LiquidAI) |
| Otras alternativas de 1,5-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de terceros en la informacion proporcionada; la comparativa con otros modelos de 1,5-2B como Qwen, Gemma o Llama no esta documentada en la model card.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si permite uso comercial, si es permisiva o con condiciones. No usar en produccion sin aclarar la licencia.
- Entrenado como "reasoning-only": las evaluaciones sin razonamiento son notablemente mas bajas (ARC-C 50,00%, HellaSwag 57,89%, LAMBADA 48,88%, MathQA 41,61%), por lo que usarlo en modo directo sin etiquetas think puede degradar mucho el rendimiento.
- Generaciones muy largas: presupuestos de hasta 40.000 tokens implican coste computacional y riesgo de bucles o derivas en produccion.
- Salida YAML debil: IFStruct YAML 38,40% frente a JSON 64,40%; no fiable para YAML estructurado en produccion.
- Multilingue parcial: mayoritariamente ingles con porcion probablemente en chino; Multi-IF Turn 3 baja a 63,10%, indicando degradacion en conversaciones largas.
- Idiomas y contexto no documentados: no se puede garantizar ventana maxima ni cobertura de idiomas distinta del ingles.
- Riesgo de alucinacion: no se han evaluado metricas especificas de factualidad (TruthfulQA no aparece); en conocimiento cientifico, PubMedQA 60,00% y MedMCQA 41,76% indican fiabilidad limitada en dominios medicos.
- `custom_code`: requiere confiar en codigo remoto del repositorio, con los riesgos de seguridad que eso implica.
- Estabilidad del modelo: 0 likes y 106 descargas, con fecha de creacion reciente (2026-12-23); no hay evidencia comunitaria de uso productivo.
- No se documenta soporte de tool calling, agentes ni vision/audio, por lo que no debe asumirse.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/loopy-pica-1.7B-SFT-FTPO-ORPD-23-12-2026
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base (referenciado en la model card)
- Modelo profesor: https://huggingface.co/LiquidAI/LFM3-1.7B
- Codigo de entrenamiento: https://github.com/adamo1139/po_ptokach
- Datasets: https://huggingface.co/datasets/RockTheBoat/po_ptokach_2b y https://huggingface.co/datasets/RockTheBoat/po_ptokach_500m
- Paper o blog del modelo: no disponible
