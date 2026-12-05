# RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE

## Resumen

El modelo `RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE` es un adaptador PEFT (LoRA) desarrollado por Rhein Industries sobre el modelo base Qwen/Qwen4-35B-A3B. No se trata de un modelo completo, sino de un conjunto de pesos de adaptación de 97,02 MB (50.868.224 parámetros entrenables) que se aplica sobre el backbone MoE de Qwen4 de 35B parámetros totales con 3B activos. Su propósito es doble: corrección gramatical multilingüe (GEC) en 12 idiomas europeos y traducción automática en 66 pares de lenguas europeas.

La relevancia de este adaptador reside en su estrategia de colocación arquitectónica. Según la model card, se basa en un estudio empírico propio sobre reactividad de componentes y N-gram PLE, y aplica LoRA únicamente en atención QSA (10 capas), en el experto compartido (40 capas), en el router MoE y en una compuerta PLE de capa 1 con convolución dilatada. Las 30 capas de Linear Gated DeltaNet y la tabla N-gram de 20,5B parámetros permanecen congeladas.

El entrenamiento se realizó íntegramente en BF16 sobre 38.400 ejemplos balanceados de los datasets públicos EuroGEC-Real-12L v4.5 y EuroMT-Clean-12L v3.0, con licencia Apache 2.0. El adaptador está pensado para servir con SGLang tras `merge_and_unload()`, manteniendo compatibilidad con el serving PLE anclado al host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT sobre Qwen4-35B-A3B (MoE híbrido con atención QSA, Linear Gated DeltaNet y tabla N-gram PLE) |
| Parametros totales | 50.868.224 parámetros entrenables en el adaptador (modelo base: 35B) |
| Parametros activos | 3B en el modelo base (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en BF16 puro) |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk (12 idiomas europeos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un transformer MoE con 35B parámetros totales y 3B activos que combina atención QSA, 30 capas de Linear Gated DeltaNet y una tabla N-gram PLE de 20,5B parámetros residente en CPU. La intervención del adaptador se limita a cuatro componentes: LoRA de atención QSA en 10 capas con learning rate `1.5e-4`, LoRA en el experto compartido siempre activo en 40 capas con `1.5e-4`, router MoE con learning rate bajo `2e-5`, y una compuerta PLE de capa 1 con convolución dilatada a `5e-5`. Las capas DeltaNet y la tabla N-gram permanecen completamente congeladas, de modo que, según el autor, se preserva el flujo 0 sellado (`0.0006`) y el flujo 2 sin secuestrar (`0.0150`), mientras se eleva el flujo léxico nativo (de `0.0448` a `0.0505`).

El entrenamiento se realizó en BF16 puro (70,08 GB de backbone en GPU más la tabla N-gram de 20,5B en CPU) durante 1.200 pasos con batch 32, alcanzando 38.400 ejemplos balanceados. La mezcla y semilla (42) son idénticas a las del adaptador EuroPolyglot-LoRA, y los datos provienen exclusivamente de los splits `train` públicos de EuroGEC-Real-12L v4.5 y EuroMT-Clean-12L v3.0. El adaptador usa `modules_to_save` de PEFT para la compuerta PLE de capa 1 y las compuertas del router MoE, manteniendo la tabla N-gram intacta y permitiendo exportar un checkpoint autónomo tras `merge_and_unload()` compatible con SGLang.

## Capacidades

- Corrección gramatical multilingüe (GEC) en 12 idiomas europeos con salida de texto corregido y tasa de sobreedición controlada.
- Generación de JSON explicado para tareas de GEC, con puntuación de validez JSON y F0.5 del texto corregido.
- Traducción automática en 66 pares de lenguas europeas (132 pares dirigidos), incluyendo pares no ingleses X↔Y y pares en↔X.
- Generación de texto general heredada del modelo base Qwen4-35B-A3B.
- Razonamiento verificable en matemáticas, lógica y código Python/SQL (retención del 95,0% frente al base).
- Compatibilidad con tool calling y function calling heredada del modelo base (no documentada explícitamente en la model card).
- Soporte multilingüe nativo para checo, alemán, griego, inglés, español, francés, italiano, neerlandés, polaco, portugués, sueco y ucraniano.
- Modo de decodificación greedy con `enable_thinking=False` para evaluación reproducible.

## Casos de uso

- Corrección gramatical en producción editorial: el adaptador puede integrarse en pipelines de revisión de textos en 12 lenguas europeas, con una F0.5 media de 0,7201 y una tasa de sobreedición del 7,2%, adecuada para flujos donde no se desea reescribir texto ya correcto.
- Traducción automática intraeuropea: para pares como checo→polaco, sueco→finés o ucraniano→rumano, el adaptador ofrece 62,50 chrF++ en 66 pares, con mejoras de +4,93 al traducir hacia ucraniano y +5,24 hacia sueco, útil en plataformas de localización que cubren mercados de la UE.
- Generación de JSON estructurado para GEC: con un 93,3% de validez JSON y F0.5 de 0,6977 en el split explicado, encaja en APIs que devuelven correcciones con metadatos para sistemas de gestión documental.
- Servicio de traducción con SGLang: tras `merge_and_unload()`, el checkpoint resultante es compatible con serving PLE anclado al host, lo que permite desplegar el modelo con la tabla N-gram en CPU y el backbone en GPU para optimizar costes.
- Asistente de escritura multilingüe en herramientas ofimáticas: el adaptador puede corregir y traducir simultáneamente en 12 idiomas, con una retención del 95% en capacidades generales que evita degradar el razonamiento matemático o de código del modelo base.
- Evaluación de calidad lingüística en corpus europeos: los splits públicos de EuroGEC-Real-12L y EuroMT-Clean-12L permiten reproducir los benchmarks y usar el adaptador como referencia en estudios comparativos de GEC y MT.
- Preprocesado de datos multilingües para entrenamiento: el adaptador puede normalizar y traducir corpus en 12 lenguas antes de alimentar pipelines de preentrenamiento o fine-tuning posteriores.

## Benchmarks y rendimiento

| Modelo | Tamano adaptador | EuroGEC 12L F0.5 (OE) | JSON explicado valido · F0.5 (OE) | EuroMT 66 pares chrF++ (X↔Y / EN↔X) | Retencion |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (base congelado) | — | 0,4276 (37,2%) | 73,3% · 0,4910 (22,2%) | 60,76 (59,85 / 65,49) | 72,5% |
| EuroGEC-QSA (P0) | 7,38 MB | 0,6975 (8,9%) | 91,7% · 0,7382 (2,8%) | 61,14 (60,04 / 66,88) | 97,5% |
| **EuroPolyglot-QSA-Shared-PLE (P1)** | 97,02 MB | **0,7201** (7,2%) | 93,3% · **0,6977** (5,6%) | **62,50** (61,22 / 69,21) | 95,0% |
| EuroPolyglot-LoRA (P2) | 41,19 MB | 0,7224 (6,7%) | 95,0% · 0,7106 (5,6%) | 62,27 (61,21 / 67,85) | 95,0% |

Desglose por idioma (GEC F0.5 y MT hacia el idioma, adaptador frente a base):

| Idioma | GEC base F0.5 (OE) | GEC ajustado F0.5 (OE) | Delta GEC | MT base chrF++ | MT ajustado chrF++ |
|---|---:|---:|---:|---:|---:|
| cs | 0,6144 (26,7%) | **0,8152** (6,7%) | +0,2008 | 58,47 | **56,00** (-2,47) |
| de | 0,4234 (13,3%) | **0,6250** (6,7%) | +0,2016 | 61,87 | **62,34** (+0,47) |
| el | 0,3307 (60,0%) | **0,6204** (20,0%) | +0,2897 | 52,08 | **55,48** (+3,40) |
| en | 0,5381 (20,0%) | **0,7480** (6,7%) | +0,2099 | 64,74 | **66,40** (+1,66) |
| es | 0,4375 (60,0%) | **0,7500** (20,0%) | +0,3125 | 66,64 | **67,77** (+1,13) |
| fr | 0,3975 (26,7%) | **0,8537** (0,0%) | +0,4562 | 67,55 | **67,10** (-0,45) |
| it | 0,5000 (26,7%) | **0,8735** (0,0%) | +0,3735 | 65,40 | **68,55** (+3,15) |
| nl | 0,3716 (40,0%) | **0,5952** (0,0%) | +0,2236 | 53,87 | **55,33** (+1,46) |
| pl | 0,4502 (40,0%) | **0,6870** (6,7%) | +0,2368 | 55,40 | **56,87** (+1,47) |
| pt | 0,3795 (46,7%) | **0,8500** (0,0%) | +0,4705 | 62,48 | **64,85** (+2,37) |
| sv | 0,4381 (26,7%) | **0,6579** (13,3%) | +0,2198 | 59,11 | **63,83** (+4,72) |
| uk | 0,2381 (60,0%) | **0,4396** (6,7%) | +0,2015 | 60,74 | **65,67** (+4,93) |

## Requisitos de hardware

- El adaptador en sí ocupa 97,02 MB, pero requiere cargar el modelo base Qwen4-35B-A3B completo (35B parámetros totales, 3B activos) en BF16, lo que implica aproximadamente 70 GB de VRAM para el backbone de texto, según indica la model card.
- La tabla N-gram PLE de 20,5B parámetros (20,5B) reside en CPU de forma nativa, por lo que el requisito de memoria del sistema es elevado además de la VRAM.
- GPU recomendadas: no disponible de forma explícita; por el tamaño del backbone en BF16 se requiere hardware de clase A100 80GB, H100 80GB o similar. No cabe en GPU de consumo (RTX 4090, 24 GB) sin cuantización, y la model card no documenta cuantizaciones.
- Opciones de despliegue: `transformers` con `Qwen4MoeForConditionalGeneration` y `peft`, con `attn_implementation="sdpa"` y `device_map="auto"`; tras `merge_and_unload()`, compatible con serving PLE anclado al host en SGLang.
- Dependencias: `pip install git+https://github.com/huggingface/transformers.git peft tiktoken xgrammar`, con `peft>=0.15` para round-trip bit-equivalente verificado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros adaptador | Enfoque | EuroGEC F0.5 | EuroMT chrF++ | Licencia |
|---|---:|---|---:|---:|---|
| **EuroPolyglot-QSA-Shared-PLE** | 97,02 MB | GEC + MT 12 idiomas, PLE + QSA + Shared Expert | 0,7201 | 62,50 | Apache 2.0 |
| EuroGEC-QSA (P0) | 7,38 MB | Solo GEC, QSA | 0,6975 | 61,14 | Apache 2.0 |
| EuroPolyglot-LoRA (P2) | 41,19 MB | GEC + MT, LoRA estándar | 0,7224 | 62,27 | Apache 2.0 |

Frente al adaptador P0 (solo GEC), este modelo añade traducción en 66 pares a costa de un mayor tamaño (97 MB frente a 7,38 MB) y una ligera mejora en GEC. Frente al adaptador P2 (LoRA estándar), ofrece mejor MT (62,50 frente a 62,27 chrF++) y mayor validez JSON explicada (93,3% frente a 95,0% de P2, aunque con F0.5 ligeramente inferior), con un coste de almacenamiento más del doble. No se dispone de comparativas con adaptadores de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: requiere cargar el modelo base Qwen4-35B-A3B y la tabla N-gram PLE de 20,5B parámetros, con un coste de memoria y despliegue muy elevado.
- La tabla N-gram PLE y las 30 capas DeltaNet están congeladas; el adaptador no modifica esas rutas y cualquier limitación del base en esos componentes persiste.
- El rendimiento en traducción hacia checo empeora respecto al base (-2,47 chrF++), lo que desaconseja su uso para ese par en producción sin validación adicional.
- La tasa de sobreedición en GEC es del 7,2% global, con picos del 20,0% en griego y español, lo que puede reescribir texto ya correcto en esos idiomas.
- El ucraniano mantiene una F0.5 de GEC baja (0,4396) pese a la mejora, por lo que la calidad en ese idioma es inferior al resto.
- Los benchmarks se han evaluado con decodificación greedy y `enable_thinking=False`; el comportamiento con otras estrategias de decodificación no está documentado.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones de contexto en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener condiciones propias que deben verificarse por separado.
- El adaptador fue creado en diciembre de 2026 y no registra descargas ni valoraciones, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/RheinIndustries
- Dataset EuroGEC-Real-12L: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset EuroMT-Clean-12L: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
- Repositorio de transformers (instalación desde git): https://github.com/huggingface/transformers
- Estudio de reactividad N-gram PLE y colocación de componentes: https://huggingface.co/RheinIndustries (referenciado en la model card, sin URL directa disponible)
