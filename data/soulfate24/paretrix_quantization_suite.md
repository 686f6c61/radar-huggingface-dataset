# Soulfate24/Paretrix_Quantization_Suite

## Resumen

Paretrix Quantization Suite v3.4.1 es una suite de herramientas de cuantizacion para modelos GGUF en llama.cpp desarrollada por el usuario Soulfate24. No se trata de un modelo de lenguaje, sino de un metodo empirico y activation-aware que planifica cada "rung" (escalon) de cuantizacion futura a partir de mediciones reales del propio modelo: mueve cada clase de tensor individualmente a cada tipo de cuantizacion y mide el KLD frente a los logits BF16 de referencia.

Su propuesta tecnica se basa en una escalera modular de niveles —Fidelity (48%), Precision (42%), Quality (36%), Compact (33%), Mini (30%), Nano (27%), Pico (24%), Femto (21%), Atto (19.5%) y Zepto (18%)— donde cada nivel se planifica mediante un knapsack exacto para maximizar la fidelidad dentro de una banda de peso dada. Se aplica a modelos de lenguaje, modelos de decision, modulos de vision, audio y decodificacion especulativa.

El elemento diferenciador es que el conocimiento de sensibilidad por clase de tensor se almacena en unidades normalizadas (sigma) y se transfiere entre modelos de la misma familia y entre checkpoints de distinto tamano. La suite incluye duelo directo contra el campeon del rung en ctx 4096x8, una metrica de recomendacion (estrella) con techo KLD de 0.045 y una medida de Pareto de 33 dominaciones estrictas declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Suite de cuantizacion (no es un modelo); genera GGUF para llama.cpp |
| Parametros totales | no disponible (depende del modelo base al que se aplica) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 x 8 (regimen de duelo/veredicto declarado) |
| Tipos de cuantizacion | Q8_0, Q6_K-imx, IQ4_XS-imx, Q4_K-pure (bases); mezclas planificadas por knapsack |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (generado); no produce safetensors |

## Arquitectura y entrenamiento

Paretrix no entrena modelos: es un pipeline de planificacion de cuantizacion. El metodo opera en tres capas. La primera es una cache por modelo (`model-paretrix.json`) que guarda matrices, planes, leyes y campeones del modelo base. La segunda es una matriz de sensibilidad donde cada celda almacena el KLD(IQ4_XS-imx) menos el KLD(Q8_0) normalizado por la sensibilidad sigma del modelo, de modo que checkpoints de distinto tamano comparten una misma escala. La tercera capa son las leyes derivadas que se aplican al siguiente modelo de la misma familia.

Cada rung de la escalera Mod-3 (bandas de peso en multiplos del 3% del BF16 sin cuantizar, con tolerancia de +/-1.5 pp) se planifica desde Q8_0 y desde bases stock dentro de un rango de peso x0.85-1.10. Un knapsack exacto decide que tipo de cuantizacion recibe cada clase de tensor. Los niveles Femto, Atto y Zepto son "ganados": solo se planifican si el rung inmediatamente superior lee un KLD por debajo del techo de 0.045.

El regimen de evaluacion se fija en ctx 4096x8 y compara top-p frente a un objetivo de 91.5%, con un margen de lectura del 18% sobre el KLD del propio rung (0.0548 satisface 0.045, 0.0549 no). Para modelos de decision se emplea un criterio dual (dos estrellas para respuestas iguales a BF16, una estrella para calidad equiparable).

## Capacidades

- Generacion de planes de cuantizacion GGUF por clase de tensor, con presupuesto de peso en multiplos del 3% del BF16 origen.
- Cuantizacion de modelos de lenguaje, modelos de decision, modulos de vision, audio y modulos de decodificacion especulativa (drafts).
- Transferencia de matrices de sensibilidad entre modelos de la misma familia y entre checkpoints de distinta fidelidad.
- Duelo automatico contra el campeon del rung y pase local de ajuste de un notch arriba o abajo por clase.
- Calculo de la estrella de recomendacion (rung optimo con top-p mas cercano a 91.5% bajo el techo KLD de 0.045).
- Soporte de bases Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure; integracion con llama.cpp (build 12420 declarado) y gguf-py.
- No dispone de capacidades de generacion de texto, vision, audio ni razonamiento por si misma: las hereda del modelo al que se aplica.

## Casos de uso

- Despliegue en edge de modelos de 9B o mayores en GPU de 8 GB VRAM: la suite ofrece el rung Mini (30%) disenado explicitamente para ese perfil, con un KLD medido de 0.0527 sobre OvisOCR3.
- Cuantizacion de codigo y matematicas de alta entropia: el rung Precision (42%) se planifica desde Q8_0 y Q6_K-imx y esta orientado a preservar razonamiento numerico y generacion de codigo, con KLD 0.0047 en OvisOCR3.
- Archivo de alta fidelidad: el rung Fidelity (48%) produce pesos practicamente equivalentes al BF16 (KLD 0.0025 sobre OvisOCR3), adecuado para preservar el modelo original antes de experimentos posteriores.
- Reduccion de drafts de decodificacion especulativa: la suite contempla modulos de decodificacion especulativa como objetivo de cuantizacion independiente, permitiendo comprimir el modelo draft sin tocar el principal.
- Cuantizacion de modelos de vision y audio: los tags y la documentacion declarados incluyen vision y audio como clases tratables, relevante en pipelines multimodales donde la sensibilidad por capa difiere del texto.
- Reutilizacion de la ley de sensibilidad en finetunes: un `model-paretrix.json` copiado funciona como prior para un nuevo finetune de la misma familia, evitando repetir toda la busqueda empirica.
- Evaluacion comparativa de cuantizaciones stock: la suite puede enfrentar un cuant stock contra el campeon y, si domina o empata mas ligero, arrebatarle el rung a traves del mismo duelo.
- Cuantizacion de modelos de decision (clasificadores, rerankers): stars duales (respuesta identica a BF16 y calidad equiparable) permiten validar el rung segun criterio de decision en lugar de PPL.

## Benchmarks y rendimiento

La model card proporciona datos de KLD sobre el modelo OvisOCR3 (0.8B) para la escalera, pero no publica MMLU, HumanEval ni GSM8K.

| Tier | Ratio | KLD (OvisOCR3) | Proposito |
|---|---:|---:|---|
| Fidelity | 48% | 0.0025 | Archivo de alta fidelidad |
| Precision | 42% | 0.0047 | Codigo, matematicas, razonamiento de alta entropia |
| Quality | 36% | 0.0139 | Produccion general |
| Compact | 33% | 0.0292 | Uso diario para arquitecturas 2B-4B |
| Mini | 30% | 0.0527 | Entrada para >=9B en 8 GB VRAM |
| Nano | 27% | 0.0824 | Edge por debajo de stock IQ4_XS |
| Pico | 24% | 0.1702 | Presupuesto edge |
| Femto | 21% | 0.2947 | Ganado si Pico < 0.045 |
| Atto | 19.5% | no disponible | Ganado si Femto < 0.045 |
| Zepto | 18% | no disponible | Ganado si Atto < 0.045 |

Metricas adicionales declaradas: 33 dominaciones estrictas Pareto; techo KLD recomendado de 0.045; regimen de veredicto ctx 4096x8; build de llama.cpp 12420.

## Requisitos de hardware

- La suite no requiere GPU: la planificacion se ejecuta en CPU sobre los logits BF16 y las mediciones de KLD.
- El coste de VRAM de los modelos cuantizados depende del modelo base y del rung aplicado; la banda de cada rung esta en multiplos del 3% del BF16 (Fidelity 48% … Zepto 18%).
- El rung Mini (30%) esta explicitamente orientado a modelos >=9B que deben caber en GPU consumer de 8 GB VRAM.
- Para el duelo a ctx 4096x8 con KLD frente a BF16 se necesita memoria suficiente para cargar ambos modelos o ejecutarlos secuencialmente; no se especifican cifras.
- Herramientas declaradas: llama.cpp (build 12420) y gguf-py.
- Latencia y throughput de la propia suite: no disponibles.
- llama.cpp mantiene el embedding de entrada en CPU independientemente de `-ngl`, por lo que el peso en VRAM de un rung es inferior al peso en disco (documentado desde 3.4.0).

## Comparativa con modelos similares

| Aspecto | Paretrix Suite | Cuantizacion stock llama.cpp (Q4_K_M, IQ4_XS) | Quanto / GPTQ / AWQ |
|---|---|---|---|
| Tipo | Suite de cuantizacion GGUF empirica | Tipos GGUF predefinidos uniformes | Cuantizacion de pesos en PyTorch |
| Estrategia | Knapsack exacto por clase de tensor | Un tipo dominante por red | Por grupo/canal, normalmente con datos de calibracion |
| Transfiere entre checkpoints | Si (matriz en unidades sigma) | No aplica | No documentado |
| Evaluacion KLD | Si, en ctx 4096x8 frente a BF16 | No integrada | Habitualmente PPL |
| Licencia | Apache-2.0 | MIT (llama.cpp) | Depende de cada proyecto |
| Formatos soportados | GGUF | GGUF | Pesos PyTorch, exportable a otros |
| Orientado a | Modelos GGUF end-to-end | Compatibilidad upstream | Fine-tuning y servido en Python |

No se dispone de comparativa de rendimiento numerica frente a stock IQ4_XS o Q4_K_M fuera de los KLD de OvisOCR3.

## Limitaciones y advertencias

- La documentacion de la model card esta parcialmente truncada; los datos sobre niveles Atto y Zepto, benchmarks de modelos mayores y detalle del knapsack no estan completos.
- La suite no es un modelo: no se debe listar en catalogos como LLM, VLM ni modelo de audio. Los tags "vision", "audio" y "decision-models" se refieren a los tipos de modelos cuantizables.
- Los KLD publicados corresponden unicamente a OvisOCR3 (0.8B); no hay evidencia publica del comportamiento en arquitecturas mayores.
- La transferencia de matriz entre modelos de la misma familia asume sensibilidad comparable; no hay datos sobre el error de esa transferencia entre finetunes.
- El regimen de veredicto ctx 4096x8 limita la validacion a ventana corta; metricas con contextos superiores no estan publicadas.
- La licencia Apache-2.0 aplica a la suite; la licencia de los modelos cuantizados depende de cada modelo base y debe verificarse individualmente.
- El paquete tiene 0 descargas y solo 5 likes: sin adopcion publica observable, por lo que la reproducibilidad externa no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Repositorio llama.cpp (referenciado en badge): https://github.com/ggml-org/llama.cpp
- Paper arXiv 2604.18556: https://arxiv.org/abs/2604.18556
- Paper arXiv 2605.00649: https://arxiv.org/abs/2605.00649
- Paper arXiv 2503.01840: https://arxiv.org/abs/2503.01840
