# veau/GLM-5.4-FITQ2-2.82bpw

## Resumen

GLM-5.4-FITQ2-2.82bpw es una cuantizacion mixed-bit en formato FITQ 2.0 (trellis quantization) del modelo zai-org/GLM-5.4, un transformer MoE de tipo "Loop Transformer" de 754.000 millones de parametros. La publica el usuario veau en Hugging Face como adaptacion del modelo base de Zhipu AI, y su proposito es reducir el peso del modelo a 294,28 GB (274,07 GiB) para poder ejecutarlo en equipos heterogeneos de 5 tarjetas graficas (por ejemplo, 2x Tesla V100 de 32 GB + 3x NVIDIA A100 de 80 GB) mediante el motor de inferencia r80.

El modelo mantiene exactos los 666 tensores densos (atencion, indexer, MLP de las capas L0-L2, expertos compartidos y lm_head) y el vision tower (878 tensores byte a byte identicos al original), cuantizando solo los expertos MoE con un presupuesto medio de 2,82 bits por peso (bpw). Es relevante ahora por ser una de las primeras cuantizaciones publicadas de GLM-5.4 con verificacion de integridad completa y metricas de calidad medidas frente al modelo original, ademas de soportar contextos de hasta 524K tokens con HiCache en RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer MoE (familia glm_loop), con vision tower |
| Parametros totales | 83.422.465.598 (pesos del Hub); el modelo base GLM-5.4 se describe como 754B en la model card |
| Parametros activos | no disponible |
| Longitud de contexto | 524K tokens medidos en el servidor r80 (310K de KV en tarjeta + HiCache en CPU RAM) |
| Tipos de cuantizacion | FITQ 2.0 mixed-bit: 2,82 bpw de media (fq2 2,00 bpw, fq2p5 2,50 bpw, fq3 3,00 bpw, fq3p5 3,50 bpw, fq4 4,00 bpw); activaciones A8 dinamicas por bloques de 128; densos y lm_head exactos |
| Idiomas soportados | no disponible |
| Licencia | glm-5.4 (licencia de tipo "other" heredada del modelo base, archivo LICENSE incluido) |
| Formato de pesos | safetensors (un solo shard model.safetensors, 294,28 GB / 274,07 GiB); requiere motor compatible FITQ 2.0 como r80 |

## Arquitectura y entrenamiento

Este repositorio no entrena el modelo: redistribuye GLM-5.4 (revision e123c583d8cea643b7fec941d9b4b925a4ca4c2b) cuantizado. La arquitectura es un Loop Transformer MoE con 75 capas MoE y 38.400 matrices de expertos, mas un vision tower multimodal (pipeline image-text-to-text). Los detalles de entrenamiento del modelo base (tokens, dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica es el esquema FITQ 2.0 de Morrowmake: asignacion de bits por sensibilidad usando QBG en bucle y una importancia hibrida de Fisher con beta = 0,8, codificacion de down_proj con H_out compartido a dos caras y retencion exacta de capas densas y cabeza de salida. Los 666 lineales densos se reconstruyen desde el MXFP8 publicado sin cuantizar, y el vision tower se copia tal cual. La distribucion de codigos es fq2 en el 11,2% de las matrices, fq2p5 en el 35,0%, fq3 en el 35,0%, fq3p5 en el 15,6% y fq4 en el 3,2%. Soporta tensor parallelism nativo TP=1, 2, 3 (no uniforme), 4, 8 y 16.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (el servidor de prueba uso --thinking high).
- Generacion de codigo, con resultados medidos en HumanEval y Aider Polyglot.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text) gracias al vision tower intacto.
- Contexto largo de hasta 524K tokens con KV en tarjeta y HiCache en CPU RAM.
- Decodificacion especulativa compatible con el drafter Inferact/GLM-5.4-DFlash2.
- Uso conversacional multi-turno.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Idiomas: no disponibles en los metadatos.

## Casos de uso

- Autocompletado y generacion de codigo en produccion: el modelo alcanza un 98,2% en HumanEval (161/164) en modo greedy y un 91,2% en Aider Polyglot con thinking alto, lo que permite integrarlo en asistentes IDE o revisiones automatizadas de codigo.
- Razonamiento sobre repositorios completos: con 524K tokens de contexto reales, se pueden cargar varios modulos o el diff completo de una PR para tareas de refactorizacion y analisis de impacto.
- Agentes de programacion multi-paso: la combinacion de thinking alto y decodificacion especulativa mantiene un throughput de 130-151 tok/s en tareas de codigo y razonamiento, suficiente para bucles de agente con varias iteraciones.
- Procesamiento documental multimodal: el vision tower intacto permite clasificar y describir imagenes (capturas, diagramas, escaneos) en pipelines image-text-to-text.
- Búsqueda y sumarizacion sobre corpus largos: con HiCache en RAM es viable resumir libros o registros de 400K tokens; el prefill medido es de 2.400-2.973 tok/s en frio (400K tokens en 150 s).
- Despliegue en laboratorios con hardware mixto: disenado para equipos como 2x V100 32 GB + 3x A100 80 GB o 4x A100/H100 de 80 GB, una configuracion habitual en grupos de investigacion sin nodos H200 o B200.
- Generacion de codigo en entornos on-premise sin acceso a API: al ser un checkpoint local con licencia GLM-5.4, permite procesar datos sensibles sin salida a servicios externos.

## Benchmarks y rendimiento

Datos medidos por el autor comparando con la API FP8 de GLM-5.4 (Ornn, top-20 logprobs, 24 prompts / 1.886 tokens) y con los pesos originales de zai-org/GLM-5.4:

| Metrica | Resultado |
|---|---|
| KL divergencia global vs FP8 API | 0,0378-0,0398; top-1 = 96,5% |
| KL codigo (8 prompts HumanEval) | 0,0041; top-1 = 99,83% |
| KL tecnologia (8 prompts) | 0,0352; top-1 = 96,9% |
| KL prosa (8 prompts) | 0,0781; top-1 = 92,8% |
| NLL siguiente token vs pesos GLM-5.4 (16 textos, 8.061 tokens) | 1,097 frente a 1,091 nats (+0,006 nats); KL mediana 0,0046 |
| HumanEval (164 tareas, greedy) | 161/164 (98,2%) en 128 s (31.727 tokens de salida) |
| Aider Polyglot (34 ejercicios, thinking high, 584 tests ocultos) | 31/34 (91,2%) a 2 intentos; 577/584 tests superados (98,8%) |
| Throughput (1 usuario, T=1,0, top_p=0,95) | 147-151 tok/s en codigo; 130-147 tok/s en razonamiento; 75-84 tok/s en prosa; hasta 445 tok/s en copia de pasajes largos |
| Prefill en frio | 2.400-2.973 tok/s (400K tokens en 150 s) |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, GSM8K ni otras pruebas estandar, aparte de HumanEval y Aider Polyglot arriba indicados.

## Requisitos de hardware

- VRAM: el checkpoint ocupa 294,28 GB (274,07 GiB), por lo que la inferencia requiere aproximadamente 280-300 GB de VRAM total repartida.
- Configuraciones probadas: 2x Tesla V100 32 GB + 3x A100 80 GB (5 tarjetas, 304 GB) o 4x A100/H100 de 80 GB (320 GB).
- No cabe en GPU consumer individual (RTX 4090, etc.).
- Motor de inferencia: r80 (fork de 1CatRT, Apache-2.0), con perfil profiles/glm54-fitq2-2xv100-3xa100.conf. No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles.
- Tipo de GPU: requiere Ampere o Hopper para nodos de 4 tarjetas; ademas soporta V100 en configuraciones heterogeneas.
- Latencia y throughput medidos en el servidor de referencia: 130-151 tok/s por usuario en codigo y razonamiento; prefill de 400K tokens en 150 s.
- Para contextos de 524K necesita HiCache (KV en CPU RAM), lo que implica RAM adicional no cuantificada y inferencia adicional offline por parte del usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento medido |
|---|---|---|---|---|---|
| GLM-5.4-FITQ2-2.82bpw | 754B (base), 83.422 B en metadatos Hub | 524K | FITQ 2.0, 2,82 bpw | glm-5.4 (other) | HumanEval 98,2%; Aider 91,2% |
| zai-org/GLM-5.4 (original, MXFP8) | 754B | no disponible | MXFP8 | glm-5.4 | Referencia FP8; KL 0,0378-0,0398 frente a esta version |
| GLM-5.4 (API Ornn, FP8) | no disponible | no disponible | servida en FP8 | no disponible | Baseline de comparacion de KL |
| Otros modelos MoE cuantizados equivalentes | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: la model card no cita comparaciones con otros modelos de la misma categoria; solo frente al propio GLM-5.4 original.

## Limitaciones y advertencias

- Cuantizacion agresiva a 2,82 bpw: la prosa es claramente la peor metrica (KL 0,0781, top-1 92,8%) frente a codigo (top-1 99,83%); no se recomienda para tareas creativas o sensibles a matices estilisticos sin evaluacion adicional.
- Requiere un motor de inferencia especifico (r80 / 1CatRT); no hay soporte declarado en vLLM, llama.cpp, Ollama ni TGI, lo que limita su portabilidad.
- El vision tower esta intacto pero no se aportan benchmarks de capacidades de imagen; el pipeline image-text-to-text se hereda del base sin medicion independiente.
- Idiomas soportados no disponibles; no hay garantia documentada de comportamiento en castellano.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Licencia glm-5.4 de tipo "other": las condiciones comerciales estan en el archivo LICENSE del modelo base y hay que revisarlas antes de uso en produccion.
- Los metadatos del Hub muestran 83.422.465.598 parametros frente a los 754B citados en la model card; la ambiguedad se debe a la cuantizacion y a la forma de contar parametros, conviene verificar el peso real en disco (294,28 GB).
- El servidor de referencia usaba 5 tarjetas con una configuracion heterogenea no estandar; el rendimiento en otros entornos puede variar.
- Tamanos de checkpoint muy grandes (294 GB) implican costes de descarga, almacenamiento y despliegue elevados.

## Enlaces

- Repositorio del modelo: https://huggingface.co/veau/GLM-5.4-FITQ2-2.82bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Licencia base: LICENSE en el repositorio (referencia en el README)
- Herramienta de cuantizacion FITQ: https://github.com/Morrowmake/fitq
- Motor de inferencia r80: https://github.com/mattbelli/r80
- Motor original 1CatRT: https://github.com/1CatAI/1CatRT
- Perfil de despliegue: https://github.com/mattbelli/r80/blob/main/profiles/glm54-fitq2-2xv100-3xa100.conf
- Drafter especulativo citado: Inferact/GLM-5.4-DFlash2 (sin URL directa en la informacion disponible)
