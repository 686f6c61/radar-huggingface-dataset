# RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE

## Resumen

Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE es un adaptador LoRA publicado por Rhein Industries sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos. El adaptador esta especializado en dos tareas concretas: correccion gramatical (GEC) en 12 lenguas europeas y traduccion automatica entre 66 pares de idiomas (132 direcciones), incluyendo pares que no pasan por el ingles.

La relevancia tecnica del checkpoint no reside solo en la tarea, sino en su estudio de colocacion de componentes: el autor investiga donde insertar modulos PEFT (atencion QSA, expertos compartidos, router MoE y una capa de n-gramas PLE) para maximizar la sinergia arquitectonica sin degradar las capacidades generales del modelo base. El adaptador final ocupa 97,02 MB (50.868.224 parametros entrenables) y mantiene congeladas tanto la tabla n-gram de 20.500 millones de parametros como las 30 capas Linear Gated DeltaNet del modelo base.

El resultado es un checkpoint de investigacion archivado: la propia model card advierte de que ha sido superado por EuroPolyglot-LoRA y recomienda ese release para produccion. Aun asi, se mantiene publico para reproducibilidad del estudio de colocacion de n-gramas y ofrece metricas verificables sobre splits de test publicos, con licencia Apache 2.0 y soporte para 12 idiomas europeos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre transformer Qwen4 con atencion QSA, expertos compartidos y capas Linear Gated DeltaNet; adaptador LoRA (PEFT) con modulo PLE de n-gramas |
| Parametros totales | 35.000 millones (modelo base); 50.868.224 parametros entrenables en el adaptador |
| Parametros activos | 3.000 millones (modelo base, MoE A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (existe una variante NVFP4 publicada por el autor) |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); repo de 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE con 35.000 millones de parametros totales y 3.000 millones activos por token. La contribucion del checkpoint es la colocacion de modulos PEFT: LoRA completo sobre la atencion QSA (10 capas, LR 1.5e-4), LoRA sobre el experto compartido siempre activo (40 capas, LR 1.5e-4), un router MoE con LR bajo (2e-5) y una compuerta PLE de capa 1 con convolucion dilatada y LR suave (5e-5). La tabla n-gram de 20.500 millones de parametros y las 30 capas Linear Gated DeltaNet permanecen completamente congeladas, de modo que la "Stream 0" queda sellada (0,0006) y la "Stream 2" no se secuestra (0,0150), mientras que la "Stream 1" lexica nativa sube de 0,0448 a 0,0505.

El entrenamiento se realizo en BF16 puro (backbone de texto de 70,08 GB en GPU mas tabla n-gram de 20.500 millones residente en CPU) sobre 38.400 ejemplos balanceados (1.200 pasos con batch 32), usando exactamente la misma mezcla y semilla (42) que EuroPolyglot-LoRA, extraida de los splits publicos de train de EuroGEC-Real-12L v4.5 y EuroMT-Clean-12L v3.0. El adaptador usa `modules_to_save` de PEFT para la compuerta y convolucion PLE de capa 1 y para las compuertas del router MoE, y tras `merge_and_unload()` exporta un checkpoint compatible con el serving host-pinned PLE de SGLang. El autor declara compatibilidad bit-equivalente con `peft>=0.15`.

## Capacidades

- Correccion gramatical (GEC) en 12 lenguas europeas: checo, aleman, griego, ingles, espanol, frances, italiano, neerlandes, polaco, portugues, sueco y ucraniano.
- Traduccion automatica en 66 pares (132 direcciones) entre las 12 lenguas, incluyendo pares directos no ingleses X↔Y.
- Salida en JSON explicado para GEC: la model card reporta una metrica especifica de "Explained JSON Corrected F0.5" con validacion de esquema.
- Generacion de texto general heredada del modelo base (matematicas verificables, logica, codigo Python/SQL y recuerdo factual), con retencion declarada del 95,0 % frente al base.
- Modo de decodificacion greedy con `enable_thinking=False` en las evaluaciones publicadas; no se documenta soporte de tool calling ni de agentes multi-paso.
- Capacidades multilingues limitadas a las 12 lenguas del dataset de entrenamiento; no se declaran capacidades de vision ni audio.

## Casos de uso

- Correccion gramatical en produccion editorial: el modelo detecta y corrige errores en 12 lenguas con una tasa de sobre-edicion del 7,2 % sobre texto limpio, lo que lo hace apto para pipelines de revision donde el coste de un falso positivo es alto.
- Traduccion intraeuropea sin pivote ingles: para pares como polaco-ucraniano o sueco-neerlandes, el modelo evita el paso por ingles y obtiene 61,22 chrF++ en pares directos X↔Y, util en administraciones publicas y medios regionales.
- Localizacion de documentacion tecnica: combinando GEC y traduccion en un mismo adaptador, un equipo puede normalizar el texto origen y traducirlo a varios idiomas de destino con un solo checkpoint y una sola politica de licencia Apache 2.0.
- Preprocesado de corpus para entrenamiento: el modelo puede limpiar y normalizar texto multilingue antes de alimentar otros modelos, aprovechando su tasa de sobre-edicion baja para no alterar texto ya correcto.
- Atencion al cliente multilingue en Europa: con las 12 lenguas cubiertas y contexto del modelo base, puede gestionar conversaciones en checo, griego o portugues sin cambiar de modelo por idioma.
- Investigacion en colocacion de modulos PEFT: el checkpoint y su estudio asociado permiten reproducir experimentos sobre donde insertar LoRA, routers y compuertas PLE en arquitecturas MoE con capas DeltaNet, como referencia para nuevos adaptadores.
- Serving de bajo coste en GPU consumer: al ser un adaptador de 97 MB sobre un base MoE de 3.000 millones activos, el despliegue completo es viable en hardware de gama alta de consumo, y el autor publica una variante NVFP4 lista para RTX 5090.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre splits de test publicos, con decodificacion greedy y `enable_thinking=False`.

| Modelo | Tamano adaptador | EuroGEC 12L F0.5 (OE) | Explained JSON valido · F0.5 (OE) | EuroMT 66 pares chrF++ (X↔Y / EN↔X) | Retencion |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (base congelado) | — | 0,4276 (37,2 %) | 73,3 % · 0,4910 (22,2 %) | 60,76 (59,85 / 65,49) | 72,5 % |
| EuroGEC-QSA (P0) | 7,38 MB | 0,6975 (8,9 %) | 91,7 % · 0,7382 (2,8 %) | 61,14 (60,04 / 66,88) | 97,5 % |
| **EuroPolyglot-QSA-Shared-PLE (P1)** | 97,02 MB | **0,7201** (7,2 %) | 93,3 % · **0,6977** (5,6 %) | **62,50** (61,22 / 69,21) | 95,0 % |

Metricas adicionales del model-index oficial: Edit F0.5 de 0,7319, Clean Over-Edit Rate de 0,0611 y Explained JSON Corrected F0.5 de 0,708 sobre EuroGEC-Real-12L test; chrF++ de 62,08 en los 66 pares y 60,96 en pares directos no ingleses sobre EuroMT-Clean-12L test. La model card menciona mejoras de +3,72 en EN↔X, +4,93 hacia ucraniano y +5,24 hacia sueco.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone de texto en BF16 ocupa 70,08 GB en GPU, mas una tabla n-gram de 20.500 millones residente en CPU (no en VRAM). El adaptador anade 97 MB.
- GPU recomendadas: para BF16 completo se requiere un nodo multi-GPU (varias A100 80 GB o H100 80 GB). La variante NVFP4 publicada por el autor esta pensada para RTX 5090 con un rendimiento declarado de 303-309 tok/s con MTP3.
- Cabe en GPU consumer: no en BF16; si en la variante NVFP4 cuantizada sobre RTX 5090, segun la model card.
- Opciones de despliegue: PEFT (`PeftModel.from_pretrained`) para carga nativa, `merge_and_unload()` para exportar checkpoint standalone, y SGLang con serving host-pinned PLE. No se documentan vLLM, llama.cpp ni Ollama para esta variante.
- Latencia y throughput: 303-309 tok/s (MTP3) declarados para la variante NVFP4 en RTX 5090; no hay cifras publicadas para la variante BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GEC 12L F0.5 | MT 66 pares chrF++ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EuroPolyglot-QSA-Shared-PLE (este) | 35B totales / 3B activos + 50,9M adaptador | no disponible | 0,7201 | 62,50 | Apache 2.0 | Hugging Face (archivado) |
| EuroGEC-QSA (P0) | 35B / 3B + 7,38 MB adaptador | no disponible | 0,6975 | 61,14 | Apache 2.0 | Hugging Face |
| EuroPolyglot-LoRA | 35B / 3B + adaptador | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (release recomendado) |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | no disponible | 0,4276 | 60,76 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Checkpoint archivado: la model card lo marca explicitamente como superseded y recomienda EuroPolyglot-LoRA para produccion; usarlo en produccion implica asumir un release no mantenido.
- Metricas no verificadas: todos los resultados del model-index tienen `verified: false` y proceden del propio autor.
- Cobertura limitada a 12 lenguas europeas; fuera de ese conjunto no hay garantias ni evaluacion.
- Riesgo de sobre-edicion en GEC: 7,2 % sobre texto ya limpio, y 5,6 % en el modo JSON explicado; en dominios muy formales puede introducir cambios no deseados.
- Retencion general del 95,0 % frente al base: hay una perdida medible de capacidades generales (matematicas, logica, codigo) tras el ajuste.
- El adaptador depende de la tabla n-gram de 20.500 millones en CPU y de las capas DeltaNet congeladas; el serving requiere infraestructura compatible con host-pinned PLE (SGLang) o el merge completo.
- No se documentan capacidades de tool calling, agentes ni vision; no asumir comportamiento agentico.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen4-35B-A3B deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release recomendado para produccion (EuroPolyglot-LoRA): https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA
- Variante NVFP4 para RTX 5090: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE-NVFP4
- Repositorio del estudio: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- Demo del estudio: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
- Dataset GEC: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset MT: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
