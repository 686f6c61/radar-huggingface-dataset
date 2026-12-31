# yusuf1789/gemma-4-E4B-tr-tool-grpo-GGUF

## Resumen

Gemma 4 E4B TR-Tool GRPO en formato GGUF es una cuantizacion del modelo ajustado por yusuf1789 sobre la base `google/gemma-4-E4B-it` de Google. Se trata de un modelo orientado a generacion de texto bilingue turco-ingles, especializado en tool calling y function calling, que ha pasado por un pipeline de post-entrenamiento en dos fases: primero DPO y despues GRPO con recompensas verificables (RLVR) sobre el dataset `nvidia/Nemotron-RL-instruction_following`. El resultado es un modelo de aproximadamente 7.460 millones de parametros en pesos completos que mejora el seguimiento estricto de instrucciones frente a su version DPO y frente a modelos comparables de 4B como Qwen3.5-4B y NVIDIA-Nemotron-3-Nano-4B.

La relevancia actual radica en dos factores. Por un lado, el modelo demuestra que el RLVR aplicado con cuidado (con una divergencia KL de aproximadamente 0,0005 respecto al modelo base, es decir, sin olvido apreciable) puede mejorar el cumplimiento de instrucciones y el uso de herramientas en un modelo de tamano medio sin degradar el conocimiento general. Por otro lado, la publicacion en cuatro cuantizaciones GGUF (Q8_0, Q6_K, Q5_K_M y Q4_K_M) permite desplegarlo en GPUs de consumo de 8 a 12 GB de VRAM con `llama.cpp`, lo que lo hace accesible para entornos locales y de borde.

El modelo esta pensado para desarrolladores que necesitan un asistente conversacional en turco e ingles con capacidad de invocar funciones dentro de pipelines de agentes, y para investigadores interesados en aplicar tecnicas de RL verificable a modelos de 7B o menos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 E4B (arquitectura exacta no detallada en la model card) |
| Parametros totales | 7.463.013.674 (pesos completos, metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 128K segun la tabla de cuantizaciones (16K–64K recomendado; 64K–128K con Q5_K_M) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Gemma License (`gemma`) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo deriva de `google/gemma-4-E4B-it` y hereda su arquitectura transformer con soporte de canal de razonamiento (thinking). Sobre esa base se aplico un post-entrenamiento en dos etapas: primero un ajuste DPO que dio lugar a `yusuf1789/gemma-4-E4B-tr-tool-dpo`, y posteriormente un ajuste GRPO con recompensas verificables (RLVR) sobre `nvidia/Nemotron-RL-instruction_following`. El resultado final es `yusuf1789/gemma-4-E4B-tr-tool-grpo`, del cual se han generado las cuantizaciones GGUF mediante `llama.cpp` a partir de los pesos BF16 fusionados.

El detalle tecnico mas destacable es la combinacion de RLVR con una divergencia KL muy baja (aproximadamente 0,0005) respecto al modelo de partida, lo que segun el autor permite ganar 4,99 puntos en IFEval Prompt Strict sin olvido apreciable. El modelo conserva el canal de razonamiento de Gemma 4, algo que hay que tener en cuenta al desplegarlo: en `llama.cpp` conviene activar `--jinja` para separar correctamente `reasoning_content` de `content`, y no pasar `--reasoning-budget 0`, porque trunca el canal de pensamiento y filtra texto crudo de tipo "Thinking Process:" en el contenido. No se detalla en la model card la composicion exacta del dataset de entrenamiento, el numero de tokens ni los hiperparametros de DPO o GRPO.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Tool calling y function calling, evaluado en BFCL v3 con un 84,33% de media (resultado del modelo DPO base que el autor toma como referencia y que el GRPO debe igualar o superar; la ejecucion completa en Q8_0 estaba pendiente en el momento de la publicacion).
- Seguimiento estricto de instrucciones con resultados verificados en IFEval (83,73% prompt strict, 88,25% inst strict).
- Razonamiento con canal de pensamiento (thinking) de Gemma 4, que puede activarse o desactivarse (en el control no-think obtiene 57,00% en Global-MMLU turco).
- Capacidades multilingues limitadas a turco e ingles segun los metadatos.
- Uso en agentes y razonamiento multi-paso a traves del soporte de function calling y del canal de pensamiento.
- Compatible con el ecosistema `llama.cpp`, `endpoints_compatible` y etiquetas de conversacion.

## Casos de uso

- Atencion al cliente en turco: el modelo puede sostener conversaciones multi-turno con ventanas de 16K a 64K tokens y, mediante function calling, consultar sistemas de pedidos o devoluciones sin salir del idioma turco.
- Agentes de automatizacion de tareas internas: al soportar tool calling y tener un alto cumplimiento de instrucciones estrictas (IFEval 83,73%), es adecuado para flujos donde el asistente debe elegir herramientas y respetar formatos de salida rigidos.
- Asistentes de desarrollo en local: desplegado con `llama-server` en una RTX 3060 de 12 GB con Q8_0, puede generar codigo, explicar errores y llamar a herramientas de busqueda o ejecucion en entornos de desarrollo.
- Traduccion y soporte bilingue turco-ingles: util para equipos que operan en ambos idiomas y necesitan un asistente que no mezcle idiomas ni incumpla formatos.
- Procesamiento de formularios y extraccion estructurada: el modelo puede recibir texto libre y devolver JSON con campos concretos gracias al ajuste en instrucciones estrictas, valido para pipelines de extraccion de datos.
- Evaluacion de tecnicas de RLVR: investigadores que quieran reproducir el pipeline GRPO sobre modelos de 4B-7B pueden usar este modelo y sus cuantizaciones como referencia y punto de partida.
- Despliegue en el borde con recursos limitados: la cuantizacion Q4_K_M (5,30 GB) cabe en GPUs de 8 GB, lo que permite asistentes offline en estaciones de trabajo locales.

## Benchmarks y rendimiento

| Benchmark | TR-Tool GRPO (este modelo) | TR-Tool DPO (base) | Gemma 4 E4B-it (Google) | Qwen3.5-4B (non-thinking) | NVIDIA-Nemotron-3-Nano-4B |
|---|---:|---:|---:|---:|---:|
| IFEval Prompt Strict (541) | 83,73% | 78,74% | 77,63% | 80,59% | 72,09% |
| IFEval Inst Strict (834) | 88,25% | 84,29% | 83,57% | 86,09% | 71,82% |
| Global-MMLU (tr, 300) — control no-think | 57,00% (171/300) | 57,33% (172/300) | — | 55,33% | 44,67% |
| Global-MMLU (tr, 300) — Q8_0 thinking | Pendiente ejecucion completa | 75,33% | 72,67% | — | — |
| BFCL v3 Avg (300) | Pendiente ejecucion completa | 84,33% | 84,33% | 79,00% | N/A |

No se han publicado en la informacion disponible resultados de benchmarks de codigo o matematicas (HumanEval, GSM8K o similares).

## Requisitos de hardware

- VRAM estimada segun cuantizacion (contexto de 16K a 64K): Q8_0 7,95 GB (12 GB de VRAM recomendados, por ejemplo RTX 3060 de 12 GB); Q6_K 6,17 GB (8-12 GB); Q5_K_M 5,72 GB (8 GB, o 12 GB con contexto de 64K-128K); Q4_K_M 5,30 GB (8 GB o despliegue rapido en el borde).
- GPU recomendadas: RTX 3060 de 12 GB para Q8_0, GPUs de 8 GB para Q6_K y Q5_K_M, y GPUs de 8 GB o inferiores para Q4_K_M. No se indican modelos de datacenter (A100, H100) en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas de 8 a 12 GB de VRAM.
- Opciones de despliegue: `llama.cpp` (`llama-server`), con parametros recomendados `-c 16384 -ngl 99 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja`. Compatible con Ollama por el formato GGUF; no se mencionan vLLM ni TGI en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento clave |
|---|---|---:|---|---|
| Gemma 4 E4B TR-Tool GRPO (este modelo) | 7,46B | hasta 128K | Gemma | IFEval Prompt 83,73% / Inst 88,25% |
| Gemma 4 E4B-it (Google) | No disponible | No disponible | Gemma | IFEval Prompt 77,63% / Inst 83,57%; BFCL v3 84,33% |
| Qwen3.5-4B (non-thinking) | No disponible | No disponible | No disponible | IFEval Prompt 80,59% / Inst 86,09%; BFCL v3 79,00% |
| NVIDIA-Nemotron-3-Nano-4B | No disponible | No disponible | No disponible | IFEval Prompt 72,09% / Inst 71,82% |

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion publicada sobre sesgos en la model card; al derivar de Gemma 4 E4B-it, hereda los sesgos y politicas de seguridad del modelo de Google.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; el resultado de 57,00% en Global-MMLU turco en modo no-think indica un conocimiento moderado en turco, por lo que conviene usar el modo thinking o herramientas de recuperacion en tareas factuales.
- Limitaciones de contexto e idioma: solo soporta turco e ingles; no hay evaluacion en otros idiomas. El autor recomienda no pasar `--reasoning-budget 0` en `llama.cpp` porque trunca el canal de pensamiento y filtra texto crudo en la respuesta.
- Restricciones de licencia: se distribuye bajo Gemma License, que incluye una politica de uso prohibido y obligaciones de redistribucion; revisar los terminos antes de uso comercial.
- Caveats de produccion: los resultados completos de BFCL v3 y Global-MMLU en cuantizacion Q8_0 con thinking estaban pendientes en el momento de la publicacion; los benchmarks publicados corresponden mayoritariamente al modelo DPO base o al GRPO en modo control, no a todas las configuraciones.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-31; su validacion en comunidad es todavia incipiente.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/yusuf1789/gemma-4-E4B-tr-tool-grpo-GGUF
- Modelo base GRPO (no cuantizado): https://huggingface.co/yusuf1789/gemma-4-E4B-tr-tool-grpo
- Modelo DPO intermedio (referenciado en la model card): https://huggingface.co/yusuf1789/gemma-4-E4B-tr-tool-dpo
- Modelo original de Google (referencia): `google/gemma-4-E4B-it`
- Dataset de RLVR usado: https://huggingface.co/datasets/nvidia/Nemotron-RL-instruction_following
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
