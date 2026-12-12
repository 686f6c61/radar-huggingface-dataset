# venkatchm/qwen3-4b-toolcall-grpo-v2-ck100

## Resumen

qwen3-4b-toolcall-grpo-v2-ck100 es un ajuste fino de Qwen/Qwen3-4B-Instruct-2507 orientado especificamente a function calling y uso de herramientas. Lo desarrolla el usuario venkatchm en el contexto de la White Circle Halo Competition (diciembre de 2026), pista `ft-hf`, y se distribuye con licencia Apache-2.0. El modelo parte de la arquitectura transformer densa de Qwen3-4B (4.022.468.096 parametros segun los pesos en safetensors) y anade un post-entrenamiento en dos fases: LoRA SFT seguido de dos rondas de GRPO online contra una recompensa verificable de llamadas a herramienta de estilo BFCL.

El problema que aborda es concreto: hacer que un modelo de 4B sea fiable decidiendo cuando invocar una herramienta y cuando abstenerse, manteniendo ademas el rendimiento general del modelo base. El checkpoint publicado es el paso 100 de la segunda ronda de GRPO, descrito por el autor como el checkpoint equilibrado que recupera buena parte de la regresion en irrelevancia introducida por la primera ronda y mantiene el AST oficial de BFCL por encima del modelo base.

Es relevante para desarrolladores que necesitan un modelo pequeno, desplegable en hardware modesto, con salida de tool calls en formato JSON estilo Hermes y con un comportamiento de absteccion explicitamente entrenado. No esta evaluado en agentes multi-turno, por lo que su ambito real es el function calling de un solo turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (modelo fusionado completo, bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507. Sobre esa base se aplico un pipeline de post-entrenamiento en tres etapas documentado por el autor. Primero, un SFT v2 con LoRA sobre 12.077 filas, con un 13,8% de ejemplos sin llamada (no-call) y un 9% de datos generales auto-destilados para preservar capacidades fuera del tool calling. Despues, una primera ronda de GRPO sobre un pool filtrado por dificultad, 150 pasos, de la que el checkpoint 100 se publico como GRPO v1. Finalmente, una segunda ronda de GRPO sobre un pool con abundancia de casos de irrelevancia (`grpo_hard2`), 100 pasos, con beta 0,03, perdida DAPO, penalizaciones de -0,5 para `false_call` y `false_abstain`, y enmascaramiento de grupos degenerados. El checkpoint publicado es el paso 100 de esta segunda ronda.

La innovacion tecnica central es el uso de una recompensa verificable de llamadas a herramienta de estilo BFCL dentro de GRPO, combinada con penalizaciones simetricas que castigan tanto invocar una herramienta cuando no procede como abstenerse cuando si procedia. El enmascaramiento de grupos degenerados evita que grupos de muestras con recompensa identica aporten gradiente nulo o ruidoso. Los datos de entrenamiento provienen de ToolACE (Apache-2.0), Hermes function-calling v1 (Apache-2.0), Glaive function-calling v2 (Apache-2.0), xLAM-irrelevance 7.5k de MadeAgents (CC-BY-4.0) y prompts de UltraChat-200k (MIT). No se documenta el volumen total de tokens visto durante el entrenamiento.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla compatible con el modelo base.
- Function calling de un solo turno: las herramientas se pasan en el argumento `tools` de la plantilla de chat y el modelo emite tool calls en JSON dentro de etiquetas `<tool_call>` de estilo Hermes.
- Absteccion entrenada: el modelo ha sido ajustado explicitamente para no llamar a ninguna herramienta cuando ninguna encaja con la peticion.
- Razonamiento y matematicas basicas heredadas del modelo base, con rendimiento en GSM8K 5-shot flexible del 92,4% y MMLU zero-shot subset del 70,53%.
- Cumplimiento de instrucciones a nivel de prompt (IFEval prompt strict 81,33%).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta soporte de vision, audio, modo thinking explicito ni agentes multi-turno.

## Casos de uso

- Asistentes con integracion de APIs: el modelo recibe el esquema de herramientas en `tools` y devuelve la llamada estructurada en JSON, lo que permite conectarlo a funciones de negocio (consultas de estado, creacion de tickets, busqueda en catalogos) sin post-procesado complejo.
- Enrutadores de intencion con absteccion: gracias al entrenamiento con penalizacion `false_call`, es adecuado para decidir si una consulta de usuario debe resolverse con una herramienta o directamente con el propio modelo, reduciendo llamadas innecesarias a APIs de pago.
- Agentes de consulta de datos internos: con un esquema de herramientas bien definido, puede traducir preguntas en lenguaje natural a llamadas parametrizadas contra bases de datos o servicios REST, en flujos de un solo paso.
- Automatizacion de back office: extraccion de parametros de un correo o formulario y emision de la llamada correspondiente a un sistema de gestion, con la ventaja de que el modelo cabe en GPUs de consumo.
- Prototipado y evaluacion de pipelines de tool use: al ser un modelo de 4B con licencia Apache-2.0 y pesos safetensors, sirve como banco de pruebas barato para comparar estrategias de prompting de herramientas antes de escalar a modelos mayores.
- Despliegue en entornos con recursos limitados: su tamano permite servirlo en una sola GPU de 24 GB en bf16 o en configuraciones menores con cuantizacion, lo que facilita entornos de desarrollo, demos y pruebas de integracion continuas.
- Filtrado previo en sistemas RAG con herramientas: puede decidir si una pregunta requiere invocar un buscador externo o responderse con contexto ya disponible, actuando como primera capa de un pipeline mas grande.

## Benchmarks y rendimiento

Resultados oficiales publicados por el autor con bfcl-eval 2026.3.23, V4 `single_turn`, handler `Qwen/Qwen3-4B-Instruct-2507-FC`, una sola semilla por celda. El ruido entre ejecuciones de BFCL es de aproximadamente ±0,7 puntos en las divisiones AST grandes.

| Metrica | Base | SFT v2 | GRPO v1 ck100 | GRPO v2 ck50 | Este modelo (v2 ck100) |
|---|---|---|---|---|---|
| BFCL non-live AST | 87,90 | 87,17 | 88,60 | 87,29 | 88,56 |
| BFCL live AST | 76,61 | 75,94 | 78,76 | 75,72 | 77,72 |
| Irrelevancia (non-live) | 89,58 | 90,83 | 87,08 | 93,75 | 89,58 |
| Irrelevancia live | 81,22 | 76,47 | 73,19 | 84,50 | 79,52 |
| IFEval prompt strict | 83,18 | 81,70 | 81,15 | 81,70 | 81,33 |
| GSM8K 5-shot flexible (500) | 90,8 | 92,2 | 93,0 | 92,6 | 92,4 |
| MMLU zero-shot subset (570) | 71,58 | 70,88 | 70,70 | 70,35 | 70,53 |
| Held-out (264) exact / partial | 0,697 / 0,857 | 0,780 / 0,900 | 0,758 / 0,884 | 0,769 / 0,896 | 0,758 / 0,887 |

El autor repitio la medicion oficial de BFCL tres veces para el modelo base y para este modelo el 9 de diciembre de 2026, con media ± desviacion estandar sobre tres pasadas: la metrica de cabecera (media de AST non-live y live) pasa de 82,22 ± 0,09 a 82,95 ± 0,04 (+0,73); AST non-live de 87,85 a 88,25; AST live de 76,59 a 77,65; irrelevancia non-live de 89,03 a 89,58; irrelevancia live de 80,92 a 79,26 (−1,66); relevancia live de 87,50 a 81,25 (un item de 16). El checkpoint GRPO v2 ck50 fue descartado como candidato por sobre-abstencion, con AST oficial por debajo del base.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 8-9 GB solo para pesos, mas overhead de activaciones y cache KV; una GPU de 24 GB lo aloja con holgura y contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para servicio en bf16; RTX 3090 y GPUs de 24 GB como minimo comodo para desarrollo.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y modelos con 24 GB en bf16; en GPUs de 16 GB requeriria cuantizacion, aunque el autor no publica variantes GGUF ni cuantizadas.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el repo), y en principio vLLM o llama.cpp si se generan pesos compatibles, aunque no estan documentados por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-toolcall-grpo-v2-ck100 | 4,02B | no disponible | Function calling single-turn con absteccion entrenada | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | Modelo generalista de instrucciones | Apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507-FC | 4,02B | no disponible | Variante orientada a function calling usada como handler en las evaluaciones | Apache-2.0 | Hugging Face |

La comparacion cuantitativa disponible se limita al modelo base y a las etapas intermedias del propio pipeline (SFT v2, GRPO v1 ck100, GRPO v2 ck50), recogidas en la tabla de benchmarks. Frente al base, este checkpoint mejora el AST non-live (88,56 frente a 87,90) y el AST live (77,72 frente a 76,61), pero empeora en irrelevancia live (79,52 frente a 81,22), relevancia live, IFEval prompt strict y MMLU subset. No se dispone de comparaciones con otros modelos de 4B de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado solo para function calling de un solo turno; el autor indica explicitamente que no fue evaluado en agentes multi-turno.
- Regresion en irrelevancia live: 79,52 frente a 81,22 del base, y en relevancia live 81,25 frente a 87,50 (un item de 16), segun la medicion de tres pasadas.
- Ligeras perdidas en capacidades generales respecto al base: IFEval prompt strict 81,33 frente a 83,18 y MMLU subset 70,53 frente a 71,58.
- Riesgo de alucinacion en los argumentos de las llamadas a herramienta no cuantificado en la informacion disponible; el modelo puede generar parametros plausibles pero incorrectos.
- Sesgos conocidos: no documentados en la informacion proporcionada; al heredar el modelo base, arrastra los sesgos de sus datos de entrenamiento.
- Idiomas soportados no documentados; el ajuste se ha hecho sobre datasets mayoritariamente en ingles (ToolACE, Hermes, Glaive, xLAM, UltraChat), por lo que el rendimiento en castellano no esta verificado.
- Longitud de contexto no documentada en la ficha; conviene consultar la del modelo base antes de desplegar con prompts largos.
- Licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento incluyen xLAM-irrelevance 7.5k bajo CC-BY-4.0, lo que puede requerir atribucion adicional; conviene revisar la tarjeta del dataset.
- El modelo se publica como parte de una competicion con una unica semilla por celda de evaluacion; el ruido de BFCL (±0,7 puntos) hace que algunas diferencias frente al base no sean concluyentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/venkatchm/qwen3-4b-toolcall-grpo-v2-ck100
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Writeup del proyecto: https://huggingface.co/spaces/venkatchm/halo-toolrl-writeup
- Codigo y recetas: https://github.com/venkatchm/halo/tree/work (carpeta `toolrl-project/`)
- Dataset de entrenamiento: https://huggingface.co/datasets/venkatchm/halo-toolrl-data
- Framework Halo: https://github.com/whitecircle/halo
