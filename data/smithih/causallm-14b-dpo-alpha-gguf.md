# smithih/CausalLM-14B-DPO-alpha-GGUF

## Resumen

CausalLM-14B-DPO-alpha es un modelo de lenguaje de 14.166 millones de parametros derivado de la familia CausalLM, desarrollado por el equipo CausalLM. Se trata de la version con entrenamiento DPO (Direct Preference Optimization) del modelo base CausalLM/14B, orientada a mejorar la alineacion con preferencias humanas en conversaciones multi-turno. El repositorio analizado es una conversion a formato GGUF realizada por el usuario smithih, pensada para inferencia local con llama.cpp y herramientas compatibles.

El modelo parte de una base tipo Llama 2 (segun los tags del repositorio, que mencionan llama y llama2, ademas de qwen), con 14.166.676.480 parametros totales y una ventana de contexto que no se especifica en la informacion disponible. Su relevancia actual reside en que ofrece un checkpoint de 14B con DPO y cuantizaciones GGUF listas para desplegar en hardware de consumo, algo poco frecuente en modelos de este tamano con licencia permisiva.

El modelo esta entrenado sobre una mezcla amplia de datasets de instrucciones y conversacion (Guanaco, OpenOrca, UltraChat, MetaMathQA, LLaVA-Instruct, Airoboros, WizardLM, ShareGPT, COIG, UltraFeedback, LMSYS-Chat-1M, entre otros), lo que sugiere capacidades de chat, razonamiento, matematicas y posiblemente vision (por la presencia de datasets LLaVA, aunque no se confirma soporte multimodal en la model card). Los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 2, segun tags) |
| Parametros totales | 14.166.676.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo contiene archivos GGUF; no se detallan los niveles concretos) |
| Idiomas soportados | en, zh |
| Licencia | WTFPL, sujeta a los terminos de la licencia Meta Llama 2 |
| Formato de pesos | GGUF (repo de 92,9 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 14B parametros, coherente con la familia Llama 2 segun los tags del repositorio, aunque la model card no detalla la configuracion exacta (numero de capas, dimensiones, atencion). El modelo original CausalLM/14B-DPO-alpha se entreno con DPO sobre una rama de entrenamiento previa, no como continuacion directa de CausalLM/14B, por lo que algunos parametros finos pueden diferir del modelo base.

El entrenamiento combina una veintena de datasets publicos de instrucciones, conversacion, matematicas y vision (GuanacoDataset, OpenOrca, UltraChat, MetaMathQA, LLaVA-Instruct-150K, Airoboros-3.1, WizardLM evol-instruct, ShareGPT52K, Fandom23K, Wikipedia, wiki_lingua, MOSS-003-SFT, Open-Platypus, Puffin, LLaVA-zh, COIG, TigerBot-zhihu, MNBVC, OpenHermes, UltraFeedback y LMSYS-Chat-1M). No se especifica el numero de tokens de entrenamiento ni la composicion exacta por idioma. El autor indica que no se aplico RLHF por limitaciones de computo y que no se entreno con muestras SFT que rechacen responder a ciertas preguntas, lo que implica una alineacion de seguridad limitada.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento y matematicas, con presencia de MetaMathQA en el dataset de entrenamiento.
- Generacion de codigo, con Open-Platypus y Airoboros en la mezcla de datos.
- Posible soporte de vision por la inclusion de LLaVA-Instruct-150K y LLaVA-zh, aunque la model card no confirma capacidades multimodales en este checkpoint.
- Formato de prompt ChatML (etiquetas im_start e im_end), compatible con servidores OpenAI-like.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso.
- No se documenta modo thinking ni decodificacion especulativa.

## Casos de uso

- Chat de proposito general en ingles y chino: el modelo puede gestionar conversaciones multi-turno con el formato ChatML, adecuado para asistentes locales en escritorio gracias a las cuantizaciones GGUF.
- Despliegue en hardware de consumo: al ofrecerse en GGUF, puede ejecutarse con llama.cpp u Ollama en GPUs de 16-24 GB con cuantizaciones de 4-5 bits, lo que permite prototipado sin infraestructura de datacenter.
- Generacion de codigo asistida: su entrenamiento con Open-Platypus y Airoboros lo hace util para autocompletado y explicacion de fragmentos en entornos de desarrollo integrados.
- Razonamiento matematico basico: la inclusion de MetaMathQA permite resolver problemas aritmeticos y algebraicos de nivel escolar en aplicaciones educativas.
- Investigacion sobre DPO y alineacion: al ser un checkpoint con DPO sobre una base de 14B, sirve para estudiar el efecto de DPO en preferencias humanas comparandolo con el modelo base CausalLM/14B.
- Fine-tuning especifico de dominio: la licencia permisiva y el tamano manejable permiten reentrenar con LoRA/QLoRA para tareas verticales (legal, sanitario, atencion al cliente) sobre una base ya alineada.
- Traduccion y procesamiento bilingue ingles-chino: los datasets wiki_lingua y COIG aportan capacidad de traduccion y resumen entre ambos idiomas.

## Benchmarks y rendimiento

| Modelo | MT-Bench |
|---|---|
| GPT-4 | 8,99 |
| GPT-3.5-Turbo | 7,94 |
| Zephyr-7b-beta (sobreajustado) | 7,34 |
| Zephyr-7b-alpha | 6,88 |
| CausalLM/14B-DPO-alpha | 7,618868 |
| CausalLM/7B-DPO-alpha | 7,038125 |

El unico benchmark publicado en la informacion disponible es MT-Bench. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 28-30 GB en FP16; unos 14-16 GB en cuantizacion 8 bits; unos 8-10 GB en cuantizacion 4 bits (estimaciones orientativas para 14B, no confirmadas en la model card).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para 8 bits; RTX 3090/4080 (16-24 GB) para 4-5 bits.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4080, RTX 4090 y similares con cuantizaciones de 4-5 bits; en GPUs de 12 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp, text-generation-webui, KoboldCpp, LM Studio, LoLLMS Web UI, Faraday.dev, ctransformers, llama-cpp-python y candle, todos listados en la model card como compatibles con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MT-Bench | Licencia | Formato |
|---|---|---|---|---|---|
| CausalLM/14B-DPO-alpha | 14,17B | no disponible | 7,62 | WTFPL + Llama 2 | GGUF |
| CausalLM/7B-DPO-alpha | 7B (aprox.) | no disponible | 7,04 | WTFPL + Llama 2 | no disponible |
| Zephyr-7b-beta | 7B (aprox.) | no disponible | 7,34 | MIT (según modelo original) | safetensors, GGUF |
| GPT-3.5-Turbo | no disponible | no disponible | 7,94 | propietaria | API |

La comparativa se limita a los datos de MT-Bench publicados en la model card; no se dispone de informacion sobre contexto ni de otros benchmarks para estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre datos de internet sin filtrar: el autor advierte de posible contenido objectionable, pornografia, violencia y lenguaje ofensivo que no se ha eliminado.
- Sin RLHF ni SFT de rechazo: no se aplicaron tecnicas de alineacion de seguridad, por lo que el modelo puede responder a peticiones daninas o generar contenido inapropiado.
- Riesgo de alucinacion: no se documentan mitigaciones especificas; al ser un modelo de 14B, la tasa de alucinacion puede ser relevante en tareas facticas.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- Licencia WTFPL sujeta a los terminos de Meta Llama 2: es necesario revisar las restricciones de uso comercial de la licencia Llama 2 antes de desplegar en produccion.
- Contexto no especificado: se desconoce la ventana maxima, lo que dificulta planificar casos de uso con documentos largos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/smithih/CausalLM-14B-DPO-alpha-GGUF
- Modelo original: https://huggingface.co/CausalLM/14B-DPO-alpha
- Modelo base sin DPO: https://huggingface.co/CausalLM/14B
- Perfil del creador original: https://huggingface.co/CausalLM
- llama.cpp: https://github.com/ggerganov/llama.cpp
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- KoboldCpp: https://github.com/LostRuins/koboldcpp
- LM Studio: https://lmstudio.ai/
- LoLLMS Web UI: https://github.com/ParisNeo/lollms-webui
- Faraday.dev: https://faraday.dev/
- ctransformers: https://github.com/marella/ctransformers
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
- candle: https://github.com/huggingface/candle
