# webbrain-one/WebBrain-LingLoop-2-8B-A1.3B-GGUF

## Resumen

WebBrain-LingLoop-2-8B-A1.3B es un modelo MoE con vision integrada, desarrollado por webbrain-one como parte del proyecto WebBrain (un agente de navegador open source). Se trata de un modelo de 7,9 mil millones de parametros totales con solo 1,3 mil millones activos por token, construido sobre una arquitectura de transformer con bucles (looped transformer) y atencion hibrida, derivado de la familia Ling-3.0 de inclusionAI y del modelo de decision LingDT de antdigital-ai. Esta publicacion concreta es la version cuantizada en GGUF para llama.cpp.

La relevancia del modelo reside en su eficiencia en memoria para contexto largo: mantiene una ventana de 131.072 tokens en 7.496 MiB tras la carga con la cuantizacion Q4_K_M (4,52 GiB), y dos ventanas completas en 8.968 MiB. Incorpora ademas una "cabeza de decision" (decision head) que resuelve tareas de clasificacion en un solo paso forward con un 83,25 % de precision macro, y soporte nativo de tool calling y vision (imagenes y PDF) mediante un fichero `mmproj`.

El modelo esta pensado para despliegue local en entornos con VRAM limitada, con un rendimiento declarado de 0,75x el tiempo de respuesta de Nanbeige4.3-3B en una suite de 10 divisiones, siendo mas rapido en 9 de ellas. No se especifican los idiomas soportados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), MoE, atencion hibrida (`bailing_moe_v3`) |
| Parametros totales | 7.906.811.808 (7,9B) |
| Parametros activos | 1,3B (MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q4_K_M (4,52 GiB), Q6_K (6,10 GiB), IQ3_M (3,39 GiB); mmproj BF16/F16 (0,82 GB) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp); safetensors en el release base |

## Arquitectura y entrenamiento

La arquitectura combina un transformer con bucles (looped transformer), en el que el modelo reutiliza capas en varias pasadas, con un esquema de mezcla de expertos (MoE) de 7,9B parametros totales y 1,3B activos. La atencion es hibrida segun la variante `bailing_moe_v3`, y el modelo deriva de un merge de tres modelos base: inclusionAI/Ling-3.0-tiny, inclusionAI/Ling-3.0-flash-VL (aporta la parte de vision) y antdigital-ai/LingDT-Decision-Fast-1.0 (aporta la cabeza de decision). El contexto maximo es de 131.072 tokens.

El modelo incorpora dos cabezas auxiliares empaquetadas junto a los pesos: `decision_head.safetensors` y `span_head.safetensors` (3,0 MB cada una), ademas de `decision_head.json`, `encoding_contract.json` y un cargador de referencia en `hf_decision_head.py`. La cabeza de decision resuelve tareas de clasificacion en un unico paso forward con un 83,25 % de precision macro. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" activado por defecto (las respuestas se devuelven en `reasoning_content`); se puede desactivar con `enable_thinking: false`.
- Tool calling / function calling a traves del servidor llama.cpp, con `finish_reason: tool_calls`.
- Vision multimodal: entrada de imagenes y PDF mediante el fichero `mmproj`.
- Cabeza de decision para clasificacion en un solo paso forward (83,25 % de precision macro).
- Extraccion de informacion (tag `information-extraction`) y cabeza de spans (`span_head`).
- Modelo de decision (tag `decision-model`) orientado a tareas de agente.
- Contexto largo de hasta 131.072 tokens.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de navegador local: integrado en WebBrain, el modelo puede gestionar tareas de automatizacion del navegador con tool calling y contexto largo, manteniendo el historial de la sesion dentro de la ventana de 131k tokens sin salir de la VRAM de una GPU de consumo.
- Chat con paginas y PDF: gracias al `mmproj` y a la entrada image-text-to-text, el modelo puede procesar documentos completos (PDF escaneados o paginas web renderizadas) y responder preguntas sobre su contenido.
- Clasificacion y enrutado de decisiones: la `decision_head` permite resolver tareas de clasificacion en un unico paso forward con un 83,25 % de precision macro, util para enrutar peticiones o etiquetar contenido en pipelines de agentes.
- Extraccion de informacion estructurada: la `span_head` y el tag `information-extraction` lo hacen adecuado para extraer campos concretos de documentos largos, aprovechando el contexto de 131k tokens.
- Despliegue en estaciones de trabajo con VRAM limitada: con Q4_K_M en 4,52 GiB y una ventana completa en 7.496 MiB, cabe en GPUs de consumo de gama alta y permite servir contexto largo donde otros modelos no caben.
- Razonamiento multi-paso con tool calling: el modo thinking y el soporte de `tool_calls` permiten construir agentes que encadenan llamadas a herramientas y razonan sobre los resultados intermedios.
- Procesamiento por lotes de documentos largos: con `-np 2 -c 262144` se pueden mantener dos ventanas completas en 8.968 MiB, lo que permite procesar dos documentos largos en paralelo en una sola GPU.

## Benchmarks y rendimiento

Los datos publicados en la model card son limitados y se refieren a la cuantizacion Q4_K_M.

| Metrica | LingLoop-2 (Q4_K_M) | Nanbeige4.3-3B |
|---|---|---|
| Precision macro de la cabeza de decision (1 paso forward) | 83,25 % | no disponible |
| Memoria para una ventana de 131k | 7.496 MiB | 26.000 MiB |
| Memoria para dos ventanas | 8.968 MiB | no cabe |
| Tiempo en suite de 10 divisiones | 98 minutos | 147 minutos |
| Tiempo relativo por respuesta | 0,75x | 1,0x (referencia) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM para una ventana de 131k tokens: 7.496 MiB con Q4_K_M; 8.968 MiB para dos ventanas completas.
- VRAM segun cuantizacion: IQ3_M 3,39 GiB, Q4_K_M 4,52 GiB, Q6_K 6,10 GiB (pesos), mas 0,82 GB del `mmproj` si se usa vision.
- GPU recomendadas: el ejemplo de compilacion usa `CMAKE_CUDA_ARCHITECTURES=120a`, orientado a GPUs de arquitectura Blackwell (serie RTX 50). Cabe en GPUs de consumo de gama alta; no se especifican modelos concretos en la informacion disponible.
- Opciones de reduccion de VRAM: `-cmoe --moe-cache-mib 512` o `-ncmoe 12`.
- Despliegue: requiere una rama especifica de llama.cpp (`feat/bailingmoe3-loop`, de esokullu) porque `bailingmoe3_loop` no esta en upstream; tambien se ofrece un parche (`engine/llama.cpp-bailingmoe3-loop.patch`) sobre el commit `a9cbbc9`. Servidor compatible con la API OpenAI (`/v1/chat/completions`).
- Throughput y latencia: 0,75x el tiempo de respuesta de Nanbeige4.3-3B en una suite de 10 divisiones, mas rapido en 9 de 10.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Memoria 1 ventana | Licencia | Formato |
|---|---|---|---|---|---|
| WebBrain-LingLoop-2-8B-A1.3B | 7,9B / 1,3B | 131.072 | 7.496 MiB (Q4_K_M) | other | GGUF, safetensors |
| Nanbeige4.3-3B | no disponible | no disponible | 26.000 MiB | no disponible | no disponible |
| inclusionAI/Ling-3.0-tiny (base) | no disponible | no disponible | no disponible | no disponible | safetensors |
| inclusionAI/Ling-3.0-flash-VL (base) | no disponible | no disponible | no disponible | no disponible | safetensors |

La comparativa se limita a los datos publicados; no hay informacion suficiente para comparar rendimiento en benchmarks estandar con alternativas de la misma categoria.

## Limitaciones y advertencias

- La licencia es "other": es necesario revisar los terminos concretos antes de un uso comercial; no se detallan en la informacion disponible.
- Requiere una rama no oficial de llama.cpp; no funciona con upstream sin aplicar el parche, lo que complica el mantenimiento y las actualizaciones.
- Los benchmarks publicados son escasos y solo cubren la cuantizacion Q4_K_M; IQ3_M no tiene puntuaciones asociadas y Q6_K tampoco.
- El modo thinking esta activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva explicitamente.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible, lo que impide garantizar calidad multilingue.
- El modelo es un merge de tres modelos base; el comportamiento puede heredar limitaciones de cada uno de ellos.
- El contexto maximo de 131k tokens exige planificar la VRAM: dos ventanas completas requieren 8.968 MiB, y configuraciones superiores pueden no caber en GPUs de consumo.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/webbrain-one/WebBrain-LingLoop-2-8B-A1.3B-GGUF
- Hugging Face (safetensors): https://huggingface.co/webbrain-one/WebBrain-LingLoop-2-8B-A1.3B
- Organizacion en Hugging Face: https://huggingface.co/webbrain-one
- Fork de llama.cpp: https://github.com/esokullu/llama.cpp/tree/feat/bailingmoe3-loop
- WebBrain (proyecto): https://webbrain.one/
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- Modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.0
