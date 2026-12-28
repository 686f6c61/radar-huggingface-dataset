# WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v8-EidoCal-QAD

## Resumen

NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v8-EidoCal-QAD es una cuantización de precisión muy baja (1,73 bits por peso) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un transformer híbrido MoE de 95,2B parámetros totales y 6,7B activos. La cuantización la ha realizado el usuario WynnD mediante la librería exllamav3, empleando la técnica propietaria EidoCal-PTQ v1.1.0 combinada con QAD (quantization-aware distillation) sobre un corpus multilingüe y de 17 dominios.

El interés de esta ficha radica en que demuestra que un modelo MoE de casi 100B parámetros puede comprimirse hasta 1,73 bpw manteniendo una calidad medible frente al profesor original, con un objetivo explícito de despliegue en una única GPU RTX 3090 de 24 GB (configuración `tp1-3090`). El modelo conserva la naturaleza multimodal (image-text-to-text) y conversacional del base, y soporta diez idiomas: inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso y chino.

La relevancia actual es doble: por un lado, valida una metodología de cuantización agresiva con calibración por dominios y destilación; por otro, ofrece una vía práctica para servir modelos de escala 100B en hardware de consumo, algo tradicionalmente reservado a clústeres con A100/H100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (basado en mistralai/NemoChonk-Nano-95B-A7B-Preview) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | no disponible (el model card menciona pruebas a 8K y un ítem alcanzó el tope de 131.072 tokens) |
| Tipos de cuantizacion | EXL3 (exllamav3), 1,73 bpw en expertos enrutados (3 niveles: 1,50/1,75/2,00 bpw), 5,0 bpw en backbone denso y lm_head, 16,0 bpw BF16 en embeddings |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido con mezcla de expertos (MoE) de 95,2B parámetros totales y 6,7B activos, derivado de la familia Mistral 5. La cuantización se ha realizado con exllamav3 aplicando una estrategia de tres niveles de bitrate en los expertos enrutados (1,50, 1,75 y 2,00 bpw, con ponderación `prob^0.30`) más una técnica de "dead-pair zeroing" sin pérdida que bloquea 1.272.835 canales muertos. El backbone denso (312 capas lineales) y la cabeza `lm_head` se mantienen a 5,0 bpw, y los embeddings de tokens a 16,0 bpw en BF16 (1,50 GiB en RAM de host, 0,00 GiB de VRAM).

El proceso de cuantización combina dos fases: primero una calibración PTQ con el dataset eidonix/eidocal-ptq v1.1.0 (`mix_E_tok_uniform_55_20_25`, 993 filas desempaquetadas, 1.026.713 tokens activos, todas con BOS en posición 0 y trazas on-policy frescas de NemoChonk), y después una fase QAD sobre un corpus de 17 dominios y multilingüe sin ShareAlike (10% ciencia PhD, 18% SWE, 24% agentes/tool-use, 8% multilingüe EU/ZH/JA, 9% matemáticas, 10% Python/C++, 5% contexto largo, 4% prosa de pretraining, 2% legal, 2% seguridad). Se emplearon 316 pasos y 21M tokens de presupuesto QAD, idénticos a la versión V7 para aislar el efecto de la nueva calibración. El model card menciona también una cabeza especulativa MTP-3 (multi-token prediction) para decodificación especulativa, aunque el texto disponible se corta antes de detallar sus parámetros.

## Capacidades

- Generación de texto conversacional multi-turno en diez idiomas.
- Razonamiento científico y matemático, con énfasis declarado en física, química y biología (dominios GPQA).
- Capacidades multimodales de imagen-texto-a-texto (pipeline declarado `image-text-to-text`).
- Soporte de agentes y tool-use: el corpus QAD dedica un 24% a escenarios agénticos y de llamada a herramientas.
- Razonamiento multi-paso y contexto largo (se han evaluado ventanas de 8K y un caso alcanzó 131.072 tokens).
- Decodificación especulativa mediante cabeza MTP-3, con una tasa media de aceptación de 1,6353 tokens en la evaluación de 198 ítems.
- Generación de código (Python/C++ representan un 10% del corpus QAD; SWE un 18%).

## Casos de uso

- Atención al cliente multilingüe: el modelo cubre diez idiomas y mantiene conversaciones multi-turno; su tamaño activo de 6,7B permite latencias razonables en una sola RTX 3090, lo que lo hace viable para despliegues on-premise con datos sensibles.
- Asistente de investigación científica: el QAD refuerza dominios de física, química y biología (física alcanza 97,7% en GPQA Diamond según el model card), por lo que es adecuado para preguntas técnicas de posgrado con razonamiento multi-paso.
- Agente de desarrollo de software: el 18% del corpus QAD es SWE y el 24% agentic/tool-use; el modelo puede integrarse en pipelines que requieran llamada a herramientas y edición de código en Python y C++.
- Análisis de documentos legales: el 2% del corpus QAD es legal y el modelo soporta contexto largo, útil para resúmenes y extracción de cláusulas en contratos.
- Sistemas de visión-lenguaje: al conservar la capacidad image-text-to-text del base, puede emplearse en descripción de imágenes, VQA o extracción de información de capturas y documentos escaneados.
- Despliegue en estaciones de trabajo con una RTX 3090: el formato EXL3 a 1,73 bpw y la configuración `tp1-3090` están diseñados explícitamente para caber en 24 GB de VRAM, permitiendo inferencia local de un modelo de escala 100B sin clúster.
- Evaluación y benchmarking de cuantizaciones: el model card publica KLD FP64 frente al profesor y tasas de aceptación MTP, lo que lo convierte en referencia para comparar metodologías PTQ/QAD.

## Benchmarks y rendimiento

| Benchmark | Resultado V8 | Referencia V7 | Referencia V5 |
|---|---|---|---|
| GPQA Diamond Assistant KLD (FP64, 24 ítems) | 0,05855 nats | 0,06611 nats | 0,07814 nats |
| GPQA Diamond precisión (198 ítems, RTX 3090, C=2) | 175/198 (88,38%) | 175/198 | 180/198 |
| GPQA Física KLD | 0,03477 | 0,05077 (aprox.) | 0,05852 (aprox.) |
| GPQA Física precisión | 97,7% (84/86) | 95,3% (82/86) | 94,2% (81/86) |
| GPQA Química precisión | 83,9% (78/93) | no disponible | no disponible |
| GPQA Biología precisión | 68,4% (13/19) | no disponible | no disponible |
| Aceptación media MTP-3 (198 ítems) | 1,6353 | 1,6334 | no disponible |
| KLD 8K contexto largo, 4 dominios (Assistant) | 0,03147 nats | no disponible | 0,03549 nats |
| KLD 8K All (prosa) | 0,17354 | 0,12868 | no disponible |

Nota estadística del model card: la comparación pareada McNemar entre V8 y V5 da p = 0,3323, y entre V8 y V7 da p = 1,0000, lo que indica que las diferencias de precisión en 198 ítems están dentro de la varianza estadística de una sola ejecución; la mejora robusta se observa en KLD FP64 frente al profesor.

## Requisitos de hardware

- VRAM estimada: el model card declara compatibilidad con `tp1-3090` y `24gb`; el repositorio ocupa 26,4 GB, de los cuales 1,50 GiB de embeddings BF16 se mapean en RAM de host (0,00 GiB de VRAM). El resto de pesos cuantizados a 1,73 bpw en expertos y 5,0 bpw en backbone debe caber en 24 GB de VRAM.
- GPU recomendadas: RTX 3090 (24 GB) como objetivo principal declarado; también cabe en GPUs con 24 GB o más (RTX 4090, A5000, A6000). No se documentan requisitos para A100/H100, pero el modelo puede ejecutarse en ellas con margen amplio.
- Cabe en GPU de consumo: sí, específicamente en RTX 3090 con la configuración `ga102-tp1` (Flare core firmado con Ed25519).
- Opciones de despliegue: exllamav3 (librería nativa del formato), con el Flare core preconstruido para `ga102-tp1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles de forma directa; el model card reporta una media de 7.129 tokens por ítem en GPQA Diamond (un 12,5% menos que V7) y una tasa de aceptación MTP-3 de 1,6353 tokens, lo que sugiere mejora en eficiencia de decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Bitrate | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v8-EidoCal-QAD | 95,2B / 6,7B | no disponible | 1,73 bpw (EXL3) | mistral-5-ecosystem-open-weight-license | Hugging Face (WynnD) |
| NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v7-QAD | 95,2B / 6,7B | no disponible | 1,73 bpw (EXL3) | mistral-5-ecosystem-open-weight-license | Hugging Face (WynnD) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base, MXFP4) | 95,2B / 6,7B | no disponible | MXFP4 nativo | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF | 95,2B / 6,7B | no disponible | MXFP4 | no disponible | Hugging Face (mrfakename) |

La comparativa relevante es interna a la serie: V8 mejora KLD en GPQA Diamond frente a V7 y V5, empeora en prosa a 8K (0,17354 vs 0,12868 en V7) por la reasignación del presupuesto QAD hacia ciencia, multilingüe, SWE, legal y tool-use. No se dispone de comparación con modelos de otras familias (p. ej. Llama o Qwen) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 1,73 bpw introduce degradación medible: la KLD de prosa a 8K empeora un 34,9% frente a V7 (0,17354 vs 0,12868) y la KLD de código asciende a 0,02475 frente a 0,01850 en V7.
- El model card reconoce un tradeoff de amplitud: V8 sacrifica calidad en prosa de pretraining (reducida del 15% al 4% en el corpus QAD) y en rollouts tipo DeepSeek-T1 (0% en V8) para reforzar dominios científicos y multilingües.
- La precisión en GPQA Diamond (88,38%) no es estadísticamente distinguible de V5 (90,91%) ni de V7 (88,38%) con 198 ítems (p = 0,3323 y p = 1,0000 respectivamente); las conclusiones sobre mejora deben apoyarse en KLD, no en precisión.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y no se detallan aquí sus restricciones comerciales; debe consultarse el archivo LICENSE.md del repositorio antes de uso en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parámetros no está verificado por la plataforma; el tamaño de pesos y la VRAM real deben validarse en el entorno de despliegue.
- El formato EXL3 requiere exllamav3; no hay confirmación de compatibilidad con vLLM, llama.cpp u otros motores, lo que limita la portabilidad.
- Riesgo de alucinación no cuantificado en la información disponible; como en cualquier modelo de 95B cuantizado agresivamente, se recomienda validación humana en dominios legales y científicos.
- El contexto máximo efectivo no está declarado; aunque se menciona un tope de 131.072 tokens en una evaluación, no se confirma como ventana soportada oficialmente.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v8-EidoCal-QAD
- Hugging Face (modelo base): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Hugging Face (Flare core RTX 3090): https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v8-EidoCal-QAD-FLARE-ga102
- Hugging Face (versión V7): https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v7-QAD
- Hugging Face (dataset de calibración): https://huggingface.co/datasets/eidonix/eidocal-ptq
- Hugging Face (fuente del profesor MXFP4): https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
- Archivo de telemetría QAD: https://qad.wynndrahorad.com/nemochonk-v8/
- Licencia: LICENSE.md en el repositorio del modelo
